"""GPU detection and device selection for AMD iGPU (gfx90c) systems.

This module probes the system for ROCm/HIP GPU availability and provides
a reliable `get_device()` function for PyTorch code.

On gfx90c (Vega 8) iGPUs, ROCm is not officially supported. This module
applies the community-proven workaround:
  - HSA_OVERRIDE_GFX_VERSION=9.0.0
  - PYTORCH_ROCM_ARCH=gfx900

Set environment variables BEFORE importing torch for the override to take effect.
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GPUInfo:
    """Parsed info about a detected AMD GPU."""

    name: str
    gfx_arch: str
    pci_id: str
    vram_bytes: int
    is_igpu: bool


def _read_sysfs(path: str) -> str:
    try:
        return Path(path).read_text().strip()
    except (FileNotFoundError, PermissionError):
        return ""


def _run_cmd(cmd: list[str]) -> str:
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return result.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return ""


def detect_amd_gpu() -> GPUInfo | None:
    """Detect AMD GPU from sysfs. Returns GPUInfo or None if not found."""

    # Find AMD GPU in /sys/class/drm/
    for card_dir in sorted(Path("/sys/class/drm").glob("card*")):
        vendor = _read_sysfs(str(card_dir / "device" / "vendor"))
        if vendor != "0x1002":  # AMD vendor ID
            continue

        device_id = _read_sysfs(str(card_dir / "device" / "device"))
        pci_class = _read_sysfs(str(card_dir / "device" / "PCI_CLASS"))

        # Read GPU name from uevent or lspci
        name = ""
        uevent = _read_sysfs(str(card_dir / "device" / "uevent"))
        for line in uevent.splitlines():
            if line.startswith("PCI_ID="):
                parts = line.split("=")[1]
                device_id = parts.split(":")[1]

        # Get name from lspci
        lspci_out = _run_cmd(["lspci", "-mm", "-s", _read_sysfs(str(card_dir / "device" / "uevent")).split("PCI_SLOT_NAME=")[-1].split("\n")[0]])
        if not lspci_out:
            # Fallback: read from modalias
            modalias = _read_sysfs(str(card_dir / "device" / "modalias"))
            name = f"AMD GPU ({device_id})"

        # Determine VRAM — for iGPU this is shared memory
        # Check for localized VRAM info via rocminfo if available
        vram = 0
        rocm_output = _run_cmd(["rocminfo"])
        if rocm_output:
            for line in rocm_output.splitlines():
                if "Marketing Name" in line and "Radeon" in line:
                    name = line.split("Marketing Name:")[-1].strip()
                if "gfx" in line.lower() and "Name:" in line:
                    pass  # gfx info

        # Detect if iGPU (shared memory, typically Barcelo/Cezanne/Renoir)
        is_igpu = device_id in (
            "15E7",  # Barcelo (Ryzen 7 7730U)
            "1638",  # Cezanne
            "1636",  # Renoir
            "1637",  # Renoir
            "15D8",  # Cezanne
            "15E2",  # Barcelo
        )

        if not name:
            name = f"AMD Radeon (device {device_id})"

        return GPUInfo(
            name=name,
            gfx_arch=_get_gfx_arch(),
            pci_id=device_id,
            vram_bytes=vram,
            is_igpu=is_igpu,
        )

    return None


def _get_gfx_arch() -> str:
    """Get GFX architecture from rocminfo or fallback."""
    output = _run_cmd(["rocminfo"])
    for line in output.splitlines():
        line_stripped = line.strip()
        if line_stripped.startswith("gfx"):
            return line_stripped
    return "unknown"


def apply_rocm_overrides() -> None:
    """Apply environment overrides for gfx90c iGPU compatibility.

    Call this BEFORE importing torch.
    """
    if "HSA_OVERRIDE_GFX_VERSION" not in os.environ:
        os.environ["HSA_OVERRIDE_GFX_VERSION"] = "9.0.0"
        print("[torcxo] Set HSA_OVERRIDE_GFX_VERSION=9.0.0 for gfx90c compat")

    if "PYTORCH_ROCM_ARCH" not in os.environ:
        os.environ["PYTORCH_ROCM_ARCH"] = "gfx900"
        print("[torcxo] Set PYTORCH_ROCM_ARCH=gfx900 for gfx90c compat")


def check_rocm_available() -> bool:
    """Check if ROCm/HIP is available in the current PyTorch install."""
    try:
        import torch

        return torch.cuda.is_available() and "hip" in torch.version.__version__.lower()
    except ImportError:
        return False


def get_device(prefer_gpu: bool = True) -> "torch.device":  # noqa: F821
    """Get the best available PyTorch device.

    Args:
        prefer_gpu: If True, try GPU first; fall back to CPU.

    Returns:
        torch.device pointing to the best available compute device.
    """
    try:
        import torch
    except ImportError:
        print("[torcxo] PyTorch not installed. Run: uv sync", file=sys.stderr)
        sys.exit(1)

    if prefer_gpu and torch.cuda.is_available():
        device = torch.device("cuda:0")
        name = torch.cuda.get_device_name(0)
        print(f"[torcxo] Using GPU: {name}")
        return device

    print("[torcxo] Using CPU (no GPU available)")
    return torch.device("cpu")


def print_system_info() -> None:
    """Print comprehensive system info for ML debugging."""
    print("=" * 60)
    print("TORCXO SYSTEM INFO")
    print("=" * 60)

    # GPU
    gpu = detect_amd_gpu()
    if gpu:
        print(f"  GPU:        {gpu.name}")
        print(f"  PCI ID:     {gpu.pci_id}")
        print(f"  GFX Arch:   {gpu.gfx_arch}")
        print(f"  iGPU:       {gpu.is_igpu}")
        print(f"  VRAM:       {gpu.vram_bytes / (1024**3):.1f} GB" if gpu.vram_bytes else "  VRAM:       shared (iGPU)")
    else:
        print("  GPU:        None detected")

    # Environment
    print(f"  HSA_OVERRIDE_GFX_VERSION: {os.environ.get('HSA_OVERRIDE_GFX_VERSION', '(not set)')}")
    print(f"  PYTORCH_ROCM_ARCH:        {os.environ.get('PYTORCH_ROCM_ARCH', '(not set)')}")

    # PyTorch
    try:
        import torch

        print(f"  PyTorch:    {torch.__version__}")
        print(f"  CUDA avail: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"  CUDA dev:   {torch.cuda.get_device_name(0)}")
            print(f"  CUDA ver:   {torch.version.cuda or 'N/A (HIP)'}")
            mem = torch.cuda.get_device_properties(0).total_mem if hasattr(torch.cuda, 'get_device_properties') else 0
            if mem:
                print(f"  GPU mem:    {mem / (1024**3):.1f} GB")
    except ImportError:
        print("  PyTorch:    NOT INSTALLED")

    print("=" * 60)


if __name__ == "__main__":
    apply_rocm_overrides()
    print_system_info()

"""Quick smoke test for torcxo + PyTorch + AMD GPU detection.

Usage:
    uv run python -m torcxo.examples.smoke_test
"""

from __future__ import annotations

import sys
import time


def main() -> int:
    # Apply ROCm overrides before importing torch
    from torcxo.device import apply_rocm_overrides, get_device, print_system_info

    apply_rocm_overrides()
    print_system_info()

    try:
        import torch
    except ImportError:
        print("\n[FAIL] PyTorch not installed. Run: uv sync")
        return 1

    device = get_device(prefer_gpu=True)

    # Simple tensor operations to verify compute
    print("\n--- Smoke Test ---")

    # Create tensors
    size = 1000
    a = torch.randn(size, size, device=device)
    b = torch.randn(size, size, device=device)
    print(f"Created {size}x{size} tensors on {device}")

    # Matrix multiply
    start = time.perf_counter()
    c = torch.mm(a, b)
    elapsed = time.perf_counter() - start
    print(f"Matrix multiply: {elapsed:.4f}s")

    # Verify result
    assert c.shape == (size, size), f"Shape mismatch: {c.shape}"
    assert not torch.isnan(c).any(), "NaN in result"
    print(f"Result stats: mean={c.mean():.4f}, std={c.std():.4f}")

    # Gradient computation (training simulation)
    x = torch.randn(100, 10, device=device, requires_grad=True)
    w = torch.randn(10, 1, device=device, requires_grad=True)
    y = torch.mm(x, w)
    loss = (y ** 2).mean()
    loss.backward()
    print(f"Gradient computation: OK (loss={loss.item():.4f})")

    if device.type == "cuda":
        print(f"\nGPU memory: {torch.cuda.memory_allocated() / 1024**2:.1f} MB allocated")
        print(f"GPU memory: {torch.cuda.memory_reserved() / 1024**2:.1f} MB reserved")

    print("\n[PASS] All smoke tests passed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# AGENTS.md — torcxo

> Machine learning with PyTorch on AMD Radeon Vega 8 iGPU (gfx90c).

## Qimono (TM) rules

This repository follows [FUNDAMENTO](https://github.com/qimono-repos/fundamento),
the policies of Qimono (TM). Read its `AGENTS.md` first.
If the human says "TS" or "troubleshooting", follow policy P10 at once.
Project knowledge: [wiki/index.md](wiki/index.md).

## Project Overview

torcxo is a PyTorch ML project targeting the **AMD Radeon Vega 8** integrated GPU (Barcelo/Ryzen 7 7730U) on `qi-mini-pc-ubu-rr`. The iGPU uses GFX architecture `gfx90c` which is **not officially supported** by modern ROCm — a community workaround (`HSA_OVERRIDE_GFX_VERSION=9.0.0`) is required.

## Quick Start

```bash
cd ~/source/repos/qimono-repos/torcxo
uv sync --extra ml        # CPU-only PyTorch + data science
uv run python -m torcxo.examples.smoke_test
```

## Project Structure

```
torcxo/
├── pyproject.toml              # uv project config; CPU-only PyTorch by default
├── samples/                    # Dummy CSV datasets
│   ├── housing.csv             # square_feet → price (200 rows)
│   ├── salary.csv              # years_experience → salary (150 rows)
│   └── energy.csv              # temperature → energy_kwh (300 rows)
├── scripts/
│   └── generate_samples.py     # Regenerate sample CSVs (stdlib only)
├── src/torcxo/
│   ├── __init__.py
│   ├── device.py               # GPU detection + device selection
│   ├── setup_rocm.sh           # ROCm 5.4.2 installer (run manually)
│   └── examples/
│       ├── smoke_test.py       # Quick GPU/PyTorch verification
│       ├── linear_regression.py     # Basic ML on synthetic data
│       ├── linear_regression.ipynb  # Notebook version with matplotlib plots
│       └── train_mnist.py      # MNIST CNN demo
```

## Environment

| Item | Value |
|------|-------|
| Python | 3.11.14 (Guix) |
| Package manager | `uv` |
| PyTorch | 2.13.0+cpu (default) |
| GPU | AMD Radeon Vega 8 (Barcelo, gfx90c) |
| ROCm | Not installed (see setup_rocm.sh) |

## GPU / ROCm Notes

- **gfx90c** = Vega 8 iGPU on Ryzen 7 7730U (Barcelo APU)
- ROCm 5.4.2 is the last version with proven gfx90c support
- Community override: `HSA_OVERRIDE_GFX_VERSION=9.0.0` + `PYTORCH_ROCM_ARCH=gfx900`
- `/dev/kfd` present (ROCk module loaded) but ROCm userspace not yet installed
- iGPU uses **shared memory** — RAM is VRAM; ~14.5 GiB total
- Max iGPU VRAM allocation: configurable in BIOS (default ~512 MB fixed, or UMA_AUTO)

## Conventions

- **uv** for dependency management (not pip/conda)
- **ruff** for linting: `uv run ruff check src/`
- Run examples via: `uv run python -m torcxo.examples.<name>`
- GPU detection via `torcxo.device.get_device()` — falls back to CPU gracefully
- Always call `apply_rocm_overrides()` before importing torch when targeting GPU

## Current Status (2026-08-25)

- [x] Project structure with uv
- [x] CPU-only PyTorch working
- [x] Device detection (GPU detected, CPU fallback works)
- [x] Linear regression example passes
- [ ] ROCm 5.4.2 installation (requires sudo, manual step)
- [ ] ROCm PyTorch GPU-accelerated mode
- [ ] MNIST with real data (needs torchvision + download)

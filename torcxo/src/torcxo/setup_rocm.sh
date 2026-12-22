#!/usr/bin/env bash
# torcxo ROCm setup script for AMD gfx90c (Vega 8) iGPU
#
# This script installs ROCm 5.4.x (last version with proven gfx90c support)
# and configures the environment for PyTorch GPU acceleration.
#
# PREREQUISITES:
#   - Ubuntu 26.04 (or compatible)
#   - /dev/kfd present (ROCk kernel module loaded)
#   - User in sudo group (password required)
#
# USAGE:
#   chmod +x setup_rocm.sh
#   ./setup_rocm.sh
#
# After running, log out and back in for group changes to take effect.

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()  { echo -e "${GREEN}[INFO]${NC} $*"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $*"; }
error() { echo -e "${RED}[ERROR]${NC} $*" >&2; }

# --- Step 1: Check prerequisites ---
info "Checking prerequisites..."

if [ ! -e /dev/kfd ]; then
    error "/dev/kfd not found. Is the amdgpu kernel module loaded?"
    error "Try: sudo modprobe amdgpu"
    exit 1
fi

if [ ! -e /dev/dri/renderD128 ]; then
    error "/dev/dri/renderD128 not found. No GPU render node."
    exit 1
fi

info "ROCk kernel module: OK (/dev/kfd present)"
info "Render node: OK (/dev/dri/renderD128 present)"

# --- Step 2: Add user to render and video groups ---
info "Adding $USER to render and video groups..."
sudo usermod -a -G render,video "$USER"
info "User $USER added to render and video groups"
warn "You must LOG OUT and LOG BACK IN for group changes to take effect"

# --- Step 3: Install ROCm 5.4.2 (proven for gfx90c) ---
info "Installing ROCm 5.4.2 packages..."

# Add AMD ROCm repository key
wget -qO - https://repo.radeon.com/rocm/rocm.gpg.key | sudo apt-key add -

# Add ROCm 5.4.2 repository
echo "deb [arch=amd64] https://repo.radeon.com/rocm/apt/5.4.2 ubuntu main" | \
    sudo tee /etc/apt/sources.list.d/rocm.list

sudo apt-get update -qq

# Install core ROCm packages
sudo apt-get install -y \
    rocm-dev \
    rocm-hip-runtime \
    rocm-hip-sdk \
    hip-runtime-amd \
    amdgpu-install

info "ROCm 5.4.2 installed"

# --- Step 4: Set up environment variables ---
info "Configuring environment variables..."

ENV_FILE="$HOME/.rocm-env.sh"
cat > "$ENV_FILE" << 'ENVEOF'
# ROCm environment for torcxo (gfx90c iGPU)
# Sourced automatically by .zshrc / .bashrc

export PATH="/opt/rocm-5.4.2/bin:/opt/rocm-5.4.2/hip/bin:$PATH"
export LD_LIBRARY_PATH="/opt/rocm-5.4.2/lib:${LD_LIBRARY_PATH:-}"

# gfx90c → gfx900 compatibility override
export HSA_OVERRIDE_GFX_VERSION=9.0.0
export PYTORCH_ROCM_ARCH=gfx900

# Disable SDMA for better iGPU compat (ROCm < 5.7)
export HSA_ENABLE_SDMA=0

# ROCm platform
export ROCM_PATH=/opt/rocm-5.4.2
ENVEOF

chmod 600 "$ENV_FILE"
info "Environment file written to $ENV_FILE"

# Add source line to shell configs if not already present
for RC_FILE in "$HOME/.zshrc" "$HOME/.bashrc"; do
    if [ -f "$RC_FILE" ]; then
        if ! grep -q "rocm-env.sh" "$RC_FILE" 2>/dev/null; then
            echo "" >> "$RC_FILE"
            echo "# torcxo ROCm environment" >> "$RC_FILE"
            echo "[ -f \"\$HOME/.rocm-env.sh\" ] && source \"\$HOME/.rocm-env.sh\"" >> "$RC_FILE"
            info "Added source line to $RC_FILE"
        else
            info "ROCm env already sourced in $RC_FILE"
        fi
    fi
done

# --- Step 5: Verify ---
info "Verifying installation..."
echo ""
echo "Run these commands after logging out and back in:"
echo "  rocminfo | head -30"
echo "  rocm-smi"
echo ""
echo "Then install PyTorch with ROCm support:"
echo "  cd $(dirname "$0")"
echo "  uv sync --extra vision"
echo "  python -m torcxo.examples.smoke_test"
echo ""
info "Setup complete! Log out and back in for group changes."

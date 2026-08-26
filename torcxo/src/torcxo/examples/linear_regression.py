"""Linear regression on synthetic data — basic GPU-accelerated ML example.

Usage:
    uv run python -m torcxo.examples.linear_regression
"""

from __future__ import annotations

import time

import torch
import torch.nn as nn

from torcxo.device import apply_rocm_overrides, get_device


def main() -> int:
    apply_rocm_overrides()
    device = get_device(prefer_gpu=True)

    # Generate synthetic data: y = 3x + 2 + noise
    torch.manual_seed(42)
    n_samples = 10_000
    n_features = 1

    X = torch.randn(n_samples, n_features, device=device)
    true_w = torch.tensor([[3.0]], device=device)
    true_b = torch.tensor([2.0], device=device)
    y = X @ true_w + true_b + 0.1 * torch.randn(n_samples, 1, device=device)

    # Simple linear model
    model = nn.Linear(n_features, 1).to(device)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
    criterion = nn.MSELoss()

    # Train
    n_epochs = 200
    print(f"Training linear regression: {n_samples} samples, {n_epochs} epochs on {device}")

    start = time.perf_counter()
    for epoch in range(n_epochs):
        pred = model(X)
        loss = criterion(pred, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        if (epoch + 1) % 50 == 0:
            w_learned = model.weight.item()
            b_learned = model.bias.item()
            print(f"  Epoch {epoch+1:3d}: loss={loss.item():.6f}  w={w_learned:.4f}  b={b_learned:.4f}")

    elapsed = time.perf_counter() - start
    print(f"\nTraining time: {elapsed:.2f}s")

    # Check learned parameters
    w_final = model.weight.item()
    b_final = model.bias.item()
    print(f"Learned: w={w_final:.4f} (true=3.0000), b={b_final:.4f} (true=2.0000)")

    assert abs(w_final - 3.0) < 0.1, f"w too far off: {w_final}"
    assert abs(b_final - 2.0) < 0.1, f"b too far off: {b_final}"

    print("[PASS] Linear regression converged correctly!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

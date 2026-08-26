"""MNIST digit classification with a small CNN — GPU-accelerated training demo.

Usage:
    uv run python -m torcxo.examples.train_mnist

Requires:
    uv sync --extra vision
"""

from __future__ import annotations

import time

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, TensorDataset

from torcxo.device import apply_rocm_overrides, get_device


class SmallCNN(nn.Module):
    """Minimal CNN for MNIST (28x28 grayscale)."""

    def __init__(self) -> None:
        super().__init__()
        self.conv1 = nn.Conv2d(1, 16, 3, padding=1)
        self.conv2 = nn.Conv2d(16, 32, 3, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.fc1 = nn.Linear(32 * 7 * 7, 128)
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = x.view(-1, 32 * 7 * 7)
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x


def generate_synthetic_mnist(n_samples: int = 5000) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate synthetic MNIST-like data (random pixel patterns).

    Replace with real MNIST via torchvision.datasets.MNIST when online.
    """
    torch.manual_seed(0)
    X = torch.randn(n_samples, 1, 28, 28)
    y = torch.randint(0, 10, (n_samples,))
    return X, y


def main() -> int:
    apply_rocm_overrides()
    device = get_device(prefer_gpu=True)

    # Data
    print("Preparing data...")
    try:
        from torchvision import datasets, transforms

        transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize((0.1307,), (0.3081,)),
        ])
        train_data = datasets.MNIST("/tmp/mnist", train=True, download=True, transform=transform)
        train_loader = DataLoader(train_data, batch_size=64, shuffle=True)
        print(f"Loaded MNIST: {len(train_data)} training samples")
    except Exception:
        print("torchvision not available, using synthetic data")
        X, y = generate_synthetic_mnist(5000)
        train_loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)

    # Model
    model = SmallCNN().to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    criterion = nn.CrossEntropyLoss()

    n_params = sum(p.numel() for p in model.parameters())
    print(f"Model: {n_params:,} parameters")
    print(f"Device: {device}")

    # Train (3 epochs max — this is a demo)
    n_epochs = 3
    print(f"\nTraining for {n_epochs} epochs...")

    start = time.perf_counter()
    for epoch in range(n_epochs):
        model.train()
        total_loss = 0.0
        correct = 0
        total = 0

        for batch_X, batch_y in train_loader:
            batch_X, batch_y = batch_X.to(device), batch_y.to(device)

            optimizer.zero_grad()
            output = model(batch_X)
            loss = criterion(output, batch_y)
            loss.backward()
            optimizer.step()

            total_loss += loss.item() * batch_X.size(0)
            _, predicted = output.max(1)
            correct += predicted.eq(batch_y).sum().item()
            total += batch_y.size(0)

        avg_loss = total_loss / total
        acc = 100.0 * correct / total
        print(f"  Epoch {epoch+1}: loss={avg_loss:.4f}  accuracy={acc:.1f}%")

    elapsed = time.perf_counter() - start
    print(f"\nTotal training time: {elapsed:.2f}s")

    if device.type == "cuda":
        print(f"GPU memory peak: {torch.cuda.max_memory_allocated() / 1024**2:.1f} MB")

    print("[PASS] MNIST training completed!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

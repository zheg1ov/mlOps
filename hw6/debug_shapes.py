"""Diagnose and fix a binary-classification target shape mismatch."""

import argparse

import torch
from torch import nn


def train_steps(steps: int) -> list[float]:
    """Run a tiny deterministic training loop with matching tensor shapes."""
    torch.manual_seed(42)
    features = torch.randn(64, 4)
    targets = (features.sum(dim=1) > 0).float().unsqueeze(1)
    model = nn.Linear(4, 1)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    criterion = nn.BCEWithLogitsLoss()
    losses = []
    for step in range(steps):
        optimizer.zero_grad()
        logits = model(features)
        if step == 0:
            print(f"logits={tuple(logits.shape)} targets={tuple(targets.shape)}")
        loss = criterion(logits, targets)
        loss.backward()
        optimizer.step()
        losses.append(loss.item())
        print(f"step={step} loss={loss.item():.4f}")
    return losses


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=5)
    args = parser.parse_args()
    train_steps(args.steps)

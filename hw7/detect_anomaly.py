"""Demonstrate detection and correction of a NaN gradient."""

import argparse

import torch

parser = argparse.ArgumentParser()
parser.add_argument("--fix", action="store_true")
args = parser.parse_args()
torch.autograd.set_detect_anomaly(not args.fix)
epsilon = 1e-8 if args.fix else 0.0
x = torch.tensor([4.0, 1.0, 0.0], requires_grad=True)
loss = (torch.sqrt(x + epsilon) * torch.tensor([1.0, 1.0, 0.0])).sum()
loss.backward()
print("loss=", loss.item(), "gradient=", x.grad)

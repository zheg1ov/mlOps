"""Produce CPU timing, memory and trace diagnostics for a tiny network."""

from pathlib import Path

import torch
from torch import nn
from torch.profiler import (
    ProfilerActivity,
    profile,
    record_function,
    schedule,
    tensorboard_trace_handler,
)


def main() -> None:
    torch.manual_seed(42)
    model = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, 1))
    optimizer = torch.optim.Adam(model.parameters())
    trace_dir = Path("profile")
    trace_dir.mkdir(exist_ok=True)
    with profile(
        activities=[ProfilerActivity.CPU],
        schedule=schedule(wait=1, warmup=1, active=3, repeat=1),
        profile_memory=True,
        record_shapes=True,
        on_trace_ready=tensorboard_trace_handler(str(trace_dir)),
    ) as profiler:
        for _ in range(5):
            with record_function("training_step"):
                features = torch.randn(64, 128)
                target = torch.randn(64, 1)
                optimizer.zero_grad()
                loss = nn.functional.mse_loss(model(features), target)
                loss.backward()
                for name, parameter in model.named_parameters():
                    if parameter.grad is not None:
                        print(f"{name}: grad_norm={parameter.grad.norm().item():.4f}")
                optimizer.step()
            profiler.step()
    print(profiler.key_averages().table(sort_by="self_cpu_time_total", row_limit=10))


if __name__ == "__main__":
    main()

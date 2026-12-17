# Домашняя работа 6 — отладка и профилирование PyTorch

`debug_shapes.py` показывает согласованные формы `(N, 1)` для logits и target. `profile_training.py` собирает CPU time, память, формы операций, нормы градиентов и Chrome/TensorBoard trace.

```bash
cd hw6
uv sync
uv run python debug_shapes.py
uv run python profile_training.py
```

Ожидаются пять шагов обучения, таблица profiler и JSON trace в `profile/`. GPU не требуется; тяжёлые эксперименты из связки DVC/MLflow вынесены в соответствующие `hw3` и `hw5`.

# Домашняя работа 7 — Model Registry и диагностика градиентов

Используйте MLflow-сервер из `hw5`.

```bash
cd hw7 && uv sync
uv run python registry.py register 0.01
uv run python registry.py register 1.0
uv run python registry.py alias 2
uv run python load_model.py 'models:/iris-model@champion'
```

Создаются две версии `iris-model`; алиас `champion` переключается без копирования модели. `detect_anomaly.py` воспроизводит NaN в `SqrtBackward0`, а `--fix` добавляет epsilon.

Экспорт и численная проверка MobileNetV2 вынесены в optional-группу, поскольку скачиваются крупные веса:

```bash
uv sync --extra torch
uv run python export_onnx.py
```

Скрипт проверяет ONNX checker и сравнивает ONNX Runtime с исходным PyTorch на одинаковом входе. Он создаёт `models/mobilenet_v2.onnx`; бинарную модель не следует добавлять в Git.

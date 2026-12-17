# Домашняя работа 5 — MLflow

Проект обучает три детерминированных классификатора `digits`, записывает параметры, accuracy, confusion matrix и модель, затем находит лучший завершённый run.

```bash
cd hw5
docker compose up -d
uv sync
uv run python train.py
uv run python best_run.py
docker compose stop
```

UI: `http://127.0.0.1:5000`. Численное значение accuracy может отличаться между версиями библиотек; сдаётся наличие трёх runs и корректное ранжирование. `docker compose down -v` не использовать: оно удалит историю.

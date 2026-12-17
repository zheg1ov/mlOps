# Домашняя работа 10 — Docker в ML

Обучение и API используют общий именованный том: trainer пишет `v1/model.joblib`, API читает его только для чтения.

```bash
cd hw10
docker compose build
docker compose run --rm train
docker compose up -d api
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/predict -H 'Content-Type: application/json' -d '{"sepal_length":6.1,"sepal_width":2.8,"petal_length":4.7,"petal_width":1.2}'
docker compose stop
```

Модель не встраивается в образ и сохраняется между контейнерами. Для новой версии следует записать новый каталог и изменить `MODEL_PATH`. Удаление volume уничтожит модель.

# Домашняя работа 15 — Apache Airflow

DAG на TaskFlow API ежедневно выполняет ETL: создаёт числа, возводит их в квадрат и выводит количество и сумму. `catchup=False` исключает неожиданное восполнение старых интервалов.

```bash
cd hw15
docker compose config
docker compose up -d
docker compose exec airflow airflow dags list
docker compose exec airflow airflow dags test hw15_daily_squares 2026-12-16
docker compose stop
```

UI доступен на `http://127.0.0.1:8081`. Том сохраняет метаданные между запусками. `down -v` уничтожит историю и не используется для обычной остановки.

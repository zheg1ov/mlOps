# Домашняя работа 8 — Docker, Flask и Nginx

```bash
cd hw8
docker compose config
docker compose up --build -d
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/
docker compose stop
```

Nginx проксирует запросы к непривилегированному Flask/Gunicorn-контейнеру. Именованный том сохраняет access log при пересоздании. `down -v` удаляет лог и потому не используется в обычной остановке.

FROM python:3.12.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask==3.1.2 gunicorn==23.0.0
COPY --chown=65532:65532 app.py /app/app.py
USER 65532
EXPOSE 8000
CMD ["gunicorn", "--bind=0.0.0.0:8000", "app:app"]

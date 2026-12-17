# Домашняя работа 12 — ConfigMap и Secret

Создайте Secret без записи значения в Git:

```bash
kubectl apply -f namespace.yaml -f configmap.yaml
kubectl -n mlops-hw12 create secret generic app-secret --from-literal=API_TOKEN='your-local-value'
kubectl apply -f deployment.yaml
kubectl -n mlops-hw12 rollout status deployment/config-demo
kubectl -n mlops-hw12 logs deployment/config-demo
```

Лог показывает длину токена, но не его значение. `secret.example.yaml` — только явно фиктивный шаблон. Очистка: `kubectl delete namespace mlops-hw12`.

# Домашняя работа 11 — Kubernetes

```bash
kubectl apply -f namespace.yaml -f deployment.yaml -f service.yaml
kubectl -n mlops-hw11 rollout status deployment/web
kubectl -n mlops-hw11 get pods,replicasets,deployments,services -o wide
kubectl -n mlops-hw11 port-forward service/web 8080:80
```

Deployment поддерживает три реплики, Service выбирает их общей меткой. Для очистки удалите только учебный namespace: `kubectl delete namespace mlops-hw11`.

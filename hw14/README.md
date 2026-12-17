# Домашняя работа 14 — Helm

```bash
helm lint .
helm template hw14-demo . --namespace mlops-hw14
helm upgrade --install hw14-demo . --namespace mlops-hw14 --create-namespace --wait --rollback-on-failure --cleanup-on-fail
helm test hw14-demo --namespace mlops-hw14
helm history hw14-demo --namespace mlops-hw14
```

Измените `replicaCount` через `--set`, выполните upgrade и rollback. Удаление: `helm uninstall hw14-demo -n mlops-hw14`, затем namespace.

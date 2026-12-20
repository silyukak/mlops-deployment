# mlops-deployment

Практики по развёртыванию ML-сервисов. Продолжение курса после ДЗ №7 в репозитории `mlops`.

У каждого Python-приложения своё окружение uv. Храним в Git файлы
`pyproject.toml`, `uv.lock` и `.python-version`. Локальные окружения и секреты исключены.

Для каждой практики создаём ветку от `main` (например, `hw/08-docker`).
После проверок открываем Pull Request в `main`.

## Планируемая структура проекта

```
mlops-deployment/
├── .git/
├── .gitignore
├── README.md
├── flask-app/             # ДЗ №8
│   ├── .venv/
│   ├── .python-version
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── app.py
│   └── tests/
├── nginx/                 # ДЗ №8
└── iris-service/          # ДЗ №10
    ├── .venv/
    ├── pyproject.toml
    └── uv.lock
```

Памятка:

```
docker build -t name:tag .
docker run -d --name container -p 8080:80 image
docker ps -a
docker image ls
docker exec -it container bash
docker logs -f container
docker stop container
docker start container
docker rm container
docker volume ls
docker system df
```
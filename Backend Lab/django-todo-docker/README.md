# Django Todo App (Dockerized)

## Application Description

A Todo list web application built for Backend Development Lab Experiment 15. You can add tasks, view them, edit a task's title, mark tasks as completed (and back), and delete them. Tasks are stored in a SQLite database. For this exam the app was containerized with Docker, and the database is kept in a local `docker-data/` folder mounted into the container so the data survives when the container is stopped, removed and recreated.

## Technologies Used

- Python 3.12
- Django 6.1 (views, URL routing, templates, ORM)
- SQLite
- Docker

## Local Setup (without Docker)

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://localhost:8000. Locally the database is stored in `docker-data/db.sqlite3`.

## Build the Docker Image

```bash
docker build -t todo-app:v1 .
docker images
```

## Run the Container with Persistent Storage

Linux / macOS / Git Bash:

```bash
docker run -d \
  --name todo-app \
  -p 8080:8000 \
  -v "$(pwd)/docker-data:/app/data" \
  todo-app:v1
```

Windows PowerShell:

```powershell
docker run -d `
  --name todo-app `
  -p 8080:8000 `
  -v "${PWD}/docker-data:/app/data" `
  todo-app:v1
```

## Application URL

http://localhost:8080

## Volume Mapping Explained

The Django server listens on port 8000 inside the container (on `0.0.0.0`, so it is reachable from outside), and `-p 8080:8000` maps that to port 8080 on your computer. The option `-v "$(pwd)/docker-data:/app/data"` mounts the local `docker-data/` folder onto `/app/data` inside the container. The app is configured with `DATA_DIR=/app/data`, so Django writes its SQLite file to `/app/data/db.sqlite3`, which appears on your machine as `docker-data/db.sqlite3`. Because the database lives on the host, deleting the container does not delete the tasks. When a new container starts, `python manage.py migrate` runs first and simply finds the existing database and tables.

## Data Persistence Test

1. Start the container and open http://localhost:8080.
2. Add a few tasks and check that `docker-data/db.sqlite3` exists.
3. Stop and remove the container:
   ```bash
   docker stop todo-app
   docker rm todo-app
   ```
4. Run the same `docker run` command again with the same volume.
5. Refresh http://localhost:8080. The tasks you created earlier are still there.

## Useful Docker Commands

```bash
docker build -t todo-app:v1 .      # build the image
docker images                      # list images
docker run -d --name todo-app -p 8080:8000 -v "$(pwd)/docker-data:/app/data" todo-app:v1
docker ps                          # list running containers
docker ps -a                       # list all containers
docker logs todo-app               # view application logs
docker exec -it todo-app sh        # open a shell inside the container
docker exec todo-app ls -l /app/data   # check the data folder from inside
docker stop todo-app               # stop the container
docker rm todo-app                 # remove the container
```

## Project Structure

```
django-todo-docker/
├── manage.py
├── todo_project/        # Django settings and root URLs
├── todo/                # app: models, views, urls, templates, migrations
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
└── docker-data/         # persistent data (db.sqlite3)
```

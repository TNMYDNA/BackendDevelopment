---
layout: default
title: End Examination — Containerized Django To-Do Application
permalink: /Evaluation/
---

# End Examination: Containerize an Existing Application (Django To-Do App with Docker)

**Course:** Backend Development  
**(SAP:- 590014609)**

---

## 🎯 Aim & Objectives

### Aim
To containerize the existing Django To-Do CRUD application (`Lab/Exp_15`) using Docker with a `Dockerfile`, `.dockerignore`, host-to-container port mapping, and persistent local volume storage (`docker-data/`) so that application data survives container stop, removal, and recreation.

### Key Objectives
1. **Docker Image Packaging**: Package the Django application and its dependencies (`Django>=4.2,<5.0`) using a `Dockerfile` and `.dockerignore`.
2. **All-Interface Network Binding**: Configure the Django server to listen on `0.0.0.0:3000` inside the container and expose it to the host via port mapping (`8080:3000`).
3. **Full CRUD Operations**: Support creating (`/add/`), viewing (`/`), updating (`/edit/<task_id>/`), toggling completion (`/toggle/<task_id>/`), and deleting (`/delete/<task_id>/`) tasks.
4. **Persistent Volume Mapping**: Store the SQLite database (`db.sqlite3`) in `/app/data` inside the container, bind-mounted to `./docker-data` on the host machine.
5. **Data Persistence Verification**: Demonstrate that stored tasks remain intact after stopping, removing, and recreating the container.

---

## 📚 Theoretical Background

### Containerization & Docker
Docker packages an application together with its runtime, system libraries, and dependencies into a portable, immutable image. Containers run isolated instances from that image consistently across development and deployment environments.

### `Dockerfile` & `.dockerignore`
A `Dockerfile` defines the reproducible build instructions for an image:
- **Base Image (`FROM python:3.11-slim`)**: Provides a lightweight Python runtime.
- **Working Directory (`WORKDIR /app`)**: Sets the working path inside the container.
- **Dependency Installation (`COPY requirements.txt .` & `RUN pip install ...`)**: Installs Python/Django packages in a cached layer.
- **Port & Startup (`EXPOSE 3000` & `CMD`)**: Runs database migrations automatically and launches the server on `0.0.0.0:3000`.

A `.dockerignore` file excludes `docker-data/`, `__pycache__/`, virtual environments, `.git/`, and documentation assets from the build context so the image remains clean and stateless.

### Persistent Storage via Bind Mounts
By default, data written inside a container's writable layer is lost when the container is removed (`docker rm`). Mounting a host directory (`-v "$(pwd)/docker-data:/app/data"`) maps `/app/data` directly to `./docker-data` on the host, ensuring `db.sqlite3` persists independently of the container lifecycle.

---

## 💻 Practice Tasks

### 1. Project Structure

```text
Evaluation/
├── manage.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
├── docker-data/
│   └── db.sqlite3
├── screenshots/
│   ├── 01-docker-build-stop-rm.jpg
│   ├── 02-docker-run-ps-logs.jpg
│   ├── 03-docker-desktop-container.png
│   └── 04-browser-todo-app.png
├── todo/
│   ├── migrations/
│   ├── static/todo/style.css
│   ├── templates/todo/
│   │   ├── base.html
│   │   ├── task_list.html
│   │   ├── add_task.html
│   │   ├── edit_task.html
│   │   └── partials/nav.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
└── todo_project/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

### 2. Technologies Used
- **Backend Framework**: Python 3.11, Django (`>=4.2,<5.0`)
- **Database**: SQLite3 (`docker-data/db.sqlite3`)
- **Frontend**: Django Templates (HTML5) & CSS
- **Containerization**: Docker (`Dockerfile`, `.dockerignore`, bind-mount volume)

### 3. Docker Build & Run Commands

**Build the Docker image:**

```bash
docker build -t todo-app:v1 .
docker images
```

**Run the container with port mapping and persistent volume (macOS / Linux):**

```bash
docker run -d \
  --name todo-app \
  -p 8080:3000 \
  -v "$(pwd)/docker-data:/app/data" \
  todo-app:v1
```

**Run the container (Windows PowerShell):**

```powershell
docker run -d `
  --name todo-app `
  -p 8080:3000 `
  -v "${PWD}/docker-data:/app/data" `
  todo-app:v1
```

**Application URL:**

```text
http://localhost:8080
```

### 4. Volume Mapping & Data Persistence Test

`todo_project/settings.py` reads `DATA_DIR` (set to `/app/data` in the `Dockerfile`) and writes the SQLite database to `DATA_DIR / "db.sqlite3"`. With `-v "$(pwd)/docker-data:/app/data"`, all tasks are stored directly in `Evaluation/docker-data/db.sqlite3` on the host.

**Persistence Verification Steps:**

```bash
# Stop and remove the running container
docker stop todo-app
docker rm todo-app

# Recreate the container using the same volume mount
docker run -d \
  --name todo-app \
  -p 8080:3000 \
  -v "$(pwd)/docker-data:/app/data" \
  todo-app:v1
```

Refreshing `http://localhost:8080` confirms all previously created tasks remain available.

### 5. Useful Docker Commands

```bash
docker build -t todo-app:v1 .
docker images
docker run -d --name todo-app -p 8080:3000 -v "$(pwd)/docker-data:/app/data" todo-app:v1
docker ps
docker logs todo-app
docker exec todo-app ls -la /app/data
docker exec todo-app python manage.py test todo
docker stop todo-app
docker rm todo-app
```

---

## 📸 Submission Evidence (Screenshots)

### 1. Docker Image Build, `docker images`, and Container Stop/Remove
![Docker build, images, stop and remove](./screenshots/01-docker-build-stop-rm.jpg)

### 2. Recreated Container (`docker run`), `docker ps`, and `docker logs`
![Docker run, ps, and logs](./screenshots/02-docker-run-ps-logs.jpg)

### 3. Running Container in Docker Desktop (`todo-app` on Port `8080:3000`)
![Docker Desktop running container](./screenshots/03-docker-desktop-container.png)

### 4. Application Running in Browser (`http://localhost:8080`) with Persisted Tasks
![Todo app running in browser](./screenshots/04-browser-todo-app.png)

---

## 📌 Conclusion

In this examination project, the Django To-Do CRUD application was successfully containerized using Docker. By configuring `0.0.0.0:3000` binding, mapping host port `8080`, and mounting `./docker-data` to `/app/data`, the application runs reliably inside a container while preserving all SQLite task records across container restarts, removals, and recreations.

## How to Make (Step by Step)

1. Create the `Evaluation/` project directory with the Django source code (`manage.py`, `todo/`, `todo_project/`), `requirements.txt`, `Dockerfile`, `.dockerignore`, and `docker-data/`.
2. Configure `todo_project/settings.py` to accept external host headers and read `DATA_DIR` for SQLite storage.
3. Implement create, view, edit (update), toggle (complete), and delete views and templates in `todo/`.
4. Write the `Dockerfile` to install dependencies, expose port `3000`, run migrations, and bind to `0.0.0.0:3000`.
5. Build the image, run the container with `-v "$(pwd)/docker-data:/app/data"`, and verify persistence after `docker stop` and `docker rm`.

## Steps to Run

1. Open a terminal in the `Evaluation/` folder.
2. Build the Docker image using `docker build -t todo-app:v1 .`.
3. Start the container with `docker run -d --name todo-app -p 8080:3000 -v "$(pwd)/docker-data:/app/data" todo-app:v1`.
4. Open `http://localhost:8080` in a browser and test creating, editing, toggling, and deleting tasks.
5. Alternatively, for local setup without Docker: create a virtual environment (`python3 -m venv .venv && source .venv/bin/activate`), run `pip install -r requirements.txt`, `python manage.py migrate`, and `python manage.py runserver 0.0.0.0:3000`.

## 💡 Code Snippet

```dockerfile
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=3000 \
    DATA_DIR=/app/data

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p /app/data

EXPOSE 3000

CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:${PORT:-3000}"]
```

```python
DATA_DIR = Path(os.environ.get("DATA_DIR", BASE_DIR / "docker-data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DATA_DIR / "db.sqlite3",
    }
}
```

# Backend Development

**Author:** Augustiya Negi

A coursework repository containing backend development theory exercises, practical lab experiments, and small web applications. The repository includes JavaScript/Node.js, Express, Python, Flask, FastAPI, Django, MongoDB, SQLite, PostgreSQL, and Docker examples.

## Repository structure

```text
BackendDevlopment/
├── Backend Lab/
│   ├── eisenhower-todo/
│   ├── Experiment1/
│   ├── Experiment7,8/
│   ├── Experiment12/
│   ├── Experiment12B/
│   ├── Experiment13/
│   ├── Experiment15/
│   └── Experiment15B/
├── Backend Theory/
│   ├── L03 ... L08/
│   ├── L15, L19, L25, L26, L37-39/
│   ├── Assignment 1/
│   └── Assignment 2/
└── README.md
```

## Backend Lab

| Folder | What it covers |
|---|---|
| `eisenhower-todo` | Eisenhower Matrix task manager using Express, EJS, and MongoDB |
| `Experiment1` | HTML5 page and web fundamentals |
| `Experiment7,8` | JavaScript Todo application, ES6, DOM manipulation, and events |
| `Experiment12` | Node.js, Express routing, HTTP methods, and EJS |
| `Experiment12B` | Cookies, sessions, and state management |
| `Experiment13` | MongoDB and Mongoose |
| `Experiment15` | Django Todo application with SQLite |
| `Experiment15B` | Extended Django applications and API practice |

## Backend Theory

The theory section is organised lecture by lecture. See `Backend Theory/README.md` for the full table.

| Section | Main topics |
|---|---|
| `L03` to `L08` | Express and Flask setup, HTTP requests, FastAPI, sessions and cookies, web storage, EJS and Jinja templates |
| `L15 ORM and ODM` | SQLAlchemy and Mongoose |
| `L19 RESTful API Development` | FastAPI with SQLAlchemy, Pydantic validation |
| `L25`, `L26` | Express API, Django student system |
| `L37-39 Docker` | Containerised FastAPI |
| `Assignment 1`, `Assignment 2` | Notes app with localStorage, PostgreSQL JSONB |

## Getting started

### Requirements

- Node.js and npm for JavaScript projects
- Python for Python projects
- MongoDB Community Server for projects that use MongoDB
- Docker Desktop for the Docker lectures

Install dependencies separately inside the project you want to run. Not every folder uses the same dependencies.

### Run a Node.js project

```bash
cd "Backend Lab/eisenhower-todo"
npm install
node server.js
```

Follow the individual project's README for its database configuration and local URL. Other Node.js exercises have their own `package.json` files and should be run from their respective folders.

### Run a Python project

Open the relevant Python project folder, create and activate a virtual environment, install the dependencies listed in its `requirements.txt` or `pyproject.toml`, and run its documented entry point. Django projects can be started with:

```bash
python manage.py migrate
python manage.py runserver
```

Run these commands from the folder containing that project's `manage.py`.

## Notes

- This repository intentionally keeps exercises in separate folders because they demonstrate different topics and may use different frameworks or dependency versions.
- Install dependencies within the specific project rather than at the repository root.
- Database-backed examples may require a local MongoDB service or their included SQLite database.

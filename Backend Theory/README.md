# Backend Development: Theory

Lecture-wise exercises and assignments from the Backend Development course, in the order they were taught. Each folder is a self-contained project with its own dependencies, so install packages inside the folder you want to run.

**Author:** Augustiya Negi

## Contents

| Folder | What it covers |
|---|---|
| `L03 Setting Up the Backend Environment` | Node.js and Express setup, routes, EJS, and a first Flask app (Tasks 1-8) |
| `L03 Setting Up the Backend Environment (Express Demo)` | The Express and EJS student demo from the lecture |
| `L04 HTTP Requests, DevTools, CURL, Postman, and fetch` | HTTP methods, request bodies, and testing APIs (Tasks 1-5) |
| `L05 RESTful APIs and FastAPI` | FastAPI routes, query and path parameters, and validation |
| `L06 Managing Server-side Session, Cookie, and State Management` | Express sessions and cookies |
| `L07 Web Storage APIs and DevTools` | localStorage and sessionStorage, plus a to-do list (Tasks 1-7) |
| `L08 Server-Side Rendering and Templating Engines` | EJS with Express and Jinja2 with FastAPI (Tasks 1-5) |
| `L15 ORM and ODM` | SQLAlchemy (`orm-sqlalchemy`) and Mongoose (`odm-mongoose`) |
| `L19 RESTful API Development` | Student API with FastAPI and SQLAlchemy, and Pydantic data validation |
| `L25 Express REST API` | Express API with JSON middleware |
| `L26 Django Student System` | Django project with models, views, URLs, and middleware |
| `L37-39 Docker` | Containerised FastAPI student API |
| `Assignment 1` | Notes app built with localStorage, in a multi-file and a single-file version |
| `Assignment 2` | PostgreSQL as SQL and NoSQL using JSONB |

## Running a project

Node.js projects:

```bash
npm install
node server.js
```

Some folders use `app.js` instead of `server.js`; check the project's `package.json`.

Python projects:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Flask files run with `python app.py`. The Django project in `L26 Django Student System/student_system` runs with:

```bash
python manage.py migrate
python manage.py runserver
```

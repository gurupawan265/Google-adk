# FastAPI Todo App

A simple todo application built with FastAPI and SQLite, served with a vanilla JavaScript frontend.

## Features

- Create, list, get, update, and delete todos
- Toggle a todo's completed status (with strikethrough in the UI)
- SQLite persistence (standard `sqlite3` module)
- Database path configurable via `DB_PATH` environment variable (defaults to `todos.db`)
- 404 responses for missing todo IDs
- In-memory data reset between tests via pytest fixtures using `tmp_path`
- Web UI served at `/` with static assets at `/static/`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serve the web UI (`index.html`) |
| `GET` | `/todos/` | List all todos |
| `POST` | `/todos/` | Create a todo (body: `title`, `description`, `completed`) |
| `GET` | `/todos/{id}` | Get a single todo (404 if missing) |
| `PUT` | `/todos/{id}` | Update a todo (404 if missing) |
| `PATCH` | `/todos/{id}/toggle` | Flip a todo's completed status (404 if missing) |
| `DELETE` | `/todos/{id}` | Delete a todo (204 on success, 404 if missing) |

Todo fields:
- `id` (int, auto-assigned)
- `title` (string, required)
- `description` (string, optional, default `""`)
- `completed` (bool, default `false`)

## Setup

1. Clone or navigate to this directory.
2. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# or
source .venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
```

## Running the App

```bash
uvicorn app:app
```

The app will be available at `http://127.0.0.1:8000`.

To use a custom database path:

```bash
DB_PATH=my_todos.db uvicorn app:app
```

Open `http://127.0.0.1:8000/` in your browser to use the UI.

## Running the Tests

```bash
pytest -q
```

Tests use pytest fixtures with `tmp_path` so each test gets a fresh SQLite database in a temporary directory — the default `todos.db` is never touched.

## Files

- `app.py` — FastAPI application with SQLite backend and all API routes
- `static/index.html` — Vanilla JavaScript frontend
- `test_app.py` — pytest tests using FastAPI's `TestClient`
- `requirements.txt` — Python dependencies
- `.gitignore` — Excludes databases, caches, and virtual environments

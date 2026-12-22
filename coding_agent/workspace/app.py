import os
from pathlib import Path
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

BASE_DIR = Path(__file__).parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


def get_db_path() -> str:
    return os.environ.get("DB_PATH", "todos.db")


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    return conn


class Todo(BaseModel):
    id: int | None = None
    title: str
    description: str = ""
    completed: bool = False


class TodoCreate(BaseModel):
    title: str
    description: str = ""
    completed: bool = False


@app.post("/todos/", status_code=201, response_model=Todo)
def create_todo(todo: TodoCreate):
    conn = _connect()
    try:
        cursor = conn.execute(
            "INSERT INTO todos (title, description, completed) VALUES (?, ?, ?)",
            (todo.title, todo.description, int(todo.completed)),
        )
        conn.commit()
        todo_id = cursor.lastrowid
        return Todo(
            id=todo_id,
            title=todo.title,
            description=todo.description,
            completed=todo.completed,
        )
    finally:
        conn.close()


@app.get("/todos/", response_model=list[Todo])
def list_todos():
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT id, title, description, completed FROM todos ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT id, title, description, completed FROM todos WHERE id = ?",
            (todo_id,),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        return dict(row)
    finally:
        conn.close()


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_update: TodoCreate):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT id FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        conn.execute(
            "UPDATE todos SET title = ?, description = ?, completed = ? WHERE id = ?",
            (
                todo_update.title,
                todo_update.description,
                int(todo_update.completed),
                todo_id,
            ),
        )
        conn.commit()
        return Todo(
            id=todo_id,
            title=todo_update.title,
            description=todo_update.description,
            completed=todo_update.completed,
        )
    finally:
        conn.close()


@app.patch("/todos/{todo_id}/toggle", response_model=Todo)
def toggle_todo(todo_id: int):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT id, title, description, completed FROM todos WHERE id = ?",
            (todo_id,),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        new_completed = not bool(row["completed"])
        conn.execute(
            "UPDATE todos SET completed = ? WHERE id = ?",
            (int(new_completed), todo_id),
        )
        conn.commit()
        return {
            "id": todo_id,
            "title": row["title"],
            "description": row["description"],
            "completed": new_completed,
        }
    finally:
        conn.close()


@app.get("/")
def root():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    conn = _connect()
    try:
        cursor = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Todo not found")
        return None
    finally:
        conn.close()

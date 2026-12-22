import pytest
from fastapi.testclient import TestClient

import app as app_module


@pytest.fixture
def db_path(tmp_path, monkeypatch):
    """Give each test its own fresh SQLite database in tmp_path."""
    path = tmp_path / "todos.db"
    monkeypatch.setenv("DB_PATH", str(path))
    return path


class TestTodoApp:
    def test_create_todo(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.post(
                "/todos/",
                json={"title": "Buy milk", "description": "From the store"},
            )
            assert response.status_code == 201
            data = response.json()
            assert data["id"] == 1
            assert data["title"] == "Buy milk"
            assert data["description"] == "From the store"
            assert data["completed"] is False

    def test_create_todo_defaults(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.post("/todos/", json={"title": "Read book"})
            assert response.status_code == 201
            data = response.json()
            assert data["completed"] is False

    def test_list_todos_empty(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.get("/todos/")
            assert response.status_code == 200
            assert response.json() == []

    def test_list_todos(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "First"})
            client.post("/todos/", json={"title": "Second"})
            response = client.get("/todos/")
            assert response.status_code == 200
            data = response.json()
            assert len(data) == 2
            assert data[0]["id"] == 1
            assert data[1]["id"] == 2

    def test_get_todo(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "Todo one"})
            response = client.get("/todos/1")
            assert response.status_code == 200
            assert response.json()["title"] == "Todo one"

    def test_get_todo_not_found(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.get("/todos/999")
            assert response.status_code == 404

    def test_update_todo(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "Old", "completed": False})
            response = client.put(
                "/todos/1", json={"title": "New", "completed": True}
            )
            assert response.status_code == 200
            data = response.json()
            assert data["title"] == "New"
            assert data["completed"] is True

    def test_update_todo_not_found(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.put("/todos/5", json={"title": "X"})
            assert response.status_code == 404

    def test_delete_todo(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "To delete"})
            response = client.delete("/todos/1")
            assert response.status_code == 204
            list_response = client.get("/todos/")
            assert list_response.json() == []

    def test_delete_todo_not_found(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.delete("/todos/42")
            assert response.status_code == 404

    def test_tests_do_not_touch_default_db(self, db_path, monkeypatch):
        """Verify tests use tmp_path DB, not the default todos.db."""
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "Temp"})
        import os

        assert not os.path.exists("todos.db")

    def test_toggle_todo_false_to_true(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "Task", "completed": False})
            response = client.patch("/todos/1/toggle")
            assert response.status_code == 200
            data = response.json()
            assert data["id"] == 1
            assert data["completed"] is True

    def test_toggle_todo_true_to_false(self, db_path):
        with TestClient(app_module.app) as client:
            client.post("/todos/", json={"title": "Task", "completed": True})
            response = client.patch("/todos/1/toggle")
            assert response.status_code == 200
            data = response.json()
            assert data["id"] == 1
            assert data["completed"] is False

    def test_toggle_todo_not_found(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.patch("/todos/999/toggle")
            assert response.status_code == 404

    def test_root_returns_html(self, db_path):
        with TestClient(app_module.app) as client:
            response = client.get("/")
            assert response.status_code == 200
            assert "text/html" in response.headers["content-type"]

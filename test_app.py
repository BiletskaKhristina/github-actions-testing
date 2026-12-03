
import json
import sqlite3
import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    db_path = tmp_path / "test.db"
    json_path = tmp_path / "tasks.json"

    application = create_app(str(db_path), str(json_path))

    application.config["TESTING"] = True
    application.config["DB_PATH"] = str(db_path)
    application.config["JSON_PATH"] = str(json_path)

    return application


@pytest.fixture
def client(app):
    return app.test_client()


def test_get_tasks_empty(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json == []


def test_create_task(client, app):
    response = client.post(
        "/tasks",
        json={"title": "Вивчити pytest"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Вивчити pytest"

    conn = sqlite3.connect(app.config["DB_PATH"])
    task = conn.execute(
        "SELECT title FROM tasks WHERE id = ?",
        (response.json["id"],)
    ).fetchone()
    conn.close()

    assert task[0] == "Вивчити pytest"

    with open(app.config["JSON_PATH"], encoding="utf-8") as file:
        tasks = json.load(file)

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Вивчити pytest"


def test_create_task_invalid(client):
    response = client.post(
        "/tasks",
        json={"title": ""}
    )

    assert response.status_code == 400
    assert response.json["error"] == "Title is required"


def test_get_tasks_after_creation(client):
    client.post("/tasks", json={"title": "Перше завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["title"] == "Перше завдання"

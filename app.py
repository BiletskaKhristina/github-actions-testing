
import sqlite3
import json
from flask import Flask, request, jsonify


def init_db(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def export_tasks(db_path, json_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    tasks = [
        dict(row)
        for row in conn.execute(
            "SELECT id, title FROM tasks ORDER BY id"
        ).fetchall()
    ]

    conn.close()

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def create_app(db_path, json_path):
    app = Flask(__name__)

    init_db(db_path)

    @app.route("/tasks", methods=["GET"])
    def get_tasks():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row

        tasks = [
            dict(row)
            for row in conn.execute(
                "SELECT id, title FROM tasks ORDER BY id"
            ).fetchall()
        ]

        conn.close()

        return jsonify(tasks), 200

    @app.route("/tasks", methods=["POST"])
    def create_task():
        data = request.get_json(silent=True) or {}
        title = data.get("title")

        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Title is required"}), 400

        conn = sqlite3.connect(db_path)
        cursor = conn.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title.strip(),)
        )
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()

        export_tasks(db_path, json_path)

        return jsonify({
            "id": task_id,
            "title": title.strip()
        }), 201

    return app

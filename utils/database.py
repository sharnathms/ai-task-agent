import sqlite3
from datetime import datetime
import os

class TaskDatabase:
    def __init__(self, db_path: str = "data/tasks.db"):
        os.makedirs("data", exist_ok=True)
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                original TEXT NOT NULL,
                summary TEXT,
                category TEXT,
                priority TEXT,
                deadline TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT,
                updated_at TEXT
            )
        """)
        conn.commit()
        conn.close()

    def add_task(self, task_data: dict) -> int:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute("""
            INSERT INTO tasks (original, summary, category, priority, deadline, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, 'Pending', ?, ?)
        """, (
            task_data["original"],
            task_data["summary"],
            task_data["category"],
            task_data["priority"],
            task_data["deadline"],
            now, now
        ))
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return task_id

    def get_all_tasks(self) -> list:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM tasks 
            ORDER BY CASE priority 
                WHEN 'High' THEN 1 
                WHEN 'Medium' THEN 2 
                ELSE 3 END, created_at DESC
        """)
        tasks = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return tasks

    def update_status(self, task_id: int, status: str) -> bool:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status=?, updated_at=? WHERE id=?",
                      (status, datetime.now().isoformat(), task_id))
        updated = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return updated

    def delete_task(self, task_id: int) -> bool:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return deleted

    def get_task_by_id(self, task_id: int) -> dict:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE id=?", (task_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
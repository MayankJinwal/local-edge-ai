import sqlite3

class MemoryStore:
    def __init__(self, db_path: str = "chat_history.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)""")

    def add_message(self, role: str, content: str):

        with sqlite3.connect(self.db_path) as conn:

            conn.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))

    def get_recent_messages(self, limit: int = 10) -> list[dict]:

        with sqlite3.connect(self.db_path) as conn:

            cursor = conn.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?", (limit,))

            rows = cursor.fetchall()

            return [{"role": row[0], "content": row[1]} for row in reversed(rows)]
import sqlite3
from contextlib import closing

class Recovery:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS tasks (id TEXT PRIMARY KEY, result TEXT)')
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.execute('PRAGMA synchronous=FULL')
        return db
    def submit(self, task_id):
        with closing(self.connect()) as db, db:
            db.execute('INSERT OR IGNORE INTO tasks(id) VALUES (?)', (task_id,))
    def pending(self):
        with closing(self.connect()) as db:
            return [r[0] for r in db.execute('SELECT id FROM tasks WHERE result IS NULL ORDER BY id')]
    def complete(self, task_id, result):
        if not isinstance(result, str):
            raise ValueError('result must be text')
        with closing(self.connect()) as db, db:
            return db.execute('UPDATE tasks SET result=? WHERE id=? AND result IS NULL', (result, task_id)).rowcount == 1

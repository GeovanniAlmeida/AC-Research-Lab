import sqlite3
from contextlib import closing

class Receiver:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS effects (id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
    def apply(self, operation_id, payload):
        if not isinstance(operation_id, str) or not operation_id or not isinstance(payload, str):
            raise ValueError("invalid operation")
        with closing(sqlite3.connect(self.path, timeout=10)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT payload FROM effects WHERE id=?", (operation_id,)).fetchone()
            if row is not None:
                if row[0] != payload:
                    raise ValueError("operation payload conflict")
                return False
            db.execute("INSERT INTO effects VALUES (?,?)", (operation_id, payload))
            return True

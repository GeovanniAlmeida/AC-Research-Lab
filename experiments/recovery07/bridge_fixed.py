from contextlib import closing

class Bridge:
    def __init__(self, recovery, receiver):
        self.recovery = recovery
        self.receiver = receiver
        with closing(recovery.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS payload_contract(id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
    def run(self, operation_id, payload, lease=60):
        if not isinstance(operation_id,str) or not operation_id or not isinstance(payload,str):
            raise ValueError("invalid operation")
        with closing(self.recovery.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT payload FROM payload_contract WHERE id=?", (operation_id,)).fetchone()
            if row is None:
                if db.execute("SELECT 1 FROM jobs WHERE id=?", (operation_id,)).fetchone():
                    raise ValueError("legacy job requires reconciliation")
                db.execute("INSERT INTO payload_contract VALUES (?,?)", (operation_id,payload))
                db.execute("INSERT INTO jobs(id) VALUES (?)", (operation_id,))
            elif row[0] != payload:
                raise ValueError("operation payload conflict")
        token = self.recovery.claim(operation_id,lease)
        if token is None:
            return False
        self.receiver.apply(operation_id,payload)
        return self.recovery.complete(operation_id,token,payload)

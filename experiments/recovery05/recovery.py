import sqlite3, time, uuid
from contextlib import closing
class Recovery:
    def __init__(self,path):
        self.path=path
        with closing(self.connect()) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, token TEXT, expires REAL, result TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS clock_guard(id INTEGER PRIMARY KEY CHECK(id=1), high REAL NOT NULL)')
            db.execute('INSERT OR IGNORE INTO clock_guard VALUES(1,?)',(time.time(),))
    def checked_now(self,db):
        now=time.time()
        high=db.execute('SELECT high FROM clock_guard WHERE id=1').fetchone()[0]
        if now < high: raise RuntimeError('clock rollback detected')
        db.execute('UPDATE clock_guard SET high=? WHERE id=1',(now,))
        return now
    def connect(self):
        db=sqlite3.connect(self.path,timeout=10)
        db.execute('PRAGMA synchronous=FULL')
        return db
    def submit(self,id):
        with closing(self.connect()) as db, db:
            db.execute('INSERT OR IGNORE INTO jobs(id) VALUES (?)',(id,))
    def claim(self,id,lease=60):
        if not 0 < lease <= 3600: raise ValueError('invalid lease')
        token=uuid.uuid4().hex
        with closing(self.connect()) as db, db:
            db.execute('BEGIN IMMEDIATE')
            now=self.checked_now(db)
            n=db.execute('UPDATE jobs SET token=?, expires=? WHERE id=? AND result IS NULL AND (token IS NULL OR expires<=?)',(token,now+lease,id,now)).rowcount
            return token if n else None
    def complete(self,id,token,result):
        if not isinstance(result,str): raise ValueError('result must be text')
        with closing(self.connect()) as db, db:
            db.execute('BEGIN IMMEDIATE')
            return db.execute('UPDATE jobs SET result=?,token=NULL,expires=NULL WHERE id=? AND token=? AND expires>? AND result IS NULL',(result,id,token,self.checked_now(db))).rowcount==1
    def renew(self,id,token,lease=60):
        if not 0 < lease <= 3600: raise ValueError('invalid lease')
        with closing(self.connect()) as db, db:
            db.execute('BEGIN IMMEDIATE')
            now=self.checked_now(db)
            return db.execute('UPDATE jobs SET expires=MAX(expires,?) WHERE id=? AND token=? AND expires>? AND result IS NULL',(now+lease,id,token,now)).rowcount==1
    def backup(self, destination):
        import os
        if os.path.exists(destination):
            raise FileExistsError(destination)
        fd=os.open(destination,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
        os.close(fd)
        with closing(self.connect()) as source, closing(sqlite3.connect(destination)) as target:
            source.backup(target)
            if target.execute('PRAGMA integrity_check').fetchall()!=[('ok',)]:
                raise RuntimeError('backup integrity check failed')

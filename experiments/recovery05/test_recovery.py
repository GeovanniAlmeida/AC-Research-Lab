import tempfile, unittest, time
from concurrent.futures import ThreadPoolExecutor
from recovery import Recovery
class Tests(unittest.TestCase):
    def setUp(self):
        self.d=tempfile.TemporaryDirectory(); self.addCleanup(self.d.cleanup)
        self.r=Recovery(self.d.name+'/db'); self.r.submit('a')
    def test_concurrency(self):
        with ThreadPoolExecutor(max_workers=20) as pool:
            tokens=list(pool.map(lambda _:self.r.claim('a'),range(100)))
        self.assertEqual(sum(t is not None for t in tokens),1)
    def test_expiry(self):
        old=self.r.claim('a',.01); time.sleep(.04); new=self.r.claim('a')
        self.assertIsNotNone(new); self.assertFalse(self.r.complete('a',old,'old')); self.assertTrue(self.r.complete('a',new,'new'))
    def test_restart(self):
        t=self.r.claim('a'); r=Recovery(self.r.path); self.assertIsNone(r.claim('a')); self.assertTrue(r.complete('a',t,'ok')); self.assertIsNone(r.claim('a'))
    def test_invalid(self):
        with self.assertRaises(ValueError): self.r.claim('a',0)
    def test_renew(self):
        t=self.r.claim('a',10)
        self.assertFalse(self.r.renew('a','wrong',20))
        self.assertTrue(self.r.renew('a',t,20))
        self.assertIsNone(self.r.claim('a'))
        self.assertTrue(self.r.complete('a',t,'ok'))
        self.assertFalse(self.r.renew('a',t))
    def test_expired_renew(self):
        t=self.r.claim('a',.01)
        time.sleep(.04)
        self.assertFalse(self.r.renew('a',t))
        new=self.r.claim('a')
        self.assertIsNotNone(new)
        self.assertFalse(self.r.renew('a',t))
    def test_backup_restore(self):
        p=self.d.name+'/backup.db'
        self.r.backup(p)
        restored=Recovery(p)
        self.assertIsNotNone(restored.claim('a'))
        with self.assertRaises(FileExistsError): self.r.backup(p)
        self.assertIsNotNone(self.r.claim('a'))
    def test_clock_rollback(self):
        from unittest.mock import patch
        t=self.r.claim('a')
        earlier=time.time()-3600
        with patch('recovery.time.time',return_value=earlier):
            with self.assertRaises(RuntimeError): self.r.complete('a',t,'bad')
            with self.assertRaises(RuntimeError): self.r.renew('a',t)
            with self.assertRaises(RuntimeError): self.r.claim('a')
        self.assertTrue(self.r.complete('a',t,'ok'))
if __name__=='__main__': unittest.main()

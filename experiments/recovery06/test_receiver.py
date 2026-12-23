import unittest, tempfile, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from receiver import Receiver
class Tests(unittest.TestCase):
    def setUp(self):
        self.d=tempfile.TemporaryDirectory(); self.addCleanup(self.d.cleanup)
        self.p=self.d.name+'/db'; self.r=Receiver(self.p)
    def test_duplicate(self):
        self.assertTrue(self.r.apply('a','x')); self.assertFalse(self.r.apply('a','x'))
    def test_conflict(self):
        self.r.apply('a','x')
        with self.assertRaises(ValueError): self.r.apply('a','y')
    def test_concurrency(self):
        with ThreadPoolExecutor(max_workers=20) as pool:
            self.assertEqual(sum(pool.map(lambda _:self.r.apply('a','x'),range(100))),1)
    def test_crash_after_commit(self):
        p=subprocess.run([sys.executable,'-c','from receiver import Receiver; import os,sys; Receiver(sys.argv[1]).apply("a","x"); os._exit(7)',self.p])
        self.assertEqual(p.returncode,7); self.assertFalse(Receiver(self.p).apply('a','x'))
    def test_invalid(self):
        with self.assertRaises(ValueError): self.r.apply('','x')

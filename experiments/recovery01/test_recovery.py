import tempfile, unittest, os, subprocess, sys
from recovery import Recovery
class Tests(unittest.TestCase):
    def test_restart(self):
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,'tasks.db'); r=Recovery(p); r.submit('a')
            self.assertEqual(Recovery(p).pending(),['a'])
    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            r=Recovery(os.path.join(d,'tasks.db')); r.submit('a'); r.submit('a')
            self.assertEqual(r.pending(),['a']); self.assertTrue(r.complete('a','ok')); self.assertFalse(r.complete('a','other')); self.assertEqual(r.pending(),[])
    def test_abrupt_exit(self):
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,'tasks.db')
            proc=subprocess.run([sys.executable,'-c','from recovery import Recovery; import sys, os; Recovery(sys.argv[1]).submit("a"); os._exit(7)',p])
            self.assertEqual(proc.returncode,7); self.assertEqual(Recovery(p).pending(),['a'])
if __name__=='__main__': unittest.main()

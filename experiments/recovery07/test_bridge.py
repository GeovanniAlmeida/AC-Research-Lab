import sys, tempfile, unittest, sqlite3
from pathlib import Path
from unittest.mock import patch
root = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(root/'recovery05'), str(root/'recovery06')]
from recovery import Recovery
from receiver import Receiver
from bridge import Bridge

class Tests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.r = Recovery(self.d.name+'/jobs.db')
        self.s = Receiver(self.d.name+'/effects.db')
        self.b = Bridge(self.r,self.s)
    def test_normal(self):
        self.assertTrue(self.b.run('a','x'))
        self.assertFalse(self.b.run('a','x'))
    def test_interruption(self):
        with patch('recovery.time.time',return_value=2000000000):
            with patch.object(self.r,'complete',side_effect=RuntimeError('interrupted')):
                with self.assertRaises(RuntimeError):
                    self.b.run('a','x',lease=1)
        with patch('recovery.time.time',return_value=2000000002):
            self.assertTrue(self.b.run('a','x'))
        with sqlite3.connect(self.s.path) as db:
            self.assertEqual(db.execute('SELECT id,payload FROM effects').fetchall(),[('a','x')])
    def test_conflict_after_interruption(self):
        with patch('recovery.time.time',return_value=2000000000):
            with patch.object(self.r,'complete',side_effect=RuntimeError('interrupted')):
                with self.assertRaises(RuntimeError):
                    self.b.run('a','x',lease=1)
        with patch('recovery.time.time',return_value=2000000002):
            with self.assertRaises(ValueError):
                self.b.run('a','y')
if __name__ == '__main__':
    unittest.main()

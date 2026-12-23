from test_bridge import Tests as BridgeTests
from unittest.mock import patch
import unittest

class PayloadTests(unittest.TestCase):
    setUp = BridgeTests.setUp
    def test_completed_conflict(self):
        self.assertTrue(self.b.run('a','x'))
        with self.assertRaises(ValueError):
            self.b.run('a','y')
    def test_conflict_before_effect(self):
        with patch('recovery.time.time',return_value=2000000000):
            with patch.object(self.s,'apply',side_effect=RuntimeError('interrupted')):
                with self.assertRaises(RuntimeError):
                    self.b.run('a','x',lease=1)
        with patch('recovery.time.time',return_value=2000000002):
            with self.assertRaises(ValueError):
                self.b.run('a','y')

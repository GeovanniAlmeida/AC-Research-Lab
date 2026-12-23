import unittest
from test_bridge import Tests as Original
from test_payload_contract import PayloadTests
from bridge_fixed import Bridge
class FixedTests(Original, PayloadTests):
    def setUp(self):
        Original.setUp(self)
        self.b=Bridge(self.r,self.s)
    def test_legacy_preserved(self):
        self.r.submit('legacy')
        with self.assertRaises(ValueError):
            self.b.run('legacy','x')
        token=self.r.claim('legacy')
        self.assertIsNotNone(token)
        self.assertTrue(self.r.complete('legacy',token,'original'))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            self.b.run('','x')
if __name__=='__main__':
    unittest.main()

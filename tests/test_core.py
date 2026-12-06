import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertFalse(core.is_public_ip('169.254.169.254')); self.assertTrue(core.is_public_ip('8.8.8.8'))
if __name__=='__main__': unittest.main()

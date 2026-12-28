import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from phishguard import scan
class T(unittest.TestCase):
    def test_official(self): self.assertLess(scan('https://www.facebook.com')['score'],30)
    def test_fake(self): self.assertGreaterEqual(scan('http://facebook-login-verify.example.com/otp')['score'],30)
    def test_ip(self): self.assertGreaterEqual(scan('http://192.168.1.1/verify')['score'],40)
if __name__=='__main__': unittest.main()

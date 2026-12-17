import unittest
from main import sisa_cuti
class T(unittest.TestCase):
    def test_sisa(self): self.assertEqual(sisa_cuti(12,5,3),4)
if __name__=="__main__": unittest.main()

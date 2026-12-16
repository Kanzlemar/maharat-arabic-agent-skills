
import sys, unittest
sys.path.insert(0,"src")
from maharat.text import normalize_arabic, dialect_hint, contains_arabic
class T(unittest.TestCase):
    def test_normalize(self): self.assertEqual(normalize_arabic("الإجابةُ الصحيحة"),"الاجابه الصحيحه")
    def test_dialect(self): self.assertEqual(dialect_hint("عايز اعرف كده ليه")["dialect"],"egyptian")
    def test_contains(self): self.assertTrue(contains_arabic("مرحبا")); self.assertFalse(contains_arabic("hello"))
if __name__=="__main__": unittest.main()

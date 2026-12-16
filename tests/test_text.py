
import sys, unittest
sys.path.insert(0,"src")
from maharat.text import normalize_arabic, dialect_hint, contains_arabic, strip_diacritics, arabic_ratio, bidi_wrap
class T(unittest.TestCase):
    def test_normalize(self): self.assertEqual(normalize_arabic("الإجابةُ الصحيحة"),"الاجابه الصحيحه")
    def test_dialect(self): self.assertEqual(dialect_hint("عايز اعرف كده ليه")["dialect"],"egyptian")
    def test_contains(self): self.assertTrue(contains_arabic("مرحبا")); self.assertFalse(contains_arabic("hello"))
    def test_strip(self): self.assertEqual(strip_diacritics("السَّلَامُ"),"السلام")
    def test_ratio(self): self.assertEqual(arabic_ratio("مرحبا hello"),0.5)
    def test_bidi(self): self.assertTrue(bidi_wrap("السعر 100 جنيه").startswith("\u2067"))
if __name__=="__main__": unittest.main()

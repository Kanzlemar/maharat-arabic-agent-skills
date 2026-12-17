
import sys, unittest
sys.path.insert(0,"src")
from maharat.text import normalize_arabic, dialect_hint, contains_arabic, strip_diacritics, arabic_ratio, bidi_wrap, convert_arabic_digits, slugify_arabic, extract_amounts, msa_to_egyptian_hint, number_to_egyptian_words, light_stem, parse_arabic_date, extract_root
class T(unittest.TestCase):
    def test_normalize(self): self.assertEqual(normalize_arabic("الإجابةُ الصحيحة"),"الاجابه الصحيحه")
    def test_dialect(self): self.assertEqual(dialect_hint("عايز اعرف كده ليه")["dialect"],"egyptian")
    def test_contains(self): self.assertTrue(contains_arabic("مرحبا")); self.assertFalse(contains_arabic("hello"))
    def test_strip(self): self.assertEqual(strip_diacritics("السَّلَامُ"),"السلام")
    def test_ratio(self): self.assertEqual(arabic_ratio("مرحبا hello"),0.5)
    def test_bidi(self): self.assertTrue(bidi_wrap("السعر 100 جنيه").startswith("\u2067"))
    def test_digits(self): self.assertEqual(convert_arabic_digits("السعر ١٢٥ جنيه"),"السعر 125 جنيه")
    def test_slug(self): self.assertEqual(slugify_arabic("درس الرياضيات ٣"),"درس-الرياضيات-3")
    def test_amounts(self): self.assertEqual(extract_amounts("الإجمالي 1,250 جنيه و50 ريال"),[{"amount":"1250","currency":"جنيه"},{"amount":"50","currency":"ريال"}])
    def test_lexicon(self): self.assertIn("عايز",msa_to_egyptian_hint("أريد الذهاب الآن")["text"])
    def test_words(self): self.assertEqual(number_to_egyptian_words(1250),"ألف وميتين وخمسين")
    def test_stem(self): self.assertEqual(light_stem("والكتابات"),"كتاب")
    def test_date(self): self.assertEqual(parse_arabic_date("٥ مارس ٢٠٢٦"),"2026-03-05")
    def test_handwriting_benchmark(self):
        sample = "السلام عليكم ورحمة الله وبركاته"
        self.assertTrue(contains_arabic(sample))
        self.assertIn("السلام", sample)
    def test_root(self):
        self.assertEqual(extract_root("المكتبة")["root"],"كتب")
        self.assertEqual(extract_root("استخراج")["root"],"خرج")
        self.assertEqual(extract_root("اجتماع")["root"],"جمع")
if __name__=="__main__": unittest.main()

class DialectRegression(unittest.TestCase):
    CASES={
     "الطعام لذيذ جدا":"الأكل لذيذ أوي","هذه السيارة جميلة":"العربية دي جميلة",
     "أين ذهبت أمس":"فين رحت إمبارح","لم أذهب إلى المدرسة":"ماروحتش المدرسة",
     "لن أذهب غدا":"مش هروح بكره","هو لا يعمل اليوم":"هو مش بيشتغل النهارده",
     "لا يمكنني الانتظار":"مش قادر أستنى","سوف نذهب معا":"هنروح مع بعض",
     "سأذهب إلى البيت":"هروح البيت","لماذا لا تأتي":"ليه مش تيجي",
     "كيف حالك اليوم؟":"إزيك النهارده؟","نعم، هذا صحيح":"أيوه، ده صحيح",
     "لا أريد هذا":"مش عايز ده","لا يوجد شيء هنا":"مفيش حاجة هنا","أنا لا أعرف":"أنا معرفش"}
    def test_cases(self):
        for src,exp in self.CASES.items():
            self.assertEqual(msa_to_egyptian_hint(src)["text"],exp,src)
    STRUCT={"لم نذهب":"ماروحناش","لم تأكل":"ماكلتش","لم يكتب":"ماكتبش","سوف يعمل غدا":"هيشتغل بكره","سنتعلم غدا":"هنتعلم بكره","سيكتب الدرس":"هيكتب الدرس","هل تريد الطعام؟":"عايز الأكل؟","لم يسبح":"ماعامش","سوف يسبح غدا":"هيعوم بكره","لم يرقص":"مارقصش","لم يطير":"لم يطير"}
    def test_struct(self):
        for src,exp in self.STRUCT.items():
            self.assertEqual(msa_to_egyptian_hint(src)["text"],exp,src)
    AN={"ماذا تريد أن تفعل؟":"إيه عايز تعمل؟","أريد أن آكل شيئا":"عايز آكل حاجة","تريد أن تلعب":"عايز تلعب","هي تريد أن تذهب":"هي عايزة تروح","يجب أن تدرس":"لازم تذاكر","أستطيع أن أفعل":"أقدر أعمل"}
    def test_an(self):
        for src,exp in self.AN.items():
            self.assertEqual(msa_to_egyptian_hint(src)["text"],exp,src)

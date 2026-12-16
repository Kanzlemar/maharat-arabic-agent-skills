
import re, unicodedata
_DIACRITICS=re.compile(r"[\u064b-\u0652\u0670\u0640]")
_EGYPTIAN={"عايز","عاوز","كده","ازيك","إزيك","علشان","عشان","دلوقتي","اوي","أوي","مش","ليه","فين","امتى","إمتى","بتاع","كمان","لسه","خلاص","تمام"}
def contains_arabic(text): return bool(re.search(r"[\u0600-\u06ff]", text or ""))
def normalize_arabic(text, *, strip_diacritics=True, normalize_alef=True, normalize_ya=True):
    """Return a search-friendly Arabic form. Keep the original for display."""
    out=unicodedata.normalize("NFKC", text or "")
    if strip_diacritics: out=_DIACRITICS.sub("", out)
    if normalize_alef: out=re.sub(r"[إأآٱ]", "ا", out)
    if normalize_ya: out=out.replace("ى", "ي")
    out=out.replace("ة", "ه")
    return re.sub(r"\s+", " ", out).strip()
def dialect_hint(text):
    """Heuristic only: returns egyptian, arabic, or unknown with matched markers."""
    words=set(re.findall(r"[\u0600-\u06ff]+", text or ""))
    hits=sorted(words & _EGYPTIAN)
    if hits: return {"dialect":"egyptian","confidence":"heuristic","markers":hits}
    if contains_arabic(text): return {"dialect":"arabic","confidence":"heuristic","markers":[]}
    return {"dialect":"unknown","confidence":"heuristic","markers":[]}

def strip_diacritics(text):
    """Remove Arabic vowel marks and tatweel, preserving letters."""
    return _DIACRITICS.sub("", unicodedata.normalize("NFKC", text or ""))
def arabic_ratio(text):
    """Share of alphabetic characters that are Arabic script (0.0-1.0)."""
    letters=[c for c in (text or "") if c.isalpha()]
    if not letters: return 0.0
    return round(sum(1 for c in letters if "\u0600" <= c <= "\u06ff")/len(letters),4)
def bidi_wrap(text, direction="rtl"):
    """Wrap mixed-direction text in Unicode isolates for safe display."""
    if direction not in ("rtl","ltr"): raise ValueError("direction must be rtl or ltr")
    start="\u2067" if direction=="rtl" else "\u2066"
    return start+(text or "")+"\u2069"

_ARABIC_DIGITS=str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹","01234567890123456789")
def convert_arabic_digits(text):
    """Convert Arabic-Indic and Eastern Arabic digits to Western digits."""
    return (text or "").translate(_ARABIC_DIGITS)
def slugify_arabic(text):
    """URL-safe slug keeping Arabic letters; spaces become hyphens."""
    out=normalize_arabic(convert_arabic_digits(text))
    out=re.sub(r"[^\w\u0600-\u06ff]+","-",out,flags=re.UNICODE)
    return out.strip("-").lower()
def extract_amounts(text):
    """Extract simple money amounts with currency words (heuristic)."""
    t=convert_arabic_digits(text or "")
    return [{"amount":m.group(1).replace(",",""),"currency":m.group(2)} for m in re.finditer(r"([0-9]+(?:[.,][0-9]+)?)\s*(جنيه|ج\.م|ريال|درهم|دولار|EGP|SAR|AED|USD)",t)]

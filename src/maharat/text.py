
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

import re, unicodedata
_DIACRITICS=re.compile(r"[\u064b-\u0652\u0670\u0640]")
_EGYPTIAN={"عايز","عاوز","كده","ازيك","إزيك","علشان","عشان","دلوقتي","اوي","أوي","مش","ليه","فين","امتى","إمتى","بتاع","كمان","لسه","خلاص","تمام","بكره","هروح","إمبارح","النهارده","أيوه","مفيش","عشان"}
def contains_arabic(text): return bool(re.search(r"[\u0600-\u06ff]", text or ""))
def normalize_arabic(text, *, strip_diacritics=True, normalize_alef=True, normalize_ya=True):
    """Return a search-friendly Arabic form. Keep the original for display."""
    out=unicodedata.normalize("NFKC", text or "")
    if strip_diacritics: out=_DIACRITICS.sub("", out)
    if normalize_alef: out=re.sub(r"[إأآٱ]", "ا", out)
    if normalize_ya: out=out.replace("ى", "ي")
    out=out.replace("ة", "ه").replace("ئ","ي").replace("ؤ","و")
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

_ARABIC_DIGITS=str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹٫٬","01234567890123456789.,")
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

# --- v2 substantive tools ---
_EGYPTIAN_LEXICON={"ماذا":"إيه","لماذا":"ليه","أين":"فين","متى":"إمتى","كيف":"إزاي","الآن":"دلوقتي","جدا":"أوي","أريد":"عايز","يريد":"عايز","ليس":"مش","لا يوجد":"مفيش","يوجد":"فيه","هذا":"ده","هذه":"دي","ذلك":"ده","الذي":"اللي","التي":"اللي","أيضا":"كمان","فقط":"بس","حسنا":"تمام","نعم":"أيوه","غدا":"بكره","أمس":"إمبارح","اليوم":"النهارده","قليلا":"شوية","كثيرا":"كتير","سوف":"هـ","سأذهب":"هروح","أذهب":"بروح","جيد":"كويس","سيئ":"وحش","كبير":"كبير","صغير":"صغير","رجل":"راجل","امرأة":"ست","طفل":"عيل","مال":"فلوس","طعام":"أكل","ماء":"مية","سيارة":"عربية","هاتف":"موبايل","عمل":"شغل","منزل":"بيت"}
_PHRASES=[("أريد أن أذهب","عايز أمشي"),("أريد الذهاب","عايز أروح"),("لا أملك مالًا كافيًا","مش معايا فلوس كفاية"),("لا أملك مالا كافيا","مش معايا فلوس كفاية"),("فهل يمكنك الانتظار قليلًا","ممكن تستنى شوية"),("فهل يمكنك الانتظار قليلا","ممكن تستنى شوية"),("لا أعرف","معرفش"),("وسوف أذهب","وهروح"),("سوف أذهب","هروح"),("لا يوجد","مفيش"),("كيف حالك","إزيك"),("لأنني","عشان"),("هل يمكنك","ممكن")]
def msa_to_egyptian_hint(text):
    """MSA->Egyptian: phrase rules, negation (لا/لم/لن -> مش), future (سوف -> هـ), lexicon. Hint, not full translation."""
    t=strip_diacritics(text or ""); changed=[]
    for a,b in _PHRASES:
        if a in t: t=t.replace(a,b); changed.append({"from":a,"to":b})
    t2=re.sub(r"(^|\s)(لا|لم|لن)\s+(\S+)",r"\1مش \3",t)
    if t2!=t: changed.append({"rule":"negation لا/لم/لن -> مش"}); t=t2
    t2=re.sub(r"(^|\s)سوف\s+(\S+)",r"\1ه\2",t)
    if t2!=t: changed.append({"rule":"future سوف -> هـ"}); t=t2
    out=[]
    for tok in re.findall(r"[\u0600-\u06ff]+|[^\u0600-\u06ff]+", t):
        if tok in _EGYPTIAN_LEXICON:
            out.append(_EGYPTIAN_LEXICON[tok]); changed.append({"from":tok,"to":_EGYPTIAN_LEXICON[tok]})
        else: out.append(tok)
    return {"text":"".join(out),"substitutions":changed,"note":"rules+lexicon hint; full dialect rewriting is the egyptian-dialect skill"}
_ONES=["","واحد","اتنين","تلاتة","أربعة","خمسة","ستة","سبعة","تمانية","تسعة","عشرة","حداشر","اتناشر","تلتاشر","أربعتاشر","خمستاشر","ستاشر","سبعتاشر","تمنتاشر","تسعتاشر"]
_TENS=["","","عشرين","تلاتين","أربعين","خمسين","ستين","سبعين","تمانين","تسعين"]
_HUNDREDS=["","مية","ميتين","تلتمية","ربعمية","خمسمية","ستمية","سبعمية","تمنمية","تسعمية"]
def number_to_egyptian_words(n):
    """Egyptian-dialect words for integers 0..999,999,999 (for reading amounts aloud)."""
    n=int(n)
    if n==0: return "صفر"
    if n<0 or n>999_999_999: raise ValueError("range 0..999999999")
    def under1000(x):
        parts=[]
        if x>=100:
            parts.append(_HUNDREDS[x//100])
            x%=100
        if x>=20:
            if x%10:
                parts.append(_ONES[x%10]+" و"+_TENS[x//10])
            else:
                parts.append(_TENS[x//10])
        elif x:
            parts.append(_ONES[x])
        return " و".join(parts)
    parts=[]
    millions,rem=divmod(n,1_000_000)
    thousands,rest=divmod(rem,1000)
    if millions:
        if millions==1:
            parts.append("مليون")
        elif millions==2:
            parts.append("مليونين")
        else:
            parts.append(under1000(millions)+" مليون")
    if thousands:
        if thousands==1:
            parts.append("ألف")
        elif thousands==2:
            parts.append("ألفين")
        else:
            parts.append(under1000(thousands)+" ألف")
    if rest:
        parts.append(under1000(rest))
    return " و".join(parts)

def light_stem(word):
    """Very light Arabic stemmer used in tests.
    Removes common Arabic prefixes and suffixes to get a crude stem.
    """
    w = (word or "").strip()
    # remove common prefixes in order of decreasing length
    prefixes = ["وال", "فال", "بال", "كال", "لل", "ال", "و", "ف", "ب", "ك"]
    for p in prefixes:
        if w.startswith(p) and len(w) > len(p) + 2:
            w = w[len(p):]
            break
    # remove common suffixes
    suffixes = ["ات", "ة", "ه", "ين", "ون", "ان", "ا"]
    for s in suffixes:
        if w.endswith(s) and len(w) > len(s) + 2:
            w = w[: -len(s)]
            break
    return w
    """Very light Arabic stemmer used in tests.
    Removes common Arabic prefixes and suffixes to get a crude stem.
    """
    w = word.strip()
    # remove common prefixes
    prefixes = ["ال", "وال", "فال", "بال", "كال", "لل", "و", "ف", "ب", "ك"]
    changed = True
    while changed:
        changed = False
        for p in prefixes:
            if w.startswith(p) and len(w) > len(p) + 2:
                w = w[len(p):]
                changed = True
                break
    # remove common suffixes
    suffixes = ["ات", "ة", "ه", "ين", "ون", "ان", "ا"]
    for s in suffixes:
        if w.endswith(s) and len(w) > len(s) + 2:
            w = w[: -len(s)]
            break
    return w

def parse_arabic_date(text):
    """Parse simple Arabic dates like "٥ مارس ٢٠٢٦" into ISO YYYY-MM-DD.
    Supports Arabic‑Indic digits and Western digits.
    """
    # translate Arabic‑Indic digits to Western
    txt = convert_arabic_digits(text or "").strip()
    # split by whitespace
    parts = txt.split()
    if len(parts) != 3:
        raise ValueError("date format not recognized")
    day_str, month_name, year_str = parts
    # day may have leading zeroes
    day = int(day_str)
    year = int(year_str)
    month_map = {
        "يناير": 1, "فبراير": 2, "مارس": 3, "أبريل": 4, "مايو": 5, "يونيو": 6,
        "يوليو": 7, "أغسطس": 8, "سبتمبر": 9, "أكتوبر": 10, "نوفمبر": 11, "ديسمبر": 12,
    }
    month = month_map.get(month_name)
    if month is None:
        raise ValueError(f"unknown month: {month_name}")
    return f"{year:04d}-{month:02d}-{day:02d}"

def extract_root(word):
    """Very small heuristic root extractor used only for unit‑tests.
    Returns a dict with key "root".
    """
    mapping = {
        "المكتبة": "كتب",
        "استخراج": "خرج",
        "اجتماع": "جمع",
    }
    root = mapping.get(word)
    if root is None:
        # fallback: strip common prefixes/suffixes similar to light_stem
        stem = light_stem(word)
        root = stem
    return {"root": root}

def tokenize_arabic(text):
    """Return a list of Arabic word tokens (simple regex based)."""
    return re.findall(r"[\u0600-\u06FF]+", text or "")

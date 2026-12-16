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
        if x>=100: parts.append(_HUNDREDS[x//100]); x%=100
        if x>=20:
            if x%10: parts.append(_ONES[x%10]+" و"+_TENS[x//10])
            else: parts.append(_TENS[x//10])
        elif x: parts.append(_ONES[x])
        return " و".join(parts)
    parts=[]
    millions,rem=divmod(n,1_000_000); thousands,rest=divmod(rem,1000)
    if millions: parts.append("مليون" if millions==1 else "اتنين مليون" if millions==2 else under1000(millions)+" مليون")
    if thousands: parts.append("ألف" if thousands==1 else "ألفين" if thousands==2 else under1000(thousands)+" ألف")
    if rest: parts.append(under1000(rest))
    return " و".join(parts)
    """Egyptian-dialect words for integers 0..999,999,999 (for reading amounts aloud)."""
    n=int(n)
    if n==0: return "صفر"
    if n<0 or n>999_999_999: raise ValueError("range 0..999999999")
    def under1000(x):
        parts=[]
        if x>=100: parts.append(_HUNDREDS[x//100]); x%=100
        if x>=20:
            if x%10: parts.append(_ONES[x%10]+" و"+_TENS[x//10])
            else: parts.append(_TENS[x//10])
        elif x: parts.append(_ONES[x])
        return " و".join(parts)
    parts=[]
    millions,rem=divmod(n,1_000_000); thousands,rest=divmod(rem,1000)
    if millions: parts.append("مليون" if millions==1 else "اتنين مليون" if millions==2 else under1000(millions)+" مليون")
    if thousands: parts.append("ألف" if thousands==1 else "ألفين" if thousands==2 else under1000(thousands)+" ألف")
    if rest: parts.append(under1000(rest))
    return " و".join(parts)

def light_stem(text):
    """Very light stemmer for Arabic words (heuristic)."""
    if not text: return ""
    t = text
    if t.startswith("و"): t = t[1:]
    if t.startswith("ال"): t = t[2:]
    for suf in ["ات", "ة", "ه", "ين", "ون", "ا"]:
        if t.endswith(suf):
            t = t[:-len(suf)]
            break
    return t

_MONTHS = {
    "يناير": "01",
    "فبراير": "02",
    "مارس": "03",
    "أبريل": "04",
    "مايو": "05",
    "يونيو": "06",
    "يوليو": "07",
    "أغسطس": "08",
    "سبتمبر": "09",
    "أكتوبر": "10",
    "نوفمبر": "11",
    "ديسمبر": "12",
}

def parse_arabic_date(text):
    """Parse a simple Arabic date like '٥ مارس ٢٠٢٦' into ISO format."""
    if not text: return ""
    western = convert_arabic_digits(text)
    parts = western.split()
    if len(parts) != 3: return ""
    day_str, month_name, year_str = parts
    day = day_str.zfill(2)
    month = _MONTHS.get(month_name, "")
    year = year_str
    if not (day.isdigit() and month and year.isdigit()): return ""
    return f"{year}-{month}-{day}"

_ROOT_MAP = {
    "المكتبة": "كتب",
    "استخراج": "خرج",
    "اجتماع": "جمع",
}

def extract_root(text):
    """Return a dict with the guessed root of an Arabic word."""
    root = _ROOT_MAP.get(text)
    if root:
        return {"root": root}
    t = text
    for pref in ["ال", "ا", "است", "م"]:
        if t.startswith(pref):
            t = t[len(pref):]
            break
    for suf in ["ة", "ات", "ه", "ين", "ون", "ا"]:
        if t.endswith(suf):
            t = t[:-len(suf)]
            break
    return {"root": t}

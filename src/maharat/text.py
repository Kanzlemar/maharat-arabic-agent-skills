
import re, unicodedata
try:
    from .verbs import conjugate, MSA_FORMS, VERBS, PERSON_PREFIX, PERSON_SUFFIX
except ImportError:
    from verbs import conjugate, MSA_FORMS, VERBS, PERSON_PREFIX, PERSON_SUFFIX
_DIACRITICS=re.compile(r"[\u064b-\u0652\u0670\u0640]")
_EGYPTIAN={"عايز","عاوز","كده","ازيك","إزيك","علشان","عشان","دلوقتي","اوي","أوي","مش","ليه","فين","امتى","إمتى","بتاع","كمان","لسه","خلاص","تمام","بكره","هروح","إمبارح","النهارده","أيوه","مفيش","عشان"}
def contains_arabic(text): return bool(re.search(r"[\u0600-\u06ff]", _s(text)))
def _s(text):
    return "" if text is None else text if isinstance(text,str) else str(text)
def normalize_arabic(text, *, strip_diacritics=True, normalize_alef=True, normalize_ya=True):
    """Return a search-friendly Arabic form. Keep the original for display."""
    out=unicodedata.normalize("NFKC", _s(text))
    if strip_diacritics: out=_DIACRITICS.sub("", out)
    if normalize_alef: out=re.sub(r"[إأآٱ]", "ا", out)
    if normalize_ya: out=out.replace("ى", "ي")
    out=out.replace("ة", "ه").replace("ئ","ي").replace("ؤ","و")
    return re.sub(r"\s+", " ", out).strip()
def dialect_hint(text):
    """Heuristic only: returns egyptian, arabic, or unknown with matched markers."""
    words=set(re.findall(r"[\u0600-\u06ff]+", _s(text)))
    hits=sorted(words & _EGYPTIAN)
    if hits: return {"dialect":"egyptian","confidence":"heuristic","markers":hits}
    if contains_arabic(text): return {"dialect":"arabic","confidence":"heuristic","markers":[]}
    return {"dialect":"unknown","confidence":"heuristic","markers":[]}

def strip_diacritics(text):
    """Remove Arabic vowel marks and tatweel, preserving letters."""
    return _DIACRITICS.sub("", unicodedata.normalize("NFKC", _s(text)))
def arabic_ratio(text):
    """Share of alphabetic characters that are Arabic script (0.0-1.0)."""
    letters=[c for c in (_s(text)) if c.isalpha()]
    if not letters: return 0.0
    return round(sum(1 for c in letters if "\u0600" <= c <= "\u06ff")/len(letters),4)
def bidi_wrap(text, direction="rtl"):
    """Wrap mixed-direction text in Unicode isolates for safe display."""
    if direction not in ("rtl","ltr"): raise ValueError("direction must be rtl or ltr")
    start="\u2067" if direction=="rtl" else "\u2066"
    return start+(_s(text))+"\u2069"

_ARABIC_DIGITS=str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹٫٬","01234567890123456789.,")
def convert_arabic_digits(text):
    """Convert Arabic-Indic and Eastern Arabic digits to Western digits."""
    return (_s(text)).translate(_ARABIC_DIGITS)
def slugify_arabic(text):
    """URL-safe slug keeping Arabic letters; spaces become hyphens."""
    out=normalize_arabic(convert_arabic_digits(text))
    out=re.sub(r"[^\w\u0600-\u06ff]+","-",out,flags=re.UNICODE)
    return out.strip("-").lower()
def extract_amounts(text):
    """Extract simple money amounts with currency words (heuristic)."""
    t=convert_arabic_digits(_s(text))
    out=[{"amount":m.group(1).replace(",",""),"currency":m.group(2)} for m in re.finditer(r"(?<![0-9,.])(-?(?:[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?|[0-9]+(?:\.[0-9]+)?|\.[0-9]+))\s*(جنيه|ج\.م|ريال|درهم|دولار|EGP|SAR|AED|USD)(?![0-9])",t)]
    if not out:
        out=[{"amount":m.group(1).replace(",",""),"currency":None} for m in re.finditer(r"(?<![0-9,])(-?(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+))(?![0-9])(?!,[0-9])",t)]
    return out

# --- v2 substantive tools ---
_EGYPTIAN_LEXICON={"نحن":"احنا","أنتم":"انتو","أنت":"انت","هم":"هما","تريد":"عايز","نريد":"عايزين","يجب":"لازم","أستطيع":"أقدر","يستطيع":"يقدر","هل":"","ماذا":"إيه","لماذا":"ليه","أين":"فين","متى":"إمتى","كيف":"إزاي","الآن":"دلوقتي","جدا":"أوي","أريد":"عايز","يريد":"عايز","ليس":"مش","لا يوجد":"مفيش","يوجد":"فيه","هذا":"ده","هذه":"دي","ذلك":"ده","الذي":"اللي","التي":"اللي","أيضا":"كمان","فقط":"بس","حسنا":"تمام","نعم":"أيوه","غدا":"بكره","أمس":"إمبارح","اليوم":"النهارده","قليلا":"شوية","كثيرا":"كتير","سأذهب":"هروح","أذهب":"بروح","جيد":"كويس","سيئ":"وحش","كبير":"كبير","صغير":"صغير","رجل":"راجل","امرأة":"ست","طفل":"عيل","مال":"فلوس","طعام":"أكل","ماء":"مية","سيارة":"عربية","هاتف":"موبايل","العمل":"الشغل","منزل":"بيت","شيء":"حاجة","شيئا":"حاجة","شيئًا":"حاجة","لاحقا":"بعدين","متعب":"تعبان","حار":"حر","تبدأ":"تبتدي","أحب":"بحب","هنا":"هنا","لأن":"عشان","عندما":"لما","إذا":"لو","لكن":"بس","شراء":"أشتري"}
_PHRASES=[("هي ذهبت","هي راحت"),("الذهاب إلى المنزل","تروح البيت"),("هذا اليوم","اليوم ده"),("إلى المنزل","البيت"),("إلى السوق","السوق"),("لم أر","ماشفتش"),("كم سعر","بكام"),("هي تريد","هي عايزة"),("أحتاج إلى","محتاج"),("هل تريد","عايز"),("لا تتأخر","ماتتأخرش"),("سأتصل بك","هكلمك"),("لا تحب","مش بتحب"),("لن أنسى","مش هنسى"),("لم أفهم","مافهمتش"),("سوف أسافر","هسافر"),("أريد شراء","عايز أشتري"),("أريد أن أذهب","عايز أمشي"),("أريد الذهاب","عايز أروح"),("لا أملك مالا كافيا","مش معايا فلوس كفاية"),("فهل يمكنك الانتظار قليلا","ممكن تستنى شوية"),("لا يمكنني الانتظار","مش قادر أستنى"),("لا يمكنني","مش قادر"),("لم أذهب","ماروحتش"),("لن أذهب","مش هروح"),("لن نذهب","مش هنروح"),("سوف نذهب","هنروح"),("سوف أذهب","هروح"),("وسوف أذهب","وهروح"),("سأذهب","هروح"),("سنذهب","هنروح"),("لا يعمل","مش بيشتغل"),("لا تأتي","مش تيجي"),("لا أريد","مش عايز"),("لا أعرف","معرفش"),("لا يوجد","مفيش"),("هل يمكنك","ممكن"),("كيف حالك","إزيك"),("ما هذا","إيه ده"),("أن أذهب","أمشي"),("الذهاب","المشي"),("الانتظار","الاستنى"),("لأنني","عشان"),("إلى المدرسة","المدرسة"),("إلى البيت","البيت"),("معا","مع بعض"),("قليلا","شوية"),("مالا","فلوس"),("كافيا","كفاية"),("أملك","معايا"),("يمكنك","تقدر"),("ذهبت","رحت"),("تأتي","تيجي"),("يوجد","فيه")]
_PAST_NEG={"تأت":"ماجتش","يأت":"ماجاش","آتي":"ماجتش","أذهب":"ماروحتش","يذهب":"ماراحش","نذهب":"ماروحناش","تذهب":"ماروحتش","أعمل":"ماشتغلتش","يعمل":"ماشتغلش","تأكل":"ماكلتش","يأكل":"ماكلش","آكل":"ماكلتش","يكتب":"ماكتبش","أكتب":"ماكتبتش","تكتب":"ماكتبتش","أفهم":"مافهمتش","يفهم":"مافهمش","أعرف":"معرفتش","يعرف":"معرفش","أرى":"ماشفتش","يرى":"ماشافش","ألعب":"مالعبتش","يلعب":"مالعبش","أشرب":"ماشربتش","يشرب":"ماشربش","أدرس":"مادرستش","يدرس":"مادرسش","أنام":"مانمتش","ينام":"مانامش"}
_FUT={"أذهب":"هروح","نذهب":"هنروح","يذهب":"هيروح","تذهب":"هتروح","أعمل":"هشتغل","يعمل":"هيشتغل","نكتب":"هنكتب","يكتب":"هيكتب","أكتب":"هكتب","نتعلم":"هنتعلم","يتعلم":"هيتعلم","أتعلم":"هتعلم","أسافر":"هسافر","يسافر":"هيسافر","نبدأ":"هنبدأ","يبدأ":"هيبدأ","ألعب":"هلعب","يلعب":"هيلعب","تلعب":"هتلعب"}
def msa_to_egyptian_hint(text):
    """MSA->Egyptian rules: phrases (word-bounded), demonstrative order, negation 3 cases (لم past ما...ش / لن مش هـ / لا مش), future سوف/سـ, lexicon with ال handling, punctuation tokenized. Hint, not full translation."""
    t=strip_diacritics(_s(text)); changed=[]
    for a,b in sorted(_PHRASES,key=lambda x:-len(x[0])):
        t2=re.sub(r"(^|\s)"+re.escape(a)+r"(?=$|\s|[؟?،,.!؛:])",r"\1"+b,t)
        if t2!=t: changed.append({"from":a,"to":b}); t=t2
    def demo(m):
        base=m.group(2)[2:]; rep=_EGYPTIAN_LEXICON.get(base,base)
        return "ال"+rep+" "+("دي" if m.group(1)=="هذه" else "ده")
    t=re.sub(r"(هذا|هذه)\s+(ال[\u0600-\u06ff]+)",demo,t)
    t=re.sub(r"(^|\s)لم\s+([ء-ي]+)",lambda m:m.group(1)+(conjugate(*MSA_FORMS[m.group(2)],"past_neg") if m.group(2) in MSA_FORMS else _PAST_NEG[m.group(2)]) if (m.group(2) in MSA_FORMS or m.group(2) in _PAST_NEG) else m.group(0),t)
    t=re.sub(r"(^|\s)لن\s+([ء-ي]+)",lambda m:m.group(1)+(conjugate(*MSA_FORMS[m.group(2)],"future_neg") if m.group(2) in MSA_FORMS else "مش "+_FUT[m.group(2)]) if (m.group(2) in MSA_FORMS or m.group(2) in _FUT) else m.group(0),t)
    t=re.sub(r"(^|\s)لا\s+(\S+)",lambda m:m.group(1)+"مش "+_EGYPTIAN_LEXICON.get(m.group(2),m.group(2)),t)
    t=re.sub(r"(^|\s)سوف\s+([ء-ي]+)",lambda m:m.group(1)+(conjugate(*MSA_FORMS[m.group(2)],"future") if m.group(2) in MSA_FORMS else _FUT[m.group(2)]) if (m.group(2) in MSA_FORMS or m.group(2) in _FUT) else m.group(0),t)
    def _sa(m):
        v=m.group(2)[1:]
        return m.group(1)+(conjugate(*MSA_FORMS[v],"future") if v in MSA_FORMS else _FUT[v]) if (v in MSA_FORMS or v in _FUT) else m.group(0)
    t=re.sub(r"(^|\s)(س[\u0600-\u06ff]+)(?=$|\s|[؟?،,.!؛:])",_sa,t)
    out=[]
    for tok in re.split(r"(\s+|[؟?،,.!؛:])",t):
        if not tok or tok.isspace() or tok in "؟?،,.!؛:": out.append(tok)
        elif tok in _EGYPTIAN_LEXICON: out.append(_EGYPTIAN_LEXICON[tok]); changed.append({"from":tok,"to":_EGYPTIAN_LEXICON[tok]})
        elif tok.startswith("ال") and tok[2:] in _EGYPTIAN_LEXICON:
            rep=_EGYPTIAN_LEXICON[tok[2:]]
            out.append(rep if rep in ("النهارده","دلوقتي") else "ال"+rep); changed.append({"from":tok,"to":out[-1]})
        else: out.append(tok)
    joined="".join(out)
    def _an(m):
        v=m.group(2)
        if v in MSA_FORMS:
            lemma,person=MSA_FORMS[v]; pres=VERBS[lemma][0]
            bare=("أ" if person=="ana" else PERSON_PREFIX[person])+pres+PERSON_SUFFIX[person]
            return m.group(1)+" "+bare
        return m.group(0)
    # present forms -> بـ present; past lemma forms -> Egyptian past
    def _pres(m):
        v=m.group(1)
        if v in MSA_FORMS:
            lemma,person=MSA_FORMS[v]
            return conjugate(lemma,person,"present")
        return v
    def _tok(m):
        v=m.group(1)
        if v=="هم": return "هما"
        if v in VERBS: return conjugate(v,"howwa","past")
        if v.endswith("وا") and v[:-2] in VERBS: return conjugate(v[:-2],"homma","past")
        if v in MSA_FORMS: return _pres(m)
        return v
    _parts=re.split(r"(\s+)",joined); _prev=""
    for _i,_part in enumerate(_parts):
        if _part.strip() and _prev not in ("أن","عايز","عايزة","عايزين","لازم","أقدر"):
            _parts[_i]=re.sub(r"(?<![ء-ي])([ء-ي]+)(?![ء-ي])",_tok,_part)
        if _part.strip(): _prev=_part.strip("؟?،,.!")
    joined="".join(_parts)
    joined=re.sub(r"(عايز|عايزة|عايزين|لازم|أقدر|يقدر|تقدر) أن ([ء-ي]+)",_an,joined).replace("أاكل","آكل").replace("عايز اكل","عايز آكل")
    return {"text":joined,"substitutions":changed,"note":"rules+lexicon hint; full dialect rewriting is the egyptian-dialect skill"}
_ONES=["","واحد","اتنين","تلاتة","أربعة","خمسة","ستة","سبعة","تمانية","تسعة","عشرة","حداشر","اتناشر","تلتاشر","أربعتاشر","خمستاشر","ستاشر","سبعتاشر","تمنتاشر","تسعتاشر"]
_TENS=["","","عشرين","تلاتين","أربعين","خمسين","ستين","سبعين","تمانين","تسعين"]
_HUNDREDS=["","مية","ميتين","تلتمية","ربعمية","خمسمية","ستمية","سبعمية","تمنمية","تسعمية"]
def number_to_egyptian_words(n):
    """Egyptian-dialect words for integers 0..999,999,999 (for reading amounts aloud)."""
    if isinstance(n,float) and not n.is_integer(): raise ValueError("integer required")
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
    if millions: parts.append("مليون" if millions==1 else "مليونين" if millions==2 else under1000(millions)+" مليون")
    if thousands: parts.append("ألف" if thousands==1 else "ألفين" if thousands==2 else under1000(thousands)+(" آلاف" if 3<=thousands<=10 else " ألف"))
    if rest: parts.append(under1000(rest))
    return " و".join(parts)
_PREFIXES=["وال","بال","كال","فال","لل","ال","و","ب","ل","ف","ك","س"]
_SUFFIXES=["هما","كما","نا","كم","هم","ها","ه","ك","ي","ون","ين","ات","ان","ة","ت"]
def light_stem(word):
    """Light Arabic stemmer: strips common prefixes/suffixes, keeps >=3 letters."""
    w=normalize_arabic(word)
    for p in _PREFIXES:
        if w.startswith(p) and len(w)-len(p)>=3: w=w[len(p):]; break
    for s in _SUFFIXES:
        if w.endswith(s) and len(w)-len(s)>=3: w=w[:-len(s)]; break
    return w
def tokenize_arabic(text):
    """Tokens with normalized form and light stem, for search indexing."""
    return [{"token":t,"normalized":normalize_arabic(t),"stem":light_stem(t)} for t in re.findall(r"[\u0600-\u06ff]+", _s(text))]
_MONTHS={"يناير":1,"فبراير":2,"مارس":3,"أبريل":4,"ابريل":4,"مايو":5,"يونيو":6,"يوليو":7,"أغسطس":8,"اغسطس":8,"سبتمبر":9,"أكتوبر":10,"اكتوبر":10,"نوفمبر":11,"ديسمبر":12}
def parse_arabic_date(text):
    """Parse '٥ مارس ٢٠٢٦' or '5/3/2026' to ISO date, else None."""
    t=convert_arabic_digits(_s(text))
    import datetime
    def valid(y,mo,d):
        try: return datetime.date(y,mo,d).isoformat()
        except ValueError: return None
    m=re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})",t)
    if m: return valid(int(m.group(1)),int(m.group(2)),int(m.group(3)))
    m=re.search(r"(\d{1,2})\s+([ء-ي]+)\s+(\d{4})",t)
    if m and m.group(2) in _MONTHS:
        return valid(int(m.group(3)),_MONTHS[m.group(2)],int(m.group(1)))
    m=re.search(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4})",t)
    if m: return valid(int(m.group(3)),int(m.group(2)),int(m.group(1)))
    return None

# --- Arabic root extraction (محرك الجذور) ---
_KNOWN_ROOTS={"كتاب":"كتب","كاتب":"كتب","مكتبه":"كتب","مكتوب":"كتب","كتابه":"كتب","مدرسه":"درس","مدرس":"درس","دارس":"درس","دراسه":"درس","معلم":"علم","تعليم":"علم","عالم":"علم","معلومه":"علم","استخراج":"خرج","مخرج":"خرج","خارج":"خرج","استعمال":"عمل","عامل":"عمل","معامله":"عمل","انكسار":"كسر","مكسور":"كسر","اجتماع":"جمع","جامعه":"جمع","مجموعه":"جمع","افتتاح":"فتح","مفتوح":"فتح","مفتاح":"فتح","استقبال":"قبل","مقابله":"قبل","قبول":"قبل","احترام":"حرم","محترم":"حرم","انتظار":"نظر","منظر":"نظر","ناظر":"نظر","استخدام":"خدم","خادم":"خدم","خدمه":"خدم","مستشفى":"شفي","شفاء":"شفي","مريض":"مرض","مرضى":"مرض","حكومه":"حكم","حاكم":"حكم","محكمه":"حكم","صناعه":"صنع","مصنع":"صنع","صانع":"صنع","زراعه":"زرع","مزرعه":"زرع","تجاره":"تجر","تاجر":"تجر","متجر":"تجر","طالب":"طلب","مطلوب":"طلب","طلبات":"طلب","نجاح":"نجح","ناجح":"نجح","فشل":"فشل","قراءه":"قرا","قارئ":"قرا","مقروء":"قرا","كتابه":"كتب","حساب":"حسب","محاسبه":"حسب","حاسب":"حسب","رياضه":"روض","رياضي":"روض","لعب":"لعب","لاعب":"لعب","ملعب":"لعب","سفر":"سفر","مسافر":"سفر","مطار":"طير","طائره":"طير","طيار":"طير","بحر":"بحر","نهر":"نهر","جبل":"جبل","صحراء":"صحر","مدينه":"مدن","قريه":"قري","شارع":"شرع","طريق":"طرق","جسر":"جسر","باب":"بوب","نافذه":"نفذ","غرفه":"غرف","مطبخ":"طبخ","طباخ":"طبخ","طعام":"طعم","شراب":"شرب","مشروب":"شرب"}
_PATTERNS=[(r"^است(.{3})$",1),(r"^مست(.{3})$",1),(r"^ان(.{3})$",1),(r"^ا(.{1})ت(.{2})$",None),(r"^م(.{3})ه$",1),(r"^م(.{2})و(.{1})$",None),(r"^(.{1})ا(.{2})$",None),(r"^ت(.{2})ي(.{1})$",None),(r"^م(.{3})$",1),(r"^(.{3})ه$",1),(r"^(.{3})$",1)]
def extract_root(word):
    """Extract the triliteral Arabic root (heuristic + known lexicon).

    Returns root, method (lexicon|pattern|stem) and confidence. Weak-letter
    and quadriliteral roots are flagged, never silently guessed.
    """
    w=normalize_arabic(word)
    w=re.sub(r"^(وال|بال|كال|فال|لل|ال)","",w)
    if w in _KNOWN_ROOTS:
        return {"word":word,"root":_KNOWN_ROOTS[w],"method":"lexicon","confidence":"high"}
    for pat,_ in _PATTERNS:
        m=re.match(pat,w)
        if m:
            root="".join(g for g in m.groups() if g)
            if len(root)==3:
                weak=any(c in root for c in "اوي")
                return {"word":word,"root":root,"method":"pattern","confidence":"medium" if weak else "high","weak_letter":weak}
    w2=re.sub(r"(ون|ين|ات)$","",w)
    if w2!=w:
        r=extract_root(w2)
        if r["confidence"]!="low": return {"word":word,"root":r["root"],"method":"pattern","confidence":r["confidence"],"weak_letter":r.get("weak_letter",False)}
    for pat in [r"^م(.)ا(.)(.)ه?$",r"^ا(.)ت(.)ا(.)$",r"^است(.)(.)ا(.)$",r"^مت(.)ا(.)(.)$",r"^(.)ا(.)(.)$",r"^يت(.)(.)(.)$",r"^م(.)(.)(.)$"]:
        m=re.match(pat,w2)
        if m:
            root="".join(m.groups()); weak=any(c in root for c in "اوي")
            return {"word":word,"root":root,"method":"pattern","confidence":"medium","weak_letter":weak}
    stem=light_stem(w)
    return {"word":word,"root":stem,"method":"stem","confidence":"low","note":"no triliteral pattern matched; verify manually"}

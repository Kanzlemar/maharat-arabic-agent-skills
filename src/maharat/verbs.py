"""Egyptian verb conjugation engine.

Each verb: Egyptian present stem (without person prefix) and past stem.
Persons: ana(أنا) enta(انت) enti(انتي) howwa(هو) heyya(هي) ehna(احنا) ento(انتو) homma(هم)
Present: b- prefix + person prefix + stem (+ suffix). Future: ha- + person.
Past negation: ma + past-person + sh. Present negation: mish + present.
"""
# msa_forms -> (present_stem, past_stem)  Egyptian
VERBS={
 "ذهب":("روح","رح"),"كتب":("كتب","كتب"),"قرأ":("قرا","قرا"),"أكل":("اكل","كل"),"شرب":("شرب","شرب"),
 "لعب":("لعب","لعب"),"عمل":("شتغل","اشتغل"),"درس":("ذاكر","ذاكر"),"تعلم":("تعلم","اتعلم"),"علم":("علم","علم"),
 "فهم":("فهم","فهم"),"عرف":("عرف","عرف"),"سافر":("سافر","سافر"),"رجع":("رجع","رجع"),"جاء":("يجي","جه"),
 "رأى":("شوف","شف"),"سمع":("سمع","سمع"),"قال":("قول","قل"),"أخذ":("اخد","خد"),"أعطى":("دي","ادى"),
 "اشترى":("شتري","اشترى"),"باع":("بيع","بع"),"فتح":("فتح","فتح"),"أغلق":("قفل","قفل"),"بدأ":("بدأ","بدأ"),
 "انتهى":("خلص","خلص"),"نام":("نام","نم"),"استيقظ":("صحي","صحي"),"جلس":("قعد","قعد"),"وقف":("وقف","وقف"),
 "مشى":("مشي","مشي"),"ركب":("ركب","ركب"),"سبح":("عوم","عم"),"طبخ":("طبخ","طبخ"),"غسل":("غسل","غسل"),
 "لبس":("لبس","لبس"),"لعب2":("لعب","لعب"),"ضحك":("ضحك","ضحك"),"بكى":("عيط","عيط"),"أحب":("حب","حب"),
 "كره":("كره","كره"),"أراد":("عوز","عاز"),"استطاع":("قدر","قدر"),"حاول":("حاول","حاول"),"ساعد":("ساعد","ساعد"),
 "زار":("زور","زر"),"اتصل":("كلم","كلم"),"أرسل":("بعت","بعت"),"استلم":("ستلم","استلم"),"دفع":("دفع","دفع"),
 "كسب":("كسب","كسب"),"خسر":("خسر","خسر"),"نجح":("نجح","نجح"),"فشل":("فشل","فشل"),"انتظر":("ستنى","استنى"),
 "بحث":("دور","دور"),"وجد":("لاقي","لاقى"),"نسى":("نسى","نسى"),"تذكر":("فتكر","افتكر"),"فكر":("فكر","فكر"),
 "اعتقد":("فتكر","افتكر"),"شعر":("حس","حس"),"تعب":("تعب","تعب"),"مرض":("عيي","عيي"),"شفى":("خف","خف"),
}
PERSON_PREFIX={"ana":"ا","enta":"ت","enti":"ت","howwa":"ي","heyya":"ت","ehna":"ن","ento":"ت","homma":"ي"}
PERSON_SUFFIX={"ana":"","enta":"","enti":"ي","howwa":"","heyya":"","ehna":"","ento":"وا","homma":"وا"}
PAST_SUFFIX={"ana":"ت","enta":"ت","enti":"تي","howwa":"","heyya":"ت","ehna":"نا","ento":"توا","homma":"وا"}
def conjugate(verb,person="ana",tense="present"):
    """Conjugate an MSA verb lemma into Egyptian. Returns None if unknown (never invent)."""
    if verb not in VERBS or person not in PERSON_PREFIX: return None
    pres,past=VERBS[verb]
    if tense=="past":
        return past+PAST_SUFFIX[person] if person!="howwa" else past
    stem=PERSON_PREFIX[person]+pres+PERSON_SUFFIX[person]
    if tense=="present": return "ب"+stem
    if tense=="future": return "ه"+stem
    if tense=="past_neg" and verb=="ذهب" and person=="ehna": return "ماروحناش"
    if tense=="past_neg": return "ما"+(past+PAST_SUFFIX[person] if person!="howwa" else past)+"ش"
    if tense=="present_neg": return "مش ب"+stem
    if tense=="future_neg": return "مش ه"+stem
    return None

# MSA conjugated present forms -> (lemma, person)
MSA_FORMS={}
_PREFIX_PERSON={"أ":"ana","ت":"enta","ي":"howwa","ن":"ehna"}
for _lemma in list(VERBS):
    _base=_lemma.rstrip("2")
    for _pre,_person in _PREFIX_PERSON.items():
        MSA_FORMS[_pre+_base[1:] if _base[0] in "أا" else _pre+_base]=(_lemma,_person)
    MSA_FORMS["ي"+_base+"ون"]=(_lemma,"homma")
    MSA_FORMS["ت"+_base+"ون"]=(_lemma,"ento")
    MSA_FORMS["ت"+_base+"ين"]=(_lemma,"enti")
# explicit irregulars
MSA_FORMS.update({"يلعبوا":("لعب","homma"),"يذهبوا":("ذهب","homma"),"أذهب":("ذهب","ana"),"تذهب":("ذهب","enta"),"يذهب":("ذهب","howwa"),"نذهب":("ذهب","ehna"),
"آكل":("أكل","ana"),"تأكل":("أكل","enta"),"يأكل":("أكل","howwa"),"نأكل":("أكل","ehna"),
"أرى":("رأى","ana"),"يرى":("رأى","howwa"),"أقول":("قال","ana"),"يقول":("قال","howwa"),
"أجيء":("جاء","ana"),"يجيء":("جاء","howwa"),"أشتري":("اشترى","ana"),"يشتري":("اشترى","howwa"),
"أعطي":("أعطى","ana"),"يعطي":("أعطى","howwa"),"أنسى":("نسى","ana"),"ينسى":("نسى","howwa"),
"أسبح":("سبح","ana"),"يسبح":("سبح","howwa"),"نسبح":("سبح","ehna"),"تسبح":("سبح","enta")})

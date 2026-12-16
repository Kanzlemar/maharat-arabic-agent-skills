---
name: arabic-normalization
description: Normalize Arabic text safely for search, RAG, matching, and deduplication while preserving the original for display. Use when Arabic text must be cleaned, compared, indexed, deduplicated, or matched across spelling variants.
---

# Arabic Normalization — تطبيع النص العربي

Arabic breaks naive search in predictable ways: the same word arrives as
الإجابة, الاجابه, الإجابةُ, or الإجـــابة, and exact-match indexing
treats them as four different words. Normalization maps variants to one
canonical form **for matching only**. The original text is always kept
for display, citation, and grading.

## The golden rule: two fields, never one

Every document and query carries both forms:

```json
{"text_original": "الإجابةُ الصحيحة", "text_normalized": "الاجابه الصحيحه"}
```

- Index, deduplicate, and match on `text_normalized`.
- Display, cite, grade, and quote from `text_original`.
- Never overwrite the original. A normalized ة→ه or ى→ي shown to a
  student teaches wrong spelling.

## Character rules

### Alef variants → ا
إ أ آ ٱ all fold to bare ا for search:
الإسلام → الاسلام, أحمد → احمد, آية → ايه, ٱقْرَأْ → اقرا.
Trade-off: folding loses the hamza distinction (سأل vs سال are different
words). Acceptable for recall-oriented search; not acceptable for
dictionary headwords or Qur'an text, which must never be normalized.

### Ya and alef maqsura → ي
ى folds to ي: على → علي, مستشفى → مستشفي, فتى → فتي.
This collides على (on) with علي (the name Ali). For person-name
matching, keep a separate name field with ى preserved.

### Ta marbuta → ه
ة folds to ه: مدرسة → مدرسه, إجابة → اجابه, جامعة → جامعه.
Egyptian writers already type ه for ة constantly (مدرسه), so this fold
is the single highest-value rule for Egyptian corpora. Never apply it
to displayed text: ة is correct spelling, ه is a search key.

### Hamza carriers
ؤ → و, ئ → ي for loose matching: سؤال → سوال, رئيس → رييس.
Use only in the loosest tier (see tiers below); hamza carries meaning
in formal text and folding it merges distinct roots.

### Diacritics (تشكيل) — strip for search
Remove U+064B–U+0652 (tanwin, harakat, shadda, sukun) and U+0670
(superscript alef): السَّلَامُ → السلام, كِتَابٌ → كتاب.
Exception: keep diacritics in a display field for children's reading
material, poetry, and religious text, where they are the content.

### Tatweel (ـ) — always strip
U+0640 is decoration: الإجـــابة → الإجابة, مــرحــبــا → مرحبا.
Teacher PDFs use tatweel for justification; it must never reach an
index or a chunk.

### Digits — fold to Western for matching
Arabic-Indic ٠١٢٣٤٥٦٧٨٩ and Eastern ۰۱۲۳۴۵۶۷۸۹ fold to 0123456789:
الصف ٣ → الصف 3, سنة ٢٠٢٦ → سنة 2026. Keep original digits for
display; Egyptian school material mixes both systems on one page.
Also normalize the Arabic decimal separator ٫ and thousands ٬:
١٬٢٥٠٫٥ → 1250.5 before numeric parsing.

### Punctuation and whitespace
- Arabic comma ، and semicolon ؛ stay in display; strip or space them
  in the search form.
- Collapse all whitespace runs (including NBSP U+00A0 and narrow NBSP)
  to one space; trim ends.
- Remove zero-width characters U+200B–U+200F and BOM U+FEFF, which PDF
  extraction injects invisibly and which silently break matching.
- Normalize presentation forms (ﷲ, ﷺ, ﴾) via Unicode NFKC before any
  other rule, or they will never match their spelled-out forms.

## Normalization tiers — pick per use case

| Tier | Rules | Use for |
|---|---|---|
| 0 | none | display, citation, grading, Qur'an |
| 1 | NFKC, tatweel, zero-width, whitespace | exact dedupe, hashing |
| 2 | tier 1 + diacritics, alef, ya, ta marbuta, digits | search index, RAG, matching |
| 3 | tier 2 + hamza carriers, ة/ه and ى/ي already folded, punctuation stripped | fuzzy recall, typo-tolerant lookup |

Queries must be normalized with the **same tier** as the index, or
recall silently collapses. Version the tier in the index name
(`docs_norm_v2`) so a rule change forces a rebuild instead of mixing
forms.

## Reference implementation

```python
import re, unicodedata

DIACRITICS = re.compile(r"[\u064b-\u0652\u0670\u0640]")
ZERO_WIDTH = re.compile(r"[\u200b-\u200f\ufeff]")
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

def normalize_arabic(text: str) -> str:
    """Tier-2 search form. Keep the original for display."""
    out = unicodedata.normalize("NFKC", text or "")
    out = ZERO_WIDTH.sub("", out)
    out = DIACRITICS.sub("", out)          # diacritics + tatweel
    out = re.sub(r"[إأآٱ]", "ا", out)     # alef variants
    out = out.replace("ى", "ي")            # alef maqsura
    out = out.replace("ة", "ه")            # ta marbuta
    out = out.translate(DIGITS)            # Arabic-Indic digits
    return re.sub(r"\s+", " ", out).strip()
```

Test vectors every implementation must pass:

```python
assert normalize_arabic("الإجابةُ الصحيحة") == "الاجابه الصحيحه"
assert normalize_arabic("الإجـــابة") == "الاجابه"
assert normalize_arabic("الصف ٣ الابتدائي") == "الصف 3 الابتدايي"
assert normalize_arabic("على المستشفى") == "علي المستشفي"
```

## Stemming and lemmatization cautions

- Light stemming (stripping ال, و, ب, ل, ك prefixes and ها, هم, ي
  suffixes) helps recall but merges unrelated words: كتاب/كاتب/مكتبة
  share a root, not a meaning. Never stem the display form.
- Root extraction is lossy and error-prone on dialect: عايز، كده،
  علشان have no MSA root. Stemmers trained on MSA mangle Egyptian text.
- Prefer character n-gram or embedding retrieval over aggressive
  stemming for dialect corpora; measure recall before and after.
- Stopword lists must include dialect stopwords (مش، علشان، كده،
  لسه، أوي) or they pollute term statistics.

## Deduplication

- Exact duplicates: hash the tier-1 form; identical hash = same file,
  keep one canonical copy.
- Near duplicates (same lesson, different teacher) are **not**
  duplicates. Different explanations stay. Only byte/content-identical
  copies are removed.
- Normalize before hashing or tatweel/diacritic variants of one file
  survive as false uniques.

## Pitfalls

1. Normalizing the only copy of the text — irreversible spelling loss.
2. Applying tier 3 to names: علي/على, حسن/حسان collisions.
3. Forgetting NFKC: ﷺ never matches صلى الله عليه وسلم.
4. Mixing tiers between index and query.
5. Stripping diacritics from children's or religious material.
6. Treating ة→ه output as correct Arabic in generated answers.
7. Leaving tatweel in chunks: embeddings waste capacity on decoration.

## Workflow

1. Store original + normalized (tier 2) + tier version on every record.
2. Normalize queries identically at search time.
3. Dedupe on tier-1 hash before chunking or embedding.
4. Display and cite originals only; show normalized forms only in
   debug/admin views, labelled as search keys.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

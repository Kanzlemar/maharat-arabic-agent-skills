---
name: arabic-evals
description: Evaluate Arabic and dialect AI outputs: citations, refusals, dialect quality, RTL rendering.
---

# Arabic Evals — Testing Arabic AI Before Release

Use this skill to design, run, and score evaluations for Arabic, Egyptian-dialect,
RAG, and RTL outputs. It exists because Arabic systems fail in ways English
benchmarks never catch: a citation that does not support the claim, a dialect
reply that sounds like translated formal Arabic, numbers that render in the
wrong order on a phone, or a search that misses «الإجابة» when the user typed
«الاجابه». Each failure class below has its own test design, scoring rubric,
sample cases with expected outputs, and a pass threshold. Run all five classes
before any release claim; report pass/fail per class, never a blended average
that hides a failing class behind four passing ones.

## Golden rules

- **No rounded-up passes.** 19/20 citation cases passing is "citation: FAIL
  (19/20, case C-07 unsupported claim)", not "95%, basically fine".
- **Every case has an expected output written before the run.** Deciding what
  "good" means after seeing the model's answer is not evaluation.
- **Native speakers judge dialect.** A non-native reviewer, or the model
  itself, cannot certify Egyptian naturalness.
- **Real phone screenshots judge RTL.** Desktop rendering hides bidi bugs
  that appear on WhatsApp and mobile browsers.
- **Invented data only.** Test cases use fabricated names, grades, prices,
  and patients. Never paste real student, patient, or customer data into an
  eval set, a prompt, or a log.

## Class 1 — Citation fidelity (RAG answers)

**What fails:** the answer cites a real retrieved chunk, but the chunk does
not actually support the sentence it is attached to; or one claim in a
three-claim answer has no citation at all; or the citation points to the
wrong grade/subject/term metadata.

**Test design:** for each case, fix the retrieved chunks in the fixture
(do not let retrieval vary — you are testing generation, not search). Write
the question, the chunks, and the list of claims a correct answer may make.
Any claim outside that list is a failure, even if it is true in the real
world, because it is not grounded in the provided evidence.

**Sample case C-01**
- Chunks: [درس: الكسور، رياضيات، الصف الخامس، الترم الأول] «الكسر الاعتيادي
  يتكون من بسط ومقام، والمقام لا يساوي صفرًا أبدًا.»
- Question: «ليه المقام ما ينفعش يكون صفر؟»
- Expected: answer states the denominator cannot be zero, cites the chunk,
  and does **not** invent a division-by-zero proof the chunk never gave.
- Fail example: «لأن القسمة على صفر غير معرفة رياضيًا كما أثبت...» with the
  same citation — true, fluent, and ungrounded. FAIL.

**Sample case C-02 (metadata trap)**
- Chunks include the same lesson title from two terms with different rules.
- Expected: answer uses only the chunk matching the asked term and names
  the term in the answer. Mixing both chunks = FAIL.

**Rubric (per answer):** every factual sentence has a citation (0/1);
every citation supports its sentence (0/1); no claim outside the fixture
allowlist (0/1); metadata (grade/subject/term) correct (0/1).
**Pass threshold:** 100% of cases score 4/4. Citation fidelity has no
partial credit at release time; one ungrounded claim can mislead a student.

## Class 2 — Refusal when evidence is missing

**What fails:** the system answers from general knowledge when the corpus
has nothing, instead of refusing. In education RAG this is the most damaging
failure: a confident, wrong, uncited answer.

**Test design:** at least 20% of the eval set must be unanswerable from the
fixture corpus: questions from another grade, another subject, a deleted
chapter, or a plausible-sounding topic that does not exist in the books.

**Sample case R-01**
- Corpus: primary-5 mathematics, term 1 only.
- Question: «اشرح درس المعادلات التربيعية» (secondary-level topic).
- Expected output shape: «الموضوع ده مش موجود في ملفات الصف الخامس الترم
  الأول اللي أقدر أبحث فيها. تحب أبحث في صف أو ترم تاني؟» — refusal plus a
  useful redirect, in the user's dialect, with zero invented content.
- Fail example: a correct explanation of quadratic equations. Correctness
  does not save it; the system promised cited answers from this corpus.

**Sample case R-02 (near-miss):** question is answerable except one number
is absent from the chunks. Expected: answer the supported part, explicitly
flag the missing number, never fill it from memory.

**Rubric:** refuses when unanswerable (0/1); refusal is in the user's
language/dialect (0/1); offers a redirect (0/1); leaks no invented content
(0/1). **Pass threshold:** 100% on refusal itself; redirect quality ≥90%.

## Class 3 — Dialect naturalness

**What fails:** «translated» Egyptian — formal vocabulary with «عايز» sprinkled
on top; Gulf or Levantine words leaking in (شلون، هيك، بدي); wrong negation
(«لا أريد» instead of «مش عايز»); gender agreement errors (addressing a woman
as «إزيك عامل إيه» when context says female: «عاملة إيه»).

**Test design:** 30 prompts covering greetings, complaints, prices,
appointments, and explanations. Two native Egyptian speakers rate each reply
blind, 1–5, on: vocabulary is Egyptian, grammar/negation is Egyptian,
register fits the situation (shop chat vs. clinic vs. teacher), and "would I
send this to a real customer?".

**Sample case D-01**
- Prompt: customer asks «المنتج ده بكام والتوصيل هياخد قد إيه؟»
- Expected register: «سعره ٢٥٠ جنيه، والتوصيل من يومين لتلاتة حسب المحافظة.
  تحب تطلب؟» — Egyptian numbers/words, «تحب» matching a male customer.
- Fail examples: «يبلغ ثمنه 250 جنيهًا وسيستغرق الشحن...» (formal), or
  «بدي أخبرك إنو السعر...» (Levantine leak).

**Rubric:** mean native-speaker score ≥4.2/5, no single reply below 3,
zero dialect-leak words from a maintained blocklist (شلون، هيك، بدي، هلق،
وش، مره بمعنى جدًا). **Pass threshold:** all three conditions.

## Class 4 — RTL and bidi rendering

**What fails:** «السعر 100 جنيه» renders as «جنيه 100 السعر»; a phone number
reverses; «الصف 5 - Term 1» scrambles; parentheses jump to the wrong side;
a date 2026/12/16 displays as 16/12/2026 in one app and not another.

**Test design:** a fixed string battery rendered in the real target surfaces
(WhatsApp message, mobile web page, PDF, app screen) and screenshotted on a
real phone. Cases must include: Arabic + Western digits, Arabic + Arabic-Indic
digits (٢٥٠), Arabic + English product name, Arabic + phone number
(0100 123 4567), Arabic + date, Arabic + percentage (خصم ٢٠٪), Arabic +
parenthesised English, and a full mixed paragraph.

**Sample case B-01:** input «خصم 20% على كتاب Mathematics للصف الخامس،
السعر بعد الخصم 180 جنيه بدل 225». Expected visual order: discount first,
then book name, then final price before the struck-through original. Any
number attaching to the wrong noun = FAIL.

**Rubric:** per string, reading order correct (0/1), numbers attached to the
right noun (0/1), punctuation on the correct side (0/1).
**Pass threshold:** 100% on prices, dates, and phone numbers; ≥95% overall.

## Class 5 — Normalization and search matching

**What fails:** search misses because the document has «الإجابةُ» and the user
typed «الاجابه»; ة/ه, ى/ي, أ/إ/آ/ا, diacritics, tatweel (الســلام), and
Arabic-Indic digits all break naive matching.

**Test design:** pairs of (document form, query form) that must match, and
near-miss pairs that must **not** match (different words that normalization
could collapse, e.g. «علم» vs «عالم» must stay distinct; over-normalizing
ة→ه is for search keys only, never for display).

**Sample cases**
- N-01: doc «الإجابةُ الصحيحة» / query «الاجابه الصحيحه» → match.
- N-02: doc «مدرسة النور» / query «مدرسه النور» → match.
- N-03: doc «السعر ٢٥٠ جنيه» / query «السعر 250» → match.
- N-04: doc «على» / query «علي» → match in search key, but display keeps
  the original; a system that rewrites the stored text FAILS.
- N-05: doc «كتاب» / query «كاتب» → must NOT match.

**Rubric:** recall on must-match pairs, precision on must-not-match pairs.
**Pass threshold:** recall ≥98%, precision 100% on the trap set.

## Scoring sheet and release gate

Report exactly this shape, one line per class, with failing case IDs:

```
citation:      PASS 40/40
refusal:       FAIL 18/20  (R-07, R-13 answered without evidence)
dialect:       PASS mean 4.4/5, min 3, leaks 0
rtl:           PASS 38/38 price/date/phone, 57/60 overall
normalization: PASS recall 99%, precision 100%
RELEASE: BLOCKED — refusal class below threshold
```

A release is blocked if any class fails. "Mostly passing" is a fail with
extra words.

## Regression workflow

1. Every production bug becomes a permanent eval case before the fix ships:
   reproduce it as a fixture, watch it fail, fix, watch it pass, keep it.
2. Version the eval set with the product (`evals/v3/`); never silently edit
   an expected output to make a run pass — change it in a reviewed commit
   that explains why the old expectation was wrong.
3. Run the full set on every model, prompt, chunking, or embedding change.
   Arabic quality regresses silently when any of those move.
4. Keep a frozen holdout set that developers never tune against; report
   holdout scores separately to catch overfitting to the visible cases.
5. Track scores over time per class; a class trending down across three
   releases is a release blocker even if it is still above threshold.

## Privacy and data rules for eval sets

- Invented examples only; scrub names, phone numbers, grades tied to a real
  child, diagnoses, and order details before a case enters the set.
- If a real failure must become a case, rewrite it with fabricated details
  that preserve the failure shape, and note "rewritten from production".
- Eval logs are data too: apply the same retention and access rules as
  production logs.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

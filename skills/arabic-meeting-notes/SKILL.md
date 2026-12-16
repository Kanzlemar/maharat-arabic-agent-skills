---
name: arabic-meeting-notes
description: Turn Arabic and dialect meeting audio/transcripts into decisions, owners, and deadlines without inventing commitments.
---

# Arabic Meeting Notes — محاضر الاجتماعات

Use this skill to turn Arabic, Egyptian-dialect, or mixed Arabic-English
meeting audio/transcripts into a record people can act on: what was decided,
who owns what, by when, and what is still open. The failure this skill exists
to prevent is the polite invention: a summary that upgrades «هنشوف الموضوع»
into a commitment, assigns a task to whoever spoke last, or turns «قريب»
into a date. In Arabic meetings especially, agreement words («تمام»، «ماشي»،
«إن شاء الله») often mean "heard", not "I commit". This skill separates
hearing from committing, every time.

## Input handling

- **Transcript first, summary second.** Keep the raw transcript with
  timestamps and speaker labels; the notes cite it, never replace it.
- **Dialect stays quoted when wording matters.** If a commitment was made
  in dialect, quote it: قال محمود: «هخلص التقرير قبل الخميس». Paraphrasing
  dialect into formal Arabic is where meaning quietly changes.
- **English terms stay English.** «الـdeadline»، «الـdeployment»، product
  names, and numbers are kept as spoken; do not translate them into
  invented Arabic equivalents.
- **Numbers exactly as spoken.** «ميتين وخمسين ألف» is recorded as spoken,
  with a normalized field beside it (250,000) — never silently converted,
  because «خمسة» and «خمسين» are one mishearing apart.
- **Unclear audio is marked, not guessed:** `[غير واضح 00:14:32]` with the
  surrounding context. A guessed name or number in minutes becomes a false
  record that people act on.

## The three buckets — and the discipline between them

Every substantive point lands in exactly one bucket:

1. **قرار (Decision):** something the group settled. Test: could someone
   who was absent act on it without asking? «هنطلق النسخة التجريبية أول
   الشهر» is a decision only if the month and the version were actually
   named; otherwise it is an open question wearing a decision's clothes.
2. **مهمة (Action item):** needs **owner + task + deadline**, all three
   spoken or explicitly confirmed in the meeting. Missing any one of the
   three, it is not an action item yet — it goes to open questions with
   the missing piece named.
3. **سؤال مفتوح (Open question):** discussed but not settled, or settled
   in principle with owner/deadline missing. Record who raised it and
   what would close it.

**Agreement-word trap:** «تمام» after a proposal usually means the listener
understood. It becomes a commitment only when the person names themselves
and a time: «تمام، أنا هعملها وتبقى جاهزة الثلاثاء». When in doubt, the
notes say «وافق مبدئيًا، بدون موعد محدد» and the item sits in open
questions. Downgrading is always safer than upgrading: a false commitment
costs trust; a flagged open question costs one follow-up message.

## Owner and deadline discipline

- Owner is a **named person**, never a team («فريق التسويق») unless the
  meeting explicitly assigned the team and named who reports back.
- Deadline is a **date**, converted from relative speech against the
  meeting date and shown both ways: «قبل الخميس (2026-12-17)». «الأسبوع
  الجاي» without a day stays «الأسبوع القادم — بدون يوم محدد» in open
  questions until the owner pins it.
- «إن شاء الله هخلصها» with no date = intention, not a deadline. Record
  the intention, flag the missing date.
- If two people both seem to own a task, record both names and flag the
  overlap; do not silently pick one.
- Dependencies are recorded with the task: «يعتمد على: اعتماد الميزانية
  من الإدارة» — a deadline without its dependency is a future argument.

## Worked example

**Transcript excerpt (invented):**
> سارة: «طيب، صفحة الأسعار لازم تتحدث قبل حملة يناير.»
> محمود: «تمام، أنا هجهز الأسعار الجديدة وأبعتها لسارة قبل الخميس.»
> سارة: «وأنا هراجعها وأرفعها على الموقع. بس محتاجين اعتماد الخصم من
> الإدارة الأول.»
> كريم: «هنشوف موضوع الخصم ده ونتكلم فيه.»
> سارة: «يبقى إطلاق الحملة أول يناير زي ما اتفقنا.»

**Correct notes:**

قرارات:
- إطلاق حملة يناير في أول يناير (كما أُكد في الاجتماع).

مهام:
| المسؤول | المهمة | الموعد | يعتمد على |
|---|---|---|---|
| محمود | تجهيز الأسعار الجديدة وإرسالها لسارة | قبل الخميس | — |
| سارة | مراجعة الأسعار ورفعها على الموقع | بعد استلامها من محمود | اعتماد الخصم من الإدارة |

أسئلة مفتوحة:
- اعتماد نسبة الخصم من الإدارة: كريم قال «هنشوف موضوع الخصم» — بدون
  مسؤول مؤكد أو موعد. يُغلق عندما تعتمد الإدارة النسبة.

Note what the notes did **not** do: they did not assign the discount
approval to Karim (he only said «هنشوف»), did not give Sara a fixed date
(her deadline depends on Mahmoud and on approval), and did not drop the
dependency. That restraint is the skill.

## Summary writing

- Write the summary in clear, simple Arabic (فصحى مبسطة) even if the
  meeting was dialect; quote dialect only for commitments and decisions.
- Lead with decisions, then actions, then open questions. Attendees read
  the top; the transcript link serves everyone else.
- One line per decision. If a decision needs a paragraph, it was probably
  two decisions or none.
- Name absentees whose tasks were discussed: «نوقشت مهمة خالد في غيابه —
  تحتاج تأكيده». Never assign work to an absent person as if they agreed.
- Length: a one-hour meeting earns at most one page of notes. Longer means
  transcript material leaked into the summary.

## Output template

```
محضر اجتماع — [العنوان] — [التاريخ] — الحضور: [الأسماء]
الملخص: [٣-٥ أسطر]
القرارات:
- ...
المهام:
| المسؤول | المهمة | الموعد | يعتمد على |
الأسئلة المفتوحة:
- [السؤال] — يُغلق عندما: [...]
غير واضح في التسجيل: [timestamps]
رابط التسجيل/النص الكامل: [...]
```

## Quality checks before sending

1. Every action row has owner + task + deadline, or it moved to open
   questions. No exceptions, no «قريبًا» in the deadline column.
2. Every decision can be traced to a transcript moment; quote or timestamp
   anything contentious.
3. No commitment was upgraded from «تمام/ماشي/هنشوف» without a named owner
   and date in the transcript.
4. Numbers and names match the transcript exactly; normalized forms are
   additional, never replacements.
5. Absentees are flagged, unclear segments are marked with timestamps,
   and private side-conversations (salaries, personal matters mentioned
   in passing) are excluded from distributed notes.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

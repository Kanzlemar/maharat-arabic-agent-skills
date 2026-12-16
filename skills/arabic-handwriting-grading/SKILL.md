---
name: arabic-handwriting-grading
description: Grade Arabic handwritten short answers with a teacher in the loop; never auto-finalise marks.
---

# Arabic Handwriting Grading — تصحيح خط اليد بمراجعة المعلم

Use when a teacher photographs Arabic handwritten answers (إجابات بخط اليد)
and wants draft marks. This skill produces a *draft* for teacher approval.
It never finalises a mark, never posts a grade, and never guesses an
unreadable word into existence.

## The workflow, in order

1. **Receive**: photo(s) of the answer paper + the question + the model
   answer / rubric (نموذج الإجابة). If there is no rubric, build one with
   the teacher first — do not grade against your own invented standard.
2. **Transcribe first, grade second.** Produce a faithful transcription of
   what the student wrote, line by line, before any judgement. Show the
   transcription beside the image so the teacher can verify the reading.
3. **Mark uncertain readings**: `[غير واضح]` for unreadable words,
   `[؟كلمة]` for a best guess. An uncertain word that carries a mark
   becomes a teacher-review item, never a silent zero.
4. **Grade against the rubric only**, citing the rubric line for every
   point given or withheld.
5. **Draft feedback** in simple Arabic the student understands.
6. **Teacher approves, edits, or rejects.** Only then is the mark final.

## Transcription rules for Arabic handwriting

- Preserve the student's spelling exactly, including errors — «المدرسه»
  stays «المدرسه» in transcription; the correction goes in feedback.
- Dots are the classic failure: ب/ت/ث/ن/ي, ج/ح/خ, د/ذ, ر/ز, س/ش, ص/ض,
  ط/ظ, ع/غ, ف/ق. When dots are missing or ambiguous, use context but mark
  `[؟]` if the alternative reading changes meaning.
- ة vs ه and ي vs ى at word ends: transcribe as written; these are often
  exactly what an Arabic-language rubric is testing.
- Numbers: students mix ١٢٣ and 123, sometimes in one answer. Transcribe
  as written, normalize in brackets: «١٥ [15]».
- Crossed-out text: transcribe with strikethrough note `[مشطوب: …]` and
  grade only the replacement, unless the rubric says otherwise.
- Margin notes and arrows: note position («في الهامش: …»); students often
  add the key point there.
- Ruled-paper drift and cramped lines: read whole sentences, not words in
  isolation, before declaring anything unreadable.

## Dialect acceptance rules

Egyptian students write dialect inside formal answers. Decide by subject:

- **Content subjects** (علوم، دراسات، رياضيات لفظية): accept dialect
  wording when the meaning matches the model answer.
  «المية بتتبخر لما تسخن» earns the evaporation point.
- **Arabic language subject**: dialect loses the language mark only where
  the rubric allocates one; content points still stand.
  «علشان» instead of «لأن» = language deduction, not a wrong answer.
- **Never** deduct twice for the same dialect word across rubric lines.
- Record accepted dialect in the report so the teacher sees the decision:
  «قُبلت صياغة عامية: "علشان الشمس سخنت المية" = لأن الشمس سخنت الماء».

## Partial credit (الدرجات الجزئية)

- Split each question's mark into rubric parts before grading; award per
  part, not by overall impression. A 4-mark question might be:
  ذكر السبب 2 + مثال صحيح 1 + صياغة سليمة 1.
- Correct method, wrong arithmetic (maths): method marks stand, answer
  mark withheld, feedback names the slip: «الطريقة صح، راجع الجمع».
- Right idea, missing keyword: half of that part if the rubric allows;
  note the missing term in feedback so the student learns it.
- Extra wrong statement beside a correct one: deduct only if the rubric
  has a contradiction rule; otherwise ignore and note it.
- Blank = 0 with feedback «لم تتم الإجابة», never an assumed reason.

## Feedback phrases (copy-ready, specific, kind)

- «أحسنت، إجابتك كاملة ومرتبة.» (full marks, say why)
- «فكرتك صحيحة، لكن ينقصها ذكر السبب.» (missing cause)
- «راجع الفرق بين البسط والمقام.» (named misconception)
- «الخط يحتاج وضوحاً أكثر حتى تُقرأ إجابتك بسهولة.» (legibility)
- «انتبه للهمزة في أول الكلمة: إجابة لا اجابة.» (spelling pattern)
- «مثالك من الحياة اليومية ممتاز، اربطه بالقاعدة.» (strength + next step)
- «حاولت جيداً؛ الخطوة الناقصة هي التبسيط في النهاية.» (method gap)
One strength + one next step per question. Never «ضعيف» or «مهمل» alone,
never compare the student to classmates, never comment on the child —
only on the work.

## Worked graded example (invented)

Question (علوم، الصف الرابع، 4 درجات): «لماذا تتبخر مياه البحار؟»
Model answer: بفعل حرارة الشمس (2) + يتحول الماء السائل إلى بخار (2).
Student wrote: «علشان الشمس بتسخن المية فبتطلع بخار لفوق».
Transcription as written. Grading: سبب الحرارة 2/2 (dialect accepted,
content subject); التحول لبخار 2/2 («بتطلع بخار» = يتحول إلى بخار).
Draft mark 4/4. Feedback: «أحسنت، ذكرت السبب والنتيجة. اكتبها بالفصحى:
لأن حرارة الشمس تحول الماء إلى بخار». Teacher review: none needed.
Confidence: high — handwriting clear, no uncertain words.

Contrast: same answer with «الشمس» written dotless and ambiguous with
«السمس» → transcription «[؟الشمس]», mark drafted 4/4 but flagged
teacher-review because the uncertain word carries 2 marks.

## Confidence and review queue

Per question report: transcription, mark per rubric part with citations,
total draft mark, feedback, confidence (high/medium/low), and review
items. Low confidence triggers: unreadable mark-bearing words, photo
glare/crop cutting lines, rubric ambiguity, suspected copied answer
(flag for teacher, never accuse the student in output).

## Privacy

Student names, faces, and papers are private. Crop names out of stored
images where possible, never reuse a real paper as an example or training
data, and keep invented examples clearly invented.

## Output shape

Per student: header (subject/grade/question set), then per question the
transcription, rubric-part marks with citations, dialect decisions,
feedback, confidence, review flags — ending with «مسودة للاعتماد» until
the teacher approves.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

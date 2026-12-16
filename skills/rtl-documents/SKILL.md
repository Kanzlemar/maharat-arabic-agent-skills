---
name: rtl-documents
description: Fix Arabic RTL reading order, mixed Arabic-English-number text, and document structure in PDFs, HTML, and office files. Use when Arabic documents, PDFs, tables, dates, phone numbers, or mixed-direction text render garbled, reversed, or in the wrong order.
---

# RTL Documents — مستندات عربية الاتجاه

Arabic text fails in software in ways Latin text never does: numbers
jump to the wrong end of the sentence, PDF extraction returns words in
visual order, tables mirror incorrectly, and a phone number reads
backwards. Almost all of it traces to one algorithm and a few
repeatable pitfalls.

## The bidi algorithm in one paragraph

Unicode text is stored in **logical order** (the order it is typed and
read). The Unicode Bidirectional Algorithm (UAX #9) computes
**visual order** for display: Arabic runs flow right-to-left, embedded
Latin words and European digits flow left-to-right inside them, and
"weak" characters — spaces, punctuation, +, -, %, parentheses — take
the direction of their surroundings. Every RTL bug is a weak character
or an embedded run resolving the wrong way, or a tool handing you
visual-order text where you expected logical order.

## Classic pitfalls, with fixes

### Numbers and units
- Logical: `السعر 100 جنيه` displays correctly; the digits are an LTR
  run inside RTL text.
- `خصم 20%` — the % is weak and may jump: some renderers show `%20`.
  Fix: write `خصم 20٪` (Arabic percent U+066A) or isolate:
  `خصم ⁦20%⁩` (U+2066…U+2069).
- Ranges: `من 10 إلى 20` is safe; `10-20` inside Arabic may display
  `20-10`. Write the range with إلى or isolate `⁦10-20⁩`.
- Negative numbers and decimals: `-5 درجات`, `3.5 كجم` — isolate the
  whole numeric token when a sign or decimal point is present.

### Dates and times
- `2026/12/16` inside Arabic can display reversed by segments.
  Prefer `16 ديسمبر 2026` in prose; isolate ISO dates: `⁦2026-12-16⁩`.
- Times: `الساعة 3:30 عصرًا` usually renders fine; `3:30 PM` needs
  isolation or it becomes `PM 3:30` at the wrong end.

### Phone numbers
- `اتصل على 0100 123 4567` — digit groups are LTR runs separated by
  weak spaces; groups can reorder. Fix: isolate the full number
  `⁦0100 123 4567⁩`, or set the element `dir="ltr"` in HTML.
- International format `+20 100 123 4567`: the leading + is weak and
  migrates to the end. Isolation is mandatory.

### Mixed Arabic-English
- `استخدم Python 3.12` — fine. `ملف report.pdf` — the dot is weak;
  some renderers show `pdf.report`. Isolate filenames: `⁦report.pdf⁩`.
- English at sentence end: `اللغة المستخدمة هي English.` — the final
  period may jump before English. End with the Arabic word or isolate.
- Parentheses mirror automatically in proper renderers: `(ملحوظة)`
  displays with brackets facing correctly. If they face backwards, the
  text was stored in visual order — fix the source, don't swap brackets.

### The isolation toolkit
- U+2066 LRI / U+2067 RLI / U+2068 FSI … U+2069 PDI: wrap embedded
  opposite-direction runs (numbers, codes, filenames, URLs).
- U+200F RLM / U+200E LRM: zero-width marks that anchor weak
  characters; RLM after a trailing number keeps punctuation in place.
- Never use U+202A–U+202E embedding/override controls in user content;
  they are a spoofing vector and many platforms strip them.

## PDF extraction order

PDFs store glyphs positioned on a page, not sentences. Extractors
return either logical or visual order, and Arabic exposes the difference
brutally:

- **Visual-order output** reads each line reversed word-by-word:
  `الصحيحة الإجابة هي` instead of `الإجابة الصحيحة هي`. Detect it:
  if ال appears at word ends or sentences read backwards, reorder
  tokens per line before any other processing.
- **Column layouts:** two-column Arabic pages extract right column
  first. Extractors that sort by x-coordinate ascending return the
  left column first — wrong for Arabic. Sort blocks by descending x
  within a row band.
- **Tables:** header row is the rightmost column in Arabic tables.
  Rebuild column order right-to-left; verify against a rendered page
  image, never trust extraction order alone.
- **Headers/footers/page numbers** repeat on every page and poison
  chunks: detect lines repeated on >60% of pages and strip them.
- **Scanned PDFs** need OCR with an Arabic model; check ة/ه, ى/ي,
  and digit direction on a sample page before batch OCR.
- Tools: PyMuPDF (`page.get_text("blocks")`, sort blocks yourself)
  gives control; plain `pdftotext` without `-raw` often returns
  visual order for Arabic. Always eyeball one extracted page against
  the rendered original.

## HTML and CSS

```html
<html lang="ar" dir="rtl">
```
- Set `dir="rtl"` on the root, `lang="ar"` for screen readers and
  hyphenation. Per-element `dir="ltr"` for code, phone, email, URLs.
- Use CSS logical properties, never physical ones:
  `margin-inline-start`, `padding-inline-end`, `inset-inline-start`,
  `text-align: start`. Physical `left/right` breaks the mirror.
- Flexbox and Grid follow `dir` automatically; icons that imply
  direction (back arrows, progress) must flip, media controls and
  clocks must not.
- `unicode-bidi: isolate` on user-generated names/titles inside
  sentences prevents one user's text reordering the whole line.
- Numbers in inputs: `inputmode="numeric"` with `dir="ltr"` for phone
  and OTP fields, even in an RTL form.
- Fonts: ship a real Arabic font (IBM Plex Sans Arabic, Cairo, Noto
  Kufi Arabic). Fallback fonts render ة and ى inconsistently and
  break line height; set `line-height: 1.8` minimum for Arabic body.

## Office documents (Word / Excel / Slides)

- Word: paragraph direction is a property, not alignment. Right-aligned
  LTR paragraphs still order numbers wrongly; set paragraph RTL and
  language Arabic so spellcheck and numbering behave.
- Excel: sheet view right-to-left is a workbook setting; dates and
  phone columns should be text or LTR-formatted, or Excel reorders
  digit groups on export.
- Slides: mirror the layout, not just the text — title right, bullet
  indent from the right, charts keep LTR axes with Arabic labels.

## QA checklist (run on a real phone screenshot)

- [ ] Sentence with number + unit reads in correct order.
- [ ] Percent, range, negative, and decimal values not flipped.
- [ ] Date and time segments in intended order.
- [ ] Phone number groups in intended order, + at the left of number.
- [ ] English word/filename/URL inside Arabic not split or moved.
- [ ] Trailing punctuation at the visual left end of Arabic lines.
- [ ] Table first column on the right; totals under correct columns.
- [ ] Back/forward icons flipped; play button and clock not flipped.
- [ ] Form labels right, inputs usable, OTP field LTR.
- [ ] Extracted PDF page matches rendered page word-for-word.
- [ ] Light and dark mode both checked; Arabic font actually loaded.

## Workflow

1. Reproduce with the smallest failing string; identify the weak
   character or run that flipped.
2. Fix at the source: logical order storage, isolation marks, or
   `dir` attributes — never by reversing strings manually.
3. For PDFs, verify extraction against a rendered page before batching.
4. Re-run the QA checklist on device; desktop RTL success does not
   prove mobile correctness.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

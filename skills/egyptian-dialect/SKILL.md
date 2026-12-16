---
name: egyptian-dialect
description: Understand and write natural Egyptian Arabic, and convert between Egyptian dialect, Modern Standard Arabic, and English without losing meaning. Use when the user writes Egyptian dialect or asks for Egyptian wording.
---

# Egyptian Dialect

## Workflow
1. Preserve the user's original Arabic text and meaning; never silently replace dialect, names, numbers, or religious/legal wording.
2. State assumptions when dialect, grade, subject, or document source is ambiguous.
3. Prefer cited, verifiable output over fluent guessing; refuse or flag uncertainty when evidence is missing.
4. Keep private data out of examples, logs, and generated files.
5. Return output in the user's language and dialect unless they ask otherwise.

## Quality checks
- Arabic spelling and RTL order read naturally.
- Numbers, dates, names, and units are unchanged unless conversion was requested.
- Mixed Arabic-English terms are placed so the sentence reads correctly right-to-left.
- The result is usable without exposing credentials or personal data.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

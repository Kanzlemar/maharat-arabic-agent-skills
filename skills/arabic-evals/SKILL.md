---
name: arabic-evals
description: Evaluate Arabic and dialect AI outputs: citations, refusals, dialect quality, RTL rendering.
---

# Arabic Evals

Use to test Arabic, Egyptian-dialect, RAG, and RTL outputs before release.

## Checks
- Citation check: every factual claim traces to a retrieved source; unsupported claims fail.
- Refusal check: when evidence is missing, the system refuses instead of inventing.
- Dialect check: native speakers rate naturalness; translated-sounding dialect fails.
- RTL check: mixed Arabic, English, numbers, and dates render in correct reading order on a real phone screenshot.
- Normalization check: search matches across alef, ya, ta marbuta, and diacritic variants.
- Privacy check: no student, patient, customer, or credential data in prompts, logs, or examples.

## Output
Pass/fail per check with the failing examples, counts, and the smallest fix that closes each failure. Never round a partial pass up to a pass.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

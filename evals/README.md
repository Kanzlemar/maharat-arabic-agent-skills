# Arabic Evals

120-item evaluation set (`arabic_evals.jsonl`): normalization, dialect, digits, number words, dates, amounts, stems, lexicon, and refusal behaviour. Invented examples only.

Run the executable subset:
```bash
python3 evals/run_evals.py
```
110 executable items are scored by code; 10 refusal items need human/LLM judging. Report pass/fail per task, never a rounded-up average. Grow it with native-speaker-checked cases.

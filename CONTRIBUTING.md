# Contributing to Maharat

Maharat grows from real Arabic and dialect workflows that global tools miss.

## Add a skill
1. Create `skills/<name>/SKILL.md` with `name` and `description` front matter.
2. State when to use it, hard rules, and the exact output shape.
3. Include only invented examples. Never commit student, patient, customer, family, or credential data.
4. Add tests for any code change and run `python3 -m unittest discover -s tests`.

## Dialect contributions
Native speakers own dialect quality. Name the dialect and country, and include evaluation examples a native speaker has checked.

## Quality bar
No invented metrics, no auto-finalised marks, no medical diagnosis, no unsupported claims. Partial passes are reported as partial.

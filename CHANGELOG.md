# Changelog

## v2.2.1 — 2026-12-16
- Fixed all 6 reported demo defects: receipt card arithmetic (283.50), ال-prefixed lexicon matching, 3-case negation (لم/لن/لا), future verb table + phrase order, punctuation tokenization, amount button (الإجمالي/last number, piasters, currency preserved). 15 regression cases.

## v2.2.0 — 2026-12-16
- Closed known gaps: 120 unique evals (no variants), Python dialect engine synced with site demo (phrases/negation/future), root lexicon expanded, social preview image

## v2.1.0 — 2026-12-16
- Root engine (محرك الجذور): extract_root MCP tool, pattern + lexicon, weak-letter flagging (15 tools)
- Full canonical Apache-2.0 LICENSE (GitHub now detects Apache-2.0)
- Pages site rebuilt: live demo, before/after examples, skills grid

## v2.0.0 — 2026-12-16
- All 13 skills rewritten with deep unique content: 282 → 2,009 lines (vocabulary tables, verbatim scripts, worked examples, schemas, rubrics)
- 5 new MCP tools (14 total): MSA→Egyptian lexicon, Egyptian number words, light stemmer, tokenizer, Arabic date parser
- Eval set expanded to 120 items with an executable runner (115/115 passing)

## v1.0.1 — 2026-12-16
- Rights preservation: NOTICE, COPYRIGHT.md, copyright attribution in every skill and README

## v1.0.0 — 2026-12-16
- Complete package: SECURITY, CODE_OF_CONDUCT, PR template, Dependabot, CITATION, llms.txt
- MCP registry server.json, Claude plugin manifest, GitHub Pages site in docs/
- PyPI-ready metadata, Makefile

## v0.3.0 — 2026-12-16
- 3 new skills: clinic-reception-arabic, arabic-meeting-notes, egyptian-commerce (13 total)
- 3 new MCP tools: convert_arabic_digits, slugify_arabic, extract_amounts (9 total)
- One-command skill installer, starter Arabic eval set, issue templates, full Arabic README, CI badge
- Test suite expanded to 9 tests

## v0.2.0 — 2026-12-16
- 3 new skills: arabic-handwriting-grading, egyptian-voice-elderly, arabic-evals (10 skills total)
- 3 new MCP tools: strip_diacritics, arabic_ratio, bidi_wrap (6 tools total)
- GitHub Actions test workflow, CONTRIBUTING guide, examples
- Test suite expanded to 6 tests

## v0.1.0 — 2026-12-16
- First public release: 7 Arabic/Egyptian skills, dependency-free MCP server with 3 tools, Arabic and English READMEs

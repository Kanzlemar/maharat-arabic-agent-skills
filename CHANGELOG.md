# Changelog

## v3.2.1 — 2026-12-16
- Adversarial fixes: feminine/hollow past (هي راحت), irregular جاء/أعطى/اشترى, هو بيحب, هو اشتغل, malformed amounts rejected, JS/Python parity 60 sentences.

## v3.2.0 — 2026-12-16
- Conjugation wired into sentences (present بـ, past), amounts thousands fix, date validation+ISO, number words آلاف/مليونين + float rejection, real MCP tool descriptions, type coercion, conjugate argument validation

## v3.1.0 — 2026-12-16
- Deep-audit fixes: ana conjugation (بروح/هروح, past راح/راحوا), JS/Python parity check in CI, eval dedup + sentence-level dialect evals (141 total), verbs/MCP tests, fake verb keys removed, MSA_FORMS أكل fix, __init__ exports all tools, install.sh backs up instead of rm -rf, CI script regex non-greedy
## v3.0.1 — 2026-12-16
- MCP per-tool schemas + error handling; أن+verb dialect rule
## v3.0.0 — 2026-12-16
- Site syntax fix + CI JS check, 155 verbs, Levantine+Gulf skills (15 skills, 16 tools)
## v2.3.0 — 2026-12-16
- Egyptian verb conjugation engine + conjugate_egyptian tool
## v2.2.3 — 2026-12-16
- Unknown verbs left unchanged; سـ future; common verbs; duplicate JSON key removed
## v2.2.2 — 2026-12-16
- Broader dialect verb tables; root plural/derived patterns

## v2.2.1 — 2026-12-16
- Fixed all 6 reported demo defects: receipt card arithmetic (283.50), ال-prefixed lexicon matching, 3-case negation (لم/لن/لا), future verb table + phrase order, punctuation tokenization, amount button (الإجمالي/last number, piasters, currency preserved). 15 regression cases.

## v2.2.0 — 2026-12-16
- Closed known gaps: 120 unique evals (no variants), Python dialect engine phrases/negation/future (JS/Python parity enforced by scripts/parity_check.py since v3.1.0), root lexicon expanded, social preview image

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

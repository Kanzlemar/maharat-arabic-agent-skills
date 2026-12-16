# Maharat — Arabic Agent Skills

**Agent Skills and MCP tools for Arabic and Egyptian dialect, built for the workflows global tools still miss.**

Arabic is supported in many AI products. Egyptian dialect, RTL documents, Arabic handwriting workflows, local receipts, WhatsApp customer flows, and curriculum structure are not. Maharat packages that missing layer as portable `SKILL.md` skills plus a dependency-free MCP server.

## Skills
- `skills/arabic-normalization` — Normalize Arabic text safely for search, RAG, and matching while preserving the original.
- `skills/egyptian-dialect` — Understand and write natural Egyptian Arabic, and convert between Egyptian dialect, Modern Standard Arabic, and English without losing meaning.
- `skills/rtl-documents` — Fix Arabic RTL reading order, mixed Arabic-English-number text, and document structure for PDFs and office files.
- `skills/arabic-rag` — Build Arabic and Egyptian-dialect RAG with cited answers, refusal when evidence is missing, and per-grade/subject metadata.
- `skills/whatsapp-arabic` — Design Arabic WhatsApp customer flows in Egyptian dialect with clear menus, escalation, and privacy-safe data collection.
- `skills/egyptian-receipts` — Extract structured data from Egyptian receipts and invoices, including Arabic names, amounts, dates, tax, and payment method.
- `skills/arabic-curriculum` — Turn Arabic lessons into explanations, exam questions, homework, rubrics, and feedback aligned to grade, subject, and term.

## Quick start
```bash
git clone <repo-url>
cd maharat-arabic-agent-skills
python3 -m unittest discover -s tests
PYTHONPATH=src python3 -m maharat.mcp_server
```

Install a skill by copying its folder into your agent skills directory, for example:
```bash
cp -r skills/egyptian-dialect ~/.claude/skills/
```

## MCP tools
- `normalize_arabic` — search-friendly Arabic normalization, original preserved by caller
- `dialect_hint` — heuristic Egyptian-dialect marker detection
- `contains_arabic` — Arabic script detection

## Roadmap
- Arabic handwriting grading skill and benchmark
- Egyptian voice-agent skill for elderly and non-readers
- Arabic document/RAG evaluation set with citations and refusals
- More dialects with contributor-owned evaluation data

## License
Apache-2.0. Examples must never contain private student, patient, customer, or credential data.

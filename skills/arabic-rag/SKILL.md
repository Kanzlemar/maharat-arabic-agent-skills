---
name: arabic-rag
description: Build Arabic and Egyptian-dialect RAG with cited answers, refusal when evidence is missing, and per-grade/subject/term metadata. Use when building Arabic search, document QA, curriculum retrieval, or education RAG over Arabic PDFs.
---

# Arabic RAG — استرجاع عربي موثّق

Arabic RAG fails differently from English RAG: spelling variants split
the index, teacher PDFs carry branding in every chunk, dialect questions
must match MSA documents, and a fluent invented answer is worse than no
answer in education. This skill covers the full pipeline with those
failure modes first.

## Corpus preparation

### Extraction
- Born-digital PDFs: extract with PyMuPDF blocks, sort right-to-left,
  verify one page against the rendered original (see rtl-documents).
- Scanned PDFs: Arabic OCR, then a mandatory cleaning pass — raw OCR
  output is never ingested. Sample-check ة/ه, ى/ي, hamza, and digits.
- Image-only files are flagged as such, never claimed as indexed.

### Cleaning teacher branding
Egyptian education PDFs repeat teacher names, watermarks, phone
numbers, URLs, and channel branding on every page. Left in chunks, they
pollute embeddings and leak into answers.

- Strip teacher names in all forms, watermarks, headers/footers, page
  numbers, URLs, and phone numbers from chunk text **and titles**.
- Keep scientific content verbatim; never rewrite the lesson.
- Never modify original PDFs; cleaning happens on extracted text.
- Verify per batch: residual branding scan = 0 hits, read a random
  20-chunk sample, and check content sentinels (known phrases that must
  survive) before/after.

### Deduplication before embedding
- Exact copies only: hash normalized text; identical hash = duplicate,
  keep one canonical copy. Embedding the same content twice wastes
  money and skews retrieval.
- Different teachers explaining the same lesson are **not** duplicates.
  No content-similarity clustering deletes a teacher's version.

## Metadata schema — filter before you search

Every chunk carries structured metadata; retrieval filters on it first,
ranks second. A question from الصف الخامس must never retrieve ثانوية
content because it scored higher.

```json
{
  "grade": "primary-5",
  "subject": "science",
  "term": 1,
  "unit": "unit-2",
  "lesson": "photosynthesis",
  "doc_id": "sci-p5-t1-u2-l3",
  "page": 14,
  "source_title": "العلوم — الصف الخامس — الترم الأول",
  "language": "ar",
  "dialect": "msa"
}
```

- One collection/partition per grade; never one mixed pile.
- School year matters: 2026/2027 editions supersede 2025/2026; version
  the metadata and retire superseded documents explicitly.
- Ministry books, teacher notes, and exam models are different
  `doc_type` values; exam answers must not leak into lesson retrieval.

## Chunking Arabic text

- Chunk on structure first: heading → paragraph → sentence. Arabic
  headings are short; carry the heading path into every chunk
  (`الوحدة الثانية > البناء الضوئي > تعريف`) or chunks lose context.
- Target 300–600 Arabic tokens per chunk with 10–15% overlap; Arabic
  morphology packs more meaning per token than English, so English
  chunk sizes overshoot.
- Never split inside a worked example, equation, or table; keep
  question + answer pairs in one chunk for exam material.
- Tables: serialize row-wise with column headers repeated, in
  right-to-left column order.
- Store original text for citation and normalized text (alef/ya/ta
  marbuta folded, diacritics/tatweel stripped) for matching.

## Embeddings

- **BGE-M3** (1024 dims) is the default: strong Arabic + English,
  dense + sparse + multi-vector in one model, runs locally.
- Store in pgvector with an HNSW index; filter by metadata in the
  same query so filtered retrieval stays fast and correct.
- Embed the normalized form; keep originals for display/citation.
- Dialect questions vs MSA documents: BGE-M3 bridges much of it, but
  add query expansion for known dialect terms (عايز→أريد، إزاي→كيف)
  and measure recall with dialect test questions, not only MSA ones.

## Hybrid retrieval

1. Metadata filter (grade, subject, term) — hard constraint.
2. Dense vector search (BGE-M3) for meaning.
3. Sparse/BM25 over normalized text for exact terms, names, formulas.
4. Fuse with reciprocal rank fusion; rerank top 20–50 with a
   cross-encoder if latency allows.
5. Return chunks with doc_id, page, and heading path for citation.

Pure vector search misses exact Arabic terms (قانون نيوتن الثاني);
pure BM25 misses dialect paraphrase. Hybrid is not optional.

## Answer generation rules

- **Cite every factual claim** to a retrieved chunk:
  `البناء الضوئي هو… [العلوم، الصف الخامس، ص 14]`.
- **Refuse when evidence is missing:** «المصادر المتاحة لا تحتوي على
  إجابة هذا السؤال» — never fill gaps from model memory in education
  mode. A refused answer is a correct answer.
- Answer in the student's register: dialect explanation, MSA terms.
  «يعني إيه؟ ببساطة…» then the formal definition.
- Numbers, formulas, and dates come from chunks verbatim; if two
  chunks disagree, surface both with citations instead of picking one.
- No teacher names, phone numbers, or branding in answers, even if a
  chunk slipped through cleaning.

## Evaluation

Build the eval set before tuning anything:

- 100+ real questions per grade/subject, half in Egyptian dialect,
  each with gold doc_id/page and expected answer.
- Metrics: recall@6 (is the gold chunk retrieved?), citation accuracy
  (does the cited chunk support the claim?), refusal accuracy on
  out-of-corpus questions, answer correctness judged against gold.
- Track per-grade scores separately; an average hides a broken grade.
- Regression-test every cleaning, chunking, or embedding change
  against the same set; report counts, never rounded-up claims.
- Sentinel queries: known phrases that must retrieve their document
  first, run after every ingest.

## Ingest discipline

- Ingest only verified batches: cleaning scan = 0, sample read done,
  manifest recorded. A settlement count is not a content pass.
- Post-ingest verification: document/chunk counts per grade, sentinel
  queries, Arabic retrieval proof with dialect questions.
- Rollback path: versioned collections; a bad ingest never overwrites
  the last verified one.

## Common failures

1. One mixed collection for all grades — wrong-grade answers.
2. Branding left in chunks — teacher names in student answers.
3. Normalized text displayed — ة taught as ه.
4. MSA-only eval questions — dialect recall silently broken.
5. No refusal rule — fluent invention presented as curriculum.
6. Chunking by fixed character count through tables and examples.
7. Re-embedding duplicates — cost doubled, ranking skewed.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

---
name: egyptian-receipts
description: Extract structured data from Egyptian receipts and invoices, including Arabic names, amounts, dates, tax, and payment method. Use when parsing Egyptian receipts, invoices, or expense photos.
---

# Egyptian Receipts — استخراج بيانات الفواتير المصرية

Use this skill to turn a photo or scan of an Egyptian receipt/invoice
(فاتورة / إيصال / بون) into structured, auditable data. Egyptian paper is
messy: thermal print that fades, Arabic-Indic digits, handwritten amounts,
tax stamps, and totals written in words. Extract what is printed, flag what
is uncertain, never invent a number.

## Anatomy of an Egyptian invoice

A formal Egyptian tax invoice (فاتورة ضريبية) carries, top to bottom:

- Seller name (اسم البائع / الشركة) and commercial register (سجل تجاري).
- Tax registration number (رقم التسجيل الضريبي): 9 digits, often grouped
  `123-456-789`. This is the seller's, not the buyer's.
- Invoice serial (رقم الفاتورة) and date (التاريخ), sometimes Hijri beside
  Gregorian — record Gregorian; note Hijri only if Gregorian is absent.
- Buyer name (اسم المشتري), sometimes «نقدي» for cash walk-in sales.
- Line items: description (البيان), quantity (الكمية), unit price (سعر
  الوحدة), line total (الإجمالي).
- Subtotal before tax (الإجمالي قبل الضريبة).
- VAT line: ضريبة القيمة المضافة 14% — the standard Egyptian rate.
  Some goods are exempt (معفاة) or at reduced rates; read the printed rate,
  never assume 14%.
- Discount (خصم), service charge (خدمة) in restaurants, delivery (توصيل).
- Grand total (الإجمالي / الصافي المستحق) in digits AND in words
  (فقط … جنيه لا غير). The words are legally controlling — if digits and
  words disagree, flag it; do not silently pick one.
- Payment method: نقداً (cash), فيزا (card), آجل (on credit), تحويل.
- Stamp and signature (ختم وتوقيع) — note presence, never transcribe a
  signature as a name.

Restaurant/café receipts add: table number, waiter, 12% service + 14% VAT
applied in that order — check which base each percentage used.
Pharmacy receipts add: drug names in Latin script, batch/expiry sometimes.
Supermarket thermal receipts: item names abbreviated Arabic, weight items
in kg with price per kilo, loyalty points (نقاط) that are NOT money.

## Digits: the number-one source of errors

- Arabic-Indic digits ٠١٢٣٤٥٦٧٨٩ appear on older and government paper.
  Convert: ٠=0 ١=1 ٢=2 ٣=3 ٤=4 ٥=5 ٦=6 ٧=7 ٨=8 ٩=9.
- The Arabic decimal separator ٫ and thousands separator ٬: ١٬٢٥٠٫٥٠ =
  1250.50. A dot may be a thousands separator in print (1.250 = 1250).
- Piastres (قرش): 100 piastres = 1 pound. «12.50» usually means 12 pounds
  50 piastres, but «1250 قرش» is also 12.50 EGP. Record currency and unit.
- Handwritten totals: ٢ and ٣, ٥ and ٠, and ٧/٨ are classic confusions.
  Cross-check against the amount in words before accepting.

## Amount in words (المبلغ بالحروف)

Parse and verify, e.g. «فقط ألف ومائتان وخمسون جنيهاً لا غير» = 1250 EGP.
Common forms: مائة/مية 100، مائتان 200، ثلاثمائة 300، ألف 1000،
ألفان 2000، خمسة آلاف 5000، مليون 1,000,000. Dialect spellings (ميتين،
تلتمية، خمسمية) appear on handwritten receipts — accept and normalize.
If words ≠ digits, output both and set `total_mismatch: true`.

## Extraction schema

```json
{
  "seller_name": "شركة النور للتجارة",
  "seller_tax_id": "123-456-789",
  "invoice_number": "10452",
  "date": "2026-12-10",
  "buyer_name": null,
  "currency": "EGP",
  "items": [
    {"description": "سكر أبيض 1كجم", "quantity": 2,
     "unit_price": 38.0, "line_total": 76.0}
  ],
  "subtotal": 76.0,
  "vat_rate_percent": 14,
  "vat_amount": 10.64,
  "discount": 0,
  "service_charge": 0,
  "delivery": 0,
  "total_digits": 86.64,
  "total_words": "ستة وثمانون جنيهاً وأربعة وستون قرشاً",
  "total_mismatch": false,
  "payment_method": "cash",
  "stamp_present": true,
  "confidence": "high",
  "uncertain_fields": []
}
```

Rules: money as numbers with two decimals; dates ISO `YYYY-MM-DD`;
missing fields are `null`, never guessed; every low-confidence field is
named in `uncertain_fields` with the raw reading kept in a note.

## Arithmetic verification (always run)

1. Sum of line totals = subtotal? If not, re-read quantities/prices.
2. VAT = taxable base × printed rate, rounded to piastres. A 1–2 piastre
   rounding difference is normal; more is a misread.
3. Subtotal + VAT + service + delivery − discount = grand total?
4. Total in words = total in digits?
Report each check pass/fail. A receipt that fails arithmetic is flagged
for human review, not "fixed" by adjusting a field.

## OCR pitfalls specific to Egyptian paper

- Thermal receipts fade from the edges; the total is often the faintest
  line. Enhance contrast before OCR; if the total is unreadable, say so.
- Arabic item names run right-to-left while numbers run left-to-right on
  the same line — naive OCR swaps price and quantity. Verify with math.
- The letter ة/ه and ي/ى endings in shop names: transcribe as printed.
- Stamps overlap totals. Read around the stamp; note `stamp_over_total`.
- Carbon copies (نسخة كربونية) double-print digits: 11 may be a doubled 1.
- QR codes on e-invoices encode seller, tax ID, timestamp, total, VAT —
  decode and cross-check against print when available; print wins on
  conflict, with the conflict reported.

## Worked example

Photo shows: «مطعم الشام — فاتورة 2210 — 10/12/2026 — 2 شاورما لحم 180،
1 عصير مانجو 60، خدمة 12%، ضريبة 14%، الإجمالي 307.58، نقداً».
Extraction: items 180+60=240 subtotal; service 12% = 28.80; VAT base
268.80 × 14% = 37.63 (printed 38.78 would fail check 2 — flag it);
expected total 306.43. If the printed total is 307.58, arithmetic fails:
output the printed values, `confidence: "low"`,
`uncertain_fields: ["vat_amount","total_digits"]`, and ask for a clearer
photo. Never overwrite the printed total with your computed one.

## Privacy and retention

Receipts contain names, phone numbers, tax IDs, sometimes card last-4.
Extract only fields the task needs, never publish example receipts with
real data, and never store full card numbers — last 4 only, if printed.

## Output shape

The JSON above, the four arithmetic checks with pass/fail, uncertain
fields with raw readings, and a one-line Arabic summary:
«فاتورة مطعم الشام رقم 2210 بتاريخ 10/12/2026 بإجمالي 306.43 جنيه نقداً».

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.

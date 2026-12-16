# Examples

Invented examples only — never real student, patient, or customer data.

## Normalize for search
Input: `الإجابةُ الصحيحة` → normalized: `الاجابه الصحيحه` (original kept for display)

## Dialect hint
Input: `عايز أعرف كده ليه` → dialect: egyptian, markers: عايز، كده، ليه

## MCP call
```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"normalize_arabic","arguments":{"text":"الإجابةُ الصحيحة"}}}
```

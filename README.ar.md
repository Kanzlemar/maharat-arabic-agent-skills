# مهارات — مهارات وكلاء عربية

**مهارات Agent Skills وأدوات MCP للعربية والعامية المصرية، للشغل اللي الأدوات العالمية لسه مش بتغطيه.**

## المهارات (13)
تطبيع النص العربي، العامية المصرية، مستندات RTL، RAG عربي، واتساب عربي، فواتير مصرية، مناهج تعليمية، تصحيح خط اليد بمراجعة المعلم، صوت مصري لكبار السن، تقييم عربي، استقبال عيادات، محاضر اجتماعات عربية، وتجارة مصرية على واتساب.

## أدوات MCP (15)
`normalize_arabic`، `dialect_hint`، `contains_arabic`، `strip_diacritics`، `arabic_ratio`، `bidi_wrap`، `convert_arabic_digits`، `slugify_arabic`، `extract_amounts`، `msa_to_egyptian_hint`، `number_to_egyptian_words`، `light_stem`، `tokenize_arabic`، `parse_arabic_date`، `extract_root` (محرك الجذور).

## التشغيل
```bash
git clone https://github.com/a01094283456-coder/maharat-arabic-agent-skills
cd maharat-arabic-agent-skills
python3 -m unittest discover -s tests
./scripts/install.sh
PYTHONPATH=src python3 -m maharat.mcp_server
```

الترخيص Apache-2.0. الأمثلة مخترعة دائمًا، بلا بيانات طلاب أو مرضى أو عملاء حقيقية.

Copyright © 2026 Ahmed Ahmed. Licensed under Apache-2.0; keep attribution and NOTICE.

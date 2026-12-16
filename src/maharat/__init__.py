"""Maharat: Arabic agent skills and MCP tools."""
from .text import (normalize_arabic, dialect_hint, contains_arabic, strip_diacritics,
                   arabic_ratio, bidi_wrap, convert_arabic_digits, slugify_arabic,
                   extract_amounts, msa_to_egyptian_hint, number_to_egyptian_words,
                   light_stem, tokenize_arabic, parse_arabic_date, extract_root)
from .verbs import conjugate
__all__=["normalize_arabic","dialect_hint","contains_arabic","strip_diacritics","arabic_ratio",
         "bidi_wrap","convert_arabic_digits","slugify_arabic","extract_amounts",
         "msa_to_egyptian_hint","number_to_egyptian_words","light_stem","tokenize_arabic",
         "parse_arabic_date","extract_root","conjugate"]

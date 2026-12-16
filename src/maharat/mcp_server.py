
"""Minimal dependency-free MCP-style JSON-RPC stdio server.
Tools: 16 Arabic/Egyptian tools including extract_root and conjugate_egyptian.
"""
import json, sys
from .verbs import conjugate
from .text import normalize_arabic, dialect_hint, contains_arabic, strip_diacritics, arabic_ratio, bidi_wrap, convert_arabic_digits, slugify_arabic, extract_amounts, msa_to_egyptian_hint, number_to_egyptian_words, light_stem, tokenize_arabic, parse_arabic_date, extract_root
TOOLS={"normalize_arabic":lambda a:{"normalized":normalize_arabic(a.get("text",""))},
       "dialect_hint":lambda a:dialect_hint(a.get("text","")),
       "contains_arabic":lambda a:{"contains_arabic":contains_arabic(a.get("text",""))},
       "strip_diacritics":lambda a:{"text":strip_diacritics(a.get("text",""))},
       "arabic_ratio":lambda a:{"arabic_ratio":arabic_ratio(a.get("text",""))},
       "bidi_wrap":lambda a:{"text":bidi_wrap(a.get("text",""),a.get("direction","rtl"))},
       "convert_arabic_digits":lambda a:{"text":convert_arabic_digits(a.get("text",""))},
       "slugify_arabic":lambda a:{"slug":slugify_arabic(a.get("text",""))},
       "extract_amounts":lambda a:{"amounts":extract_amounts(a.get("text",""))},
       "msa_to_egyptian_hint":lambda a:msa_to_egyptian_hint(a.get("text","")),
       "number_to_egyptian_words":lambda a:{"words":number_to_egyptian_words(int(a.get("number",a.get("text","0"))))},
       "light_stem":lambda a:{"stem":light_stem(a.get("text",""))},
       "tokenize_arabic":lambda a:{"tokens":tokenize_arabic(a.get("text",""))},
       "parse_arabic_date":lambda a:{"iso_date":parse_arabic_date(a.get("text",""))},
       "extract_root":lambda a:extract_root(a.get("text","")),
       "conjugate_egyptian":lambda a:{"verb":a.get("verb",a.get("text","")),"person":a.get("person","ana"),"tense":a.get("tense","present"),"form":conjugate(a.get("verb",a.get("text","")),a.get("person","ana"),a.get("tense","present"))}}
def handle(req):
    method=req.get("method"); rid=req.get("id")
    if method=="tools/list":
        schemas={
         "conjugate_egyptian":{"type":"object","properties":{"verb":{"type":"string"},"person":{"type":"string","enum":["ana","enta","enti","howwa","heyya","ehna","ento","homma"]},"tense":{"type":"string","enum":["present","future","past","past_neg","present_neg","future_neg"]}},"required":["verb"]},
         "number_to_egyptian_words":{"type":"object","properties":{"number":{"type":"integer"}},"required":["number"]},
         "bidi_wrap":{"type":"object","properties":{"text":{"type":"string"},"direction":{"type":"string","enum":["rtl","ltr"]}},"required":["text"]}}
        default={"type":"object","properties":{"text":{"type":"string"}},"required":["text"]}
        return {"jsonrpc":"2.0","id":rid,"result":{"tools":[{"name":k,"description":k.replace("_"," "),"inputSchema":schemas.get(k,default)} for k in TOOLS]}}
    if method=="tools/call":
        p=req.get("params",{}); name=p.get("name")
        if name not in TOOLS: return {"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":"unknown tool"}}
        try:
            result=TOOLS[name](p.get("arguments",{}) or {})
        except Exception as e:
            return {"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":f"invalid arguments for {name}: {e}"}}
        return {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(result,ensure_ascii=False)}]}}
    if method=="initialize":
        return {"jsonrpc":"2.0","id":rid,"result":{"protocolVersion":"2024-11-05","serverInfo":{"name":"maharat-arabic","version":"3.1.0"},"capabilities":{"tools":{}}}}
    return {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":"method not found"}}
def main():
    for line in sys.stdin:
        if not line.strip(): continue
        try:
            req=json.loads(line)
        except Exception:
            print(json.dumps({"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"parse error"}},ensure_ascii=False),flush=True); continue
        try:
            resp=handle(req)
        except Exception as e:
            resp={"jsonrpc":"2.0","id":req.get("id"),"error":{"code":-32603,"message":str(e)}}
        print(json.dumps(resp,ensure_ascii=False),flush=True)
if __name__=="__main__": main()

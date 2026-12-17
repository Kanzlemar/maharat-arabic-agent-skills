"""Run the executable subset of arabic_evals.jsonl against maharat tools."""
import json, sys
sys.path.insert(0,"src")
from maharat import text as T
from maharat.verbs import conjugate
def check(r):
    task,inp,exp=r["task"],r["input"],r.get("expected")
    if task=="normalize": return T.normalize_arabic(inp)==exp
    if task=="dialect": return T.dialect_hint(inp)["dialect"]==exp
    if task=="digits": return T.convert_arabic_digits(inp)==exp
    if task=="number_words": return T.number_to_egyptian_words(inp)==exp
    if task=="parse_date": return T.parse_arabic_date(inp)==exp
    if task=="amounts": return len(T.extract_amounts(inp))==1
    if task=="stem": return T.light_stem(inp)==exp
    if task=="sentence": return T.msa_to_egyptian_hint(inp)["text"]==exp
    if task=="conjugate": return conjugate(*inp)==exp
    if task=="root": return T.extract_root(inp)["root"]==exp
    if task=="msa_to_egyptian": return r["expected_contains"] in T.msa_to_egyptian_hint(inp)["text"]
    if task=="handwriting": return T.contains_arabic(inp) and r["expected_contains"] in inp
    return None  # refusal etc: judged by humans/LLM, not code
rows=[json.loads(l) for l in open("evals/arabic_evals.jsonl",encoding="utf-8")]
scored=[(r,check(r)) for r in rows]; executable=[x for x in scored if x[1] is not None]
passed=sum(1 for _,ok in executable if ok)
for r,ok in executable:
    if not ok: print("FAIL",r["id"],r["task"],r["input"])
print(f"{passed}/{len(executable)} executable evals passed; {len(rows)-len(executable)} need human/LLM judging")
sys.exit(0 if passed==len(executable) else 1)

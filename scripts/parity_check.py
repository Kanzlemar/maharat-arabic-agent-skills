"""JS demo vs Python engine parity on sentence cases. Fails CI on divergence."""
import pathlib, re, subprocess, sys, json
sys.path.insert(0,"src")
from maharat.text import msa_to_egyptian_hint
CASES=["ماذا تريد أن تفعل؟","أريد أن آكل شيئا","يجب أن تدرس","هي تريد أن تذهب","لماذا لم تأت؟","لم نذهب","سوف يعمل غدا","الطعام لذيذ جدا","كيف حالك اليوم؟","لا أريد هذا"]
s=pathlib.Path("docs/index.html").read_text()
js=re.search(r"<script>(.*?)</script>",s,re.S).group(1)
pathlib.Path("/tmp/site.js").write_text(js)
node="const fs=require('fs');eval(fs.readFileSync('/tmp/site.js','utf8').replace(/document\\.getElementById\\('skills'\\)[^;]+;/,''));console.log(JSON.stringify(%s.map(toEgyptian)))"%json.dumps(CASES,ensure_ascii=False)
out=subprocess.check_output(["node","-e",node],text=True)
js_out=json.loads(out); py_out=[msa_to_egyptian_hint(c)["text"] for c in CASES]
bad=[(c,p,j) for c,p,j in zip(CASES,py_out,js_out) if p!=j]
for c,p,j in bad: print("DIVERGE",c,"python:",p,"js:",j)
sys.exit(1 if bad else 0)

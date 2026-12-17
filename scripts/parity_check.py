"""JS demo vs Python engine parity on sentence cases. Fails CI on divergence."""
import pathlib, re, subprocess, sys, json
sys.path.insert(0,"src")
from maharat.text import msa_to_egyptian_hint
CASES=["ماذا تريد أن تفعل؟","أريد أن آكل شيئا","يجب أن تدرس","هي تريد أن تذهب","لماذا لم تأت؟","لم نذهب","سوف يعمل غدا","الطعام لذيذ جدا","كيف حالك اليوم؟","لا أريد هذا","أريد الذهاب الآن","لم أذهب إلى المدرسة","لن أذهب غدا","هو لا يعمل اليوم","لا يمكنني الانتظار","سوف نذهب معا","سأذهب إلى البيت","لماذا لا تأتي","نعم، هذا صحيح","لا يوجد شيء هنا","أنا لا أعرف","هذه السيارة جميلة","أين ذهبت أمس","أريد شراء هاتف جديد","هي لا تحب القهوة","أين المنزل؟","هذا الكتاب مفيد جدا","هل تريد الشاي؟","أحتاج إلى مساعدة","ذهبت إلى السوق أمس","كم سعر هذا؟","أنا متعب جدا اليوم","تريد أن تلعب","أستطيع أن أفعل","لم تأكل","لم يكتب","سنتعلم غدا","سيكتب الدرس","أريد أن أذهب الآن لأنني لا أملك مالًا كافيًا، فهل يمكنك الانتظار قليلًا؟","هو يذهب إلى المدرسة","هو ذهب إلى المدرسة","هم ذهبوا إلى السوق","أنا أكتب الدرس","هو يشرب الماء","أنا أذهب إلى البيت","هي تذهب إلى المدرسة","نحن نذهب إلى المدرسة","هي ذهبت إلى المدرسة","هم يكتبون الدرس","لم يذهبوا","سوف يذهبون","يجب أن نذهب","نريد أن نلعب","هي تعمل اليوم","هو يحب هذا","هو يأكل الطعام","هي تأكل","لم آكل","أنا آكل الطعام","هو عمل أمس"]
s=pathlib.Path("docs/index.html").read_text()
js=re.search(r"<script>(.*?)</script>",s,re.S).group(1)
pathlib.Path("/tmp/site.js").write_text(js)
node="const fs=require('fs');eval(fs.readFileSync('/tmp/site.js','utf8').replace(/document\\.getElementById\\('skills'\\)[^;]+;/,''));console.log(JSON.stringify(%s.map(toEgyptian)))"%json.dumps(CASES,ensure_ascii=False)
out=subprocess.check_output(["node","-e",node],text=True)
js_out=json.loads(out); py_out=[msa_to_egyptian_hint(c)["text"] for c in CASES]
bad=[(c,p,j) for c,p,j in zip(CASES,py_out,js_out) if p!=j]
for c,p,j in bad: print("DIVERGE",c,"python:",p,"js:",j)
sys.exit(1 if bad else 0)

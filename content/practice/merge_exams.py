"""يضع امتحانات exams/{المادة}_{المستوى}_T{الفصل}.json (نموذج الامتحانات الموريتانية) في ملف التطبيق، دون مسّ السلاسل."""
import json, sys, os, re
subject, level = sys.argv[1], sys.argv[2]
p = f"../../app/src/teacher/assets/practice/{subject}_{level}.json"
d = json.load(open(p))
for b in d["exams"]:
    f = f"exams/{subject}_{level}_T{b['term']}.json"
    if not os.path.exists(f): continue
    items = json.load(open(f))
    assert len(items) == 20, (f, len(items))
    for it in items:
        assert set(it) == {"title", "text", "solution"}, f
        assert "[[" in it["text"], ("لا كلمة تحتها خط", f, it["title"])
        pts = [float(x) for x in re.findall(r"\((\d+(?:\.5)?)ن\)", it["text"])]
        assert abs(sum(pts) - 20) < 1e-9, ("مجموع النقاط", f, it["title"], sum(pts))
    b["items"] = items
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print(subject, level, [len(b["items"]) for b in d["exams"]])

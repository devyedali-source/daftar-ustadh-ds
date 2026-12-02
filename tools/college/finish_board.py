"""يكمل سبورة كل درس من دروس الإعدادية (ملفات الدروس *_1AS/2AS/3AS.json):
- وضعية الانطلاق في أول السبورة (من مقدمة الدرس) إن لم تكن.
- يبقي محتوى الدرس كما هو (نصوص الكتاب وجداوله ورسومه).
- يجعل في آخرها ثلاثة تطبيقات محلولة: تطبيقات الكتاب + تطبيقات إضافية من extra/<FILE>.py.
الاستعمال: python3 finish_board.py [FILE ...]  (بدون أسماء: كل ملفات الإعدادية)"""
import json, glob, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "../../app/src/teacher/assets/lessons/")
HEADS = {"ar": ("وضعية الانطلاق", "تطبيق", "الجواب: "), "fr": ("Situation de départ", "Application", "Solution : "),
         "en": ("Warm-up", "Practice", "Answer: ")}
OLD_APP = ("Exercice d’application", "تطبيق", "Practice", "Applications", "تطبيقات", "Application")


def lang_of(name, lesson):
    if name.startswith("ANG"):
        return "en"
    return "ar" if any("؀" <= c <= "ۿ" for c in lesson["title"] + lesson.get("intro", "")) else "fr"


def run(name):
    path = D + name + ".json"
    ex_p = os.path.join(HERE, "extra", name + ".py")
    EXTRA = {}
    if os.path.exists(ex_p):
        s = importlib.util.spec_from_file_location("e", ex_p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); EXTRA = m.EXTRA
    d = json.load(open(path, encoding="utf-8"))
    short = 0
    for l in d["lessons"]:
        H = HEADS[lang_of(name, l)]
        b = [s for s in l["board"] if not (s["h"].startswith(OLD_APP) and (s.get("auto") or s.get("app")))]
        if l.get("intro") and not any(s["h"] == H[0] for s in b):
            b.insert(0, {"h": H[0], "lines": [l["intro"]]})
        apps = [a for a in [l.get("application")] + list(l.get("applications") or []) if a and a.get("q")]
        apps += [{"q": q, "a": a} for q, a in EXTRA.get(l["title"], [])]
        seen, uniq = set(), []
        for a in apps:
            if a["q"] not in seen:
                seen.add(a["q"]); uniq.append(a)
        if len(uniq) < 3:
            short += 1
        for i, a in enumerate(uniq[:3], 1):
            b.append({"h": f"{H[1]} {i}", "lines": [a["q"]] + ([H[2] + a["a"]] if a.get("a") else []), "app": True})
        l["board"] = b
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, len(d["lessons"]), "دروس | أقل من 3 تطبيقات:", short)


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(os.path.basename(p)[:-5] for p in glob.glob(D + "*_[123]AS.json"))
    for n in names:
        run(n)

"""يكتب سبورة كاملة منظمة لكل درس من محتوى الكتاب نفسه (content/<BOOK>.py) في boards/<BOOK>.py:
وضعية الانطلاق ← الدرس (من الخلاصة إذا كانت سبورة الكتاب قليلة الأسطر) ← أقسام سبورة الكتاب بنصوصها وجداولها ورسومها
← أحفظ ← تطبيقات محلولة (تطبيقات الكتاب + تطبيقات إضافية مكتوبة في extra/<BOOK>.py حتى ثلاثة).
الاستعمال: python3 gen_board.py BOOK"""
import importlib.util, os, re, sys, pprint
HERE = os.path.dirname(os.path.abspath(__file__))
HEADS = {
    "ar": ("وضعية الانطلاق", "الدرس", "أحفظ", "تطبيق", "الجواب: ", "تنبيه: "),
    "fr": ("Situation de départ", "Le cours", "À retenir", "Application", "Solution : ", "Remarque : "),
    "en": ("Warm-up", "The lesson", "Key points", "Practice", "Answer: ", "Note: "),
}


def load(path, name):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def sentences(text):
    parts = re.split(r"(?<=[.!?؟])\s+(?=[A-ZÀ-ÖØ-Þ0-9«(؀-ۿ])", (text or "").strip())
    return [p.strip() for p in parts if p.strip()]


def clean(line, note):
    line = line.strip()
    m = re.match(r"^\((تصحيح|Correction|Remarque|Note)\s*:\s*(.*)\)$", line)
    if m:
        return None if "الملخص" in m.group(2) else note + m.group(2)
    if line.startswith(("–", "-")):
        line = line.lstrip("–- ").strip()
    return line


def main(book):
    m = load(os.path.join(HERE, "content", book + ".py"), "c")
    ex_p = os.path.join(HERE, "extra", book + ".py")
    EXTRA = load(ex_p, "e").EXTRA if os.path.exists(ex_p) else {}
    out = {}
    lang = "en" if book.startswith("ANG") else None
    for l in m.LESSONS:
        lg = lang or ("ar" if any("؀" <= c <= "ۿ" for c in l["title"]) else "fr")
        H = HEADS[lg]
        secs = []
        if l.get("intro"):
            secs.append({"h": H[0], "lines": [l["intro"]]})
        board = []
        for s in l.get("board", []):
            h = s["h"]
            if h.startswith(("(تصحيح", "(Correction", "(Note")):
                h = H[5].rstrip(": ").strip()
            d = {"h": h, "lines": [c for c in (clean(x, H[5]) for x in s.get("lines", []) if x.strip()) if c]}
            if s.get("fig"): d["fig"] = s["fig"]
            if s.get("table"): d["table"] = s["table"]
            if d["lines"] or d.get("fig") or d.get("table"):
                board.append(d)
        text_lines = sum(len(s["lines"]) for s in board)
        if text_lines < 8 and l.get("summary"):
            secs.append({"h": H[1], "lines": sentences(l["summary"])})
        secs += board
        if l.get("points"):
            secs.append({"h": H[2], "lines": [c for c in (clean(x, H[5]) for x in l["points"]) if c]})
        apps = [a for a in [l.get("application")] + list(l.get("applications") or []) if a and a.get("q")]
        apps += [{"q": q, "a": a} for q, a in EXTRA.get(l["title"], [])]
        seen, uniq = set(), []
        for a in apps:
            if a["q"] not in seen:
                seen.add(a["q"]); uniq.append(a)
        assert len(uniq) >= 2, f"{book}: أقل من تطبيقين في {l['title']}"
        for i, a in enumerate(uniq[:3], 1):
            secs.append({"h": f"{H[3]} {i}", "lines": [a["q"]] + ([H[4] + a["a"]] if a.get("a") else [])})
        out[l["title"]] = secs
    with open(os.path.join(HERE, "boards", book + ".py"), "w", encoding="utf-8") as fh:
        fh.write(f"# سبورة كاملة لكل درس — {book}: الدرس من صفحات الكتاب بنصوصه وجداوله ورسومه + تطبيقات محلولة\n")
        fh.write("BOARDS = " + pprint.pformat(out, width=200, sort_dicts=False) + "\n")
    print(book, len(out))


if __name__ == "__main__":
    for b in sys.argv[1:]:
        main(b)

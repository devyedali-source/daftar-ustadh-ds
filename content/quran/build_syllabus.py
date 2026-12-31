"""Prescribed Qur'an passages per level, extracted from the annual programmes (planning.json),
for the sheet editor's verse-insert window. Output: app/src/main/assets/doc/quran_syllabus.json
{level: [[sura, from, to], ...]} ; validated against doc/quran.txt ayah counts."""
import json, re, collections
A = 'app/src/main/assets/doc/'
names = [l.strip() for l in open(A + 'suras.txt', encoding='utf8') if l.strip()]
count = collections.Counter(int(l.split('|')[0]) for l in open(A + 'quran.txt', encoding='utf8') if '|' in l)
def norm(s): return re.sub('[\u064b-\u0652\u0670]', '', s).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').strip()
idx = {norm(n): i + 1 for i, n in enumerate(names)}
alias = {'المنافقون': 'المنافقون', 'محمد': 'محمد'}
def sura_no(n):
    n = norm(n)
    return idx.get(n) or idx.get(n.removeprefix('ال')) or idx.get('ال' + n)
plans = json.load(open('app/src/teacher/assets/planning/planning.json', encoding='utf8'))['plans']
N = r'(\d+)'
out = collections.defaultdict(set); unparsed = []
def add(lv, s, a, b):
    # خطأ مطبعي في البرنامج (مثل «ق من 30 إلى 60» والسورة 45 آية): إلى نهاية السورة
    if s and a <= count[s] < b:
        print('CLAMP', lv, names[s-1], a, b, '->', count[s]); b = count[s]
    if s and 1 <= a <= b <= count[s]: out[lv].add((s, a, b))
    else: unparsed.append((lv, s, a, b))
for subj in ('IR', 'LEG', 'PH', 'AR'):
    for lv, rows in plans.get(subj, {}).items():
        for r in rows:
            for t in r.get('i', []):
                t2 = t.replace('–', '-').replace('—', '-')
                m = re.search(r'سورة\s+([^\d:،(]+?)\s*(?::|\s(?:من|الآية|الآيات|الآيتان))', t2)
                if m:
                    s = sura_no(m.group(1).replace('من الآية', '').strip())
                    rest = t2[m.end(1):]
                    nums = [int(x) for x in re.findall(N, rest)]
                    if 'لنهاية' in rest and nums: add(lv, s, nums[0], count[s]); continue
                    if len(nums) >= 2: add(lv, s, nums[0], nums[1]); continue
                    if len(nums) == 1: add(lv, s, nums[0], nums[0]); continue
                for m in re.finditer(r'\(([^\d()]+?)\s+(\d+)(?:\s*-\s*(\d+))?(?:\s*و\s*(\d+))?\)', t2):
                    s = sura_no(m.group(1))
                    if not s: continue
                    a = int(m.group(2)); b = int(m.group(3) or a); add(lv, s, a, b)
                    if m.group(4): add(lv, s, int(m.group(4)), int(m.group(4)))
res = {lv: sorted(v) for lv, v in sorted(out.items())}
json.dump(res, open(A + 'quran_syllabus.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
for lv, v in res.items():
    print(lv, ' '.join(f'{names[s-1]}{a}-{b}' for s, a, b in v))
print('UNPARSED', unparsed)

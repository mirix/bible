# nt.py <Book> <chapter>: tools/load.py output for a New Testament chapter, with the Byzantine text
# shortened to the words that differ from SBLGNT (accents, punctuation, case and movable nu ignored).
import sys, re, subprocess, unicodedata, difflib
out = subprocess.run([sys.executable, 'tools/load.py', *sys.argv[1:3]], capture_output=True, text=True).stdout
parts = re.split(r'(?m)^(?=### )', out)
def words(t):
    r = []
    for w in t.split():
        k = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if c.isalpha()).replace('ς', 'σ')
        if k: r.append((re.sub(r'(?<=[ιε])ν$', '', k), re.sub(r'[⸀⸁⸂⸃⸄⸅¶.,;·]', '', w)))
    return r
def verses(p): return dict(re.findall(r'(?m)^(\d+:\d+\w?) (.*)$', p))
sbl = {}
for p in parts:
    h = p.split('\n', 1)[0]
    if re.search(r'### \d+_\w+\.md', h) and not sbl and 'ARMENIAN' not in h:
        sbl = verses(p); print(p.rstrip()); continue
    if sbl and re.search(r'### \d+_[A-Z0-9]+\.md', h):
        print('### Byzantine, only where it differs: [SBL -> Byz]')
        byz = verses(p)
        for v in list(dict.fromkeys(list(sbl) + list(byz))):
            if v not in byz: print(v, 'NOT IN BYZ'); continue
            if v not in sbl: print(v, 'ONLY BYZ:', byz[v]); continue
            a, b = words(sbl[v]), words(byz[v]); d = []
            for op, i, j, k, l in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], False).get_opcodes():
                if op != 'equal': d.append(f"[{' '.join(x[1] for x in a[i:j]) or '-'} -> {' '.join(x[1] for x in b[k:l]) or '-'}]")
            if d: print(v, ' '.join(d))
        continue
    print(p.rstrip())

#!/usr/bin/env python3
"""Compare the finished PDF and ePub with `scriptures/`, letter by letter and in order (signs, spaces and hyphens left out).
Run after build.py: ../.bible/bin/python tools/book/check.py"""
import re, sys, html, zipfile, subprocess, unicodedata
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, __file__.rsplit("/", 1)[0]); import build
PDF = sys.argv[1] if len(sys.argv) > 1 else f"{build.OUT}/The_Holy_Bible.pdf"
MM = 72 / 25.4
letters = lambda t: "".join(c for c in unicodedata.normalize("NFKD", t) if c.isalpha() and ord(c) < 0x2b0).lower()
bs = build.books(); src = []; labels = []
for b in bs:
    s = "".join(letters(h or "") + "".join(letters(t) for _, _, t in rows) for h, _, rows in b["ch"]); src.append(s)
    labels.append([l for _, _, rows in b["ch"] for k, l, _ in rows if k == "v"])

def compare(name, i, got, a=None):
    a = a or src[i]
    if a == got: return 0
    n = next((j for j, (x, y) in enumerate(zip(a, got)) if x != y), min(len(a), len(got)))
    print(f"{name} {bs[i]['id']}: differs at {n} of {len(a)}/{len(got)}\n   source {a[max(0, n-30):n+40]}\n   book   {got[max(0, n-30):n+40]}"); return 1

# ePub
z = zipfile.ZipFile(f"{build.OUT}/The_Holy_Bible.epub"); bad = 0
for i, b in enumerate(bs):
    x = z.read(f"OEBPS/b{b['id']}.xhtml").decode(); body = x[x.index("<body"):]
    v = re.findall(r'<span class="v">([^<]+)</span>', body); want = labels[i]
    hidden = len(want) - len(v); assert len(re.findall(r'<p id="v', body)) == len(want), b["id"]
    body = re.sub(r"<h1.*?</h1>|<span class=\"v\">.*?</span>|<p class=\"jump\">.*?</p>", "", body, flags=re.S)
    bad += compare("ePub", i, letters(html.unescape(re.sub(r"<[^>]+>", " ", body))))
print("ePub:", "every letter in place" if not bad else f"{bad} books differ", f"({sum(map(len, labels))} verses)")

# PDF: the two columns of each page, between header and foot
import pymupdf
d = pymupdf.open(PDF); toc = [(t, p) for l, t, p in d.get_toc() if l <= 2]
start = {}; j = 0
for i, b in enumerate(bs):
    while toc[j][0] != build.quotes(b["title"]): j += 1
    start[i] = toc[j][1]; j += 1
part = {p for l, t, p in d.get_toc() if l == 1}
last = [start[i + 1] - 1 if i + 1 < len(bs) else [p for t, p in toc if t == "Postface"][0] - 1 for i in range(len(bs))]
def one(i):
    out = []
    for p in sorted(set(range(start[i], last[i] + 1)) - part):
        left = 18 if p % 2 else 14; mid = left + 124 / 2; top = 18.2 + (28.2 if p == start[i] else 0)
        for x0, x1 in ((left - 2, mid), (mid, left + 126)):
            r = subprocess.run(["pdftotext", "-raw", "-r", "72", "-f", str(p), "-l", str(p), "-x", str(round(x0 * MM)), "-W", str(round((x1 - x0) * MM)), "-y", str(round(top * MM)),
                                "-H", str(round((221 - top) * MM)), PDF, "-"], capture_output=True, text=True).stdout
            out.append(r)
    return letters("".join(out))
with ThreadPoolExecutor(16) as ex: got = list(ex.map(one, range(len(bs))))
bad = 0
for i, g in enumerate(got):    # here the letters of labels such as 19a count too
    bad += compare("PDF", i, g, "".join(letters(h or "") + "".join(letters(l + t) for _, l, t in rows) for h, _, rows in bs[i]["ch"]))
print("PDF: ", "every letter in place" if not bad else f"{bad} books differ", f"({len(d)} pages)")
sys.exit(bool(bad))

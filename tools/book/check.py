#!/usr/bin/env python3
"""Compare the finished PDF and ePub with `scriptures/`, letter by letter and in order (signs, spaces and hyphens left out).
Run after build.py: python tools/book/check.py [--illustrated] [other.pdf]
In the illustrated edition the captions are first taken out (they are known by their type), and every picture is looked for."""
import re, sys, html, zipfile, subprocess, unicodedata
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, __file__.rsplit("/", 1)[0]); import build
ill = "--illustrated" in sys.argv; rest = [a for a in sys.argv[1:] if a[0] != "-"]; NAME = "The_Holy_Bible" + ("_Illustrated" if ill else "")
PDF = rest[0] if rest else f"{build.OUT}/{NAME}.pdf"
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
z = zipfile.ZipFile(f"{build.OUT}/{NAME}.epub"); bad = 0
for i, b in enumerate(bs):
    x = z.read(f"OEBPS/b{b['id']}.xhtml").decode(); body = x[x.index("<body"):]
    v = re.findall(r'<span class="v">([^<]+)</span>', body); want = labels[i]
    hidden = len(want) - len(v); assert len(re.findall(r'<p id="v', body)) == len(want), b["id"]
    body = re.sub(r"<h1.*?</h1>|<span class=\"v\">.*?</span>|<p class=\"jump\">.*?</p>|<figure.*?</figure>", "", body, flags=re.S)
    bad += compare("ePub", i, letters(html.unescape(re.sub(r"<[^>]+>", " ", body))))
print("ePub:", "every letter in place" if not bad else f"{bad} books differ", f"({sum(map(len, labels))} verses)")

if ill:
    import build as _b; want = [p["id"] for p in _b.pictures.load()]; allx = "".join(z.read(n).decode() for n in z.namelist() if n.endswith(".xhtml"))
    figs = re.findall(r'<figure class="\w+" id="pl(\w+)"><img src="pic/(\w+)\.jpg"', allx); links = re.findall(r'href="([\w]+\.xhtml)#pl(\w+)"', allx)
    good = sorted(a for a, b in figs if a == b) == sorted(want) and all(f'id="pl{i}"' in z.read("OEBPS/" + f).decode() for f, i in links) and len(links) == len(want) and all(f"OEBPS/pic/{i}.jpg" in z.namelist() for i in want)
    print("ePub pictures:", f"all {len(want)} once, all links good" if good else "MISTAKE"); bad_pic = not good

# PDF: the two columns of each page, between header and foot
import pymupdf
d = pymupdf.open(PDF); toc = [(t, p) for l, t, p in d.get_toc() if l <= 2]
if ill:   # take the captions out, in a copy
    n = 0; pics = 0
    for g in d.pages(0, [p for _, t, p in d.get_toc() if t == build.support.TITLE][0] - 1):   # not the QR codes of the last page
        info = [x for x in g.get_image_info() if x["width"] > 150 and abs(x["bbox"][2] - x["bbox"][0] - g.rect.width) > 5]; pics += len(info)
        if not info: continue
        hit = [s for b in g.get_text("dict", flags=0)["blocks"] for l in b.get("lines", []) for s in l["spans"] if "AlegreyaSans" in s["font"] or ("Cormorant" in s["font"] and "Italic" in s["font"])]
        for s in hit:
            x0, y0, x1, y1 = s["bbox"]; m = (y0 + y1) / 2; g.add_redact_annot((x0, m - 1, x1, m + 1), fill=False); n += 1
        g.apply_redactions(images=0, graphics=0)
    PDF = f"{build.WORK}/without_captions.pdf"; d.save(PDF); d = pymupdf.open(PDF)
    print("PDF pictures:", pics, "of", len(want), "| caption pieces taken out for the comparison:", n); bad_pic |= pics != len(want)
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
sys.exit(bool(bad) or ill and bad_pic)

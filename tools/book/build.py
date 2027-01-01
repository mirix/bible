#!/usr/bin/env python3
"""Make the book (PDF and ePub) out of `scriptures/`.

    python tools/book/build.py            both, into books/   
    python tools/book/build.py pdf        only the PDF        (epub: only the ePub, needs the cover of a PDF run)
    ... pdf --plain                                     white pages, no cover: for a printer who supplies cream paper
    ... pdf --only 01_Genesis,24_Psalms                 a proof with a few books (build/proof.pdf)
    ... --illustrated                                   the illustrated edition (with pdf, epub, --only as above); pictures: pictures.tsv, pictures.py

Needs a TeX Live with LuaLaTeX in ~/.local/texlive-bible (or in PATH), and the modules of requirements.txt.
Never edit the output: correct `translation/`, run tools/distil.py, then this.
"""
import re, glob, os, sys, subprocess, html, zipfile, shutil, uuid, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC, OUT, FONTS = f"{ROOT}/scriptures", f"{ROOT}/books", f"{HERE}/fonts"
WORK = f"{ROOT}/build"
sys.path.insert(0, os.path.dirname(HERE))
from books import BOOKS
import pictures, support

TITLE, SUB = "The Holy Bible", "The Pre-Imperial and Pre-Masoretic Armenian Bible"
EDITOR, MAIL = "Adalamar Maganmann Noviocomgabala", "Adalamar.Maganmann@proton.me"
AI = "Claude Opus 5.6, an artificial intelligence made by Anthropic"
PLACE, YEAR, DATE, MONTH = "Kaliningrad", "2027", "2027-01-01", "January 2027"
SOURCE = "Translated from the Classical Armenian of the edition of Yovhannes Zohrab, Venice, 1805"
LICENCE, LURL = "Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)", "https://creativecommons.org/licenses/by-sa/4.0/"
PARTS = {"OT": "The Old Testament", "NT": "The New Testament", "AP": "Appendix"}
UID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "The Holy Bible, Armenian, Kaliningrad 2027"))
IMPRINT = [  # (kind, text): the page behind the title page
    ("p", f"First edition, {MONTH}"),
    ("p", f"**Editor**\n{EDITOR}\n{MAIL}"),
    ("p", f"**Assistant editor, translator and layout designer**\n{AI}"),
    ("p", "**Source**\nAdapted from several sources, chiefly: Hovhannes Zohrabian (Yovhannes Zohrab), ed., *Astuatsashunch' matean hin ew nor ktakarants'* "
          "[Scriptures of the Old and New Testaments]. 4 vols. Venice: Press of San Lazzaro, 1805. Translated into English and modified for this edition. "
          "The full list of sources is in the Postface."),
    ("p", f"**Licence**\n© {YEAR} {EDITOR}. This book is distributed under the {LICENCE} licence. You may copy, share and adapt it, also commercially, "
          f"if you name the source, say what you changed, and distribute the result under the same or a compatible licence.\n{LURL}"),
    ("p", "**Type**\nThe Scriptures are set in EB Garamond, the titles in Cormorant, and the Postface in Alegreya Sans, all under the SIL Open Font License."),
    ("p", f"{PLACE}, {YEAR}")]

ILL = "Illustrated with miniatures from Armenian manuscripts"
ILL_IMPRINT = [("p", f"First illustrated edition, {MONTH}"), *IMPRINT[1:4],
    ("p", f"{IMPRINT[4][1]}\nThe licence is for the text and the design. The pictures are of old paintings; where each comes from, and on what terms, is said in the List of Illustrations."),
    ("p", "**Cover**\nSilver binding of the Gospels painted by Toros Roslin in 1262. Baltimore, Walters Art Museum, W.539. Photograph: Walters Art Museum"), *IMPRINT[5:]]
LIST_INTRO = ["The pictures are taken from Armenian manuscripts of the 6th to the 17th century. They were not made for this translation: each was painted for a Bible, a Gospel book, a hymnal or a service book, "
    "and is set here beside the passage it shows. They are cropped to the painting; photographs that were dark have been lightened evenly, and nothing in them has been redrawn.",
    "The paintings themselves are in the public domain. Most photographs come from Wikimedia Commons, where they are marked as public domain or released under CC0, as said with each. "
    "Those taken from L. A. Durnovo, *Armenian Miniatures* (New York: Abrams, 1961), are reproductions printed in a modern book, and the licence of this edition does not extend to them. "
    "Dates and painters are those given by the sources."]

# ---------------------------------------------------------------- the text
def quotes(t):
    t = re.sub(r'(^|[\s(\[—*])"', r"\1“", t).replace('"', "”")
    return t.replace("'", "’")

def load(path):
    """-> title, subtitle, [(heading, number, [(kind, label, text)])]"""
    title, chapters = "", []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        lines = block.split("\n"); b = "\n".join(x.strip() for x in lines)
        if b.startswith("# "): title = b[2:]; continue
        if b.startswith("## "):
            m = re.match(r"## (Chapter|Psalm) (\d+)$", b)
            chapters.append((None if m and m[1] == "Chapter" else b[3:], m[2] if m else None, [])); continue
        if not chapters: chapters.append((None, None, []))
        rows = chapters[-1][2]
        if b.startswith("### "): rows.append(("h", "", b[4:])); continue
        m = re.match(r"\*\*(\d+(?::\d+)?[a-z]?)\*\* +(.*)$", b, re.S)
        if m: rows.append(("v", m[1], m[2])); continue
        if m := re.match(r"\*\*([^*]+)\*\*$", b): rows.append(("h", "", m[1])); continue
        rows.append(("i" if re.match(r"\*[^*]+\*$", b) else "p", "", b))
    m = re.match(r"(.*?) \((.*)\)$", title)
    return (m[1], m[2], chapters) if m else (title, "", chapters)

def books(only=None):
    keys = [k for k in BOOKS if k != "Euthalius"]; out = []
    files = sorted(glob.glob(f"{SRC}/[0-9][0-9]_*.md")); assert len(files) == len(keys) == 79
    for f, k in zip(files, keys):
        stem = os.path.basename(f)[:-3]; assert stem[3:] == k, stem
        if only and stem not in only: continue
        t, s, ch = load(f); out.append(dict(id=stem, part=BOOKS[k]["out"][:2], title=t, sub=s, ch=ch))
    return out

def postface():
    """-> [(kind, text)], kind = h1 h2 p ul ol"""
    out = []
    for b in re.split(r"\n\s*\n", open(f"{SRC}/Postface.md", encoding="utf-8").read().strip()):
        if m := re.match(r"(#+) (.*)", b): out.append((f"h{len(m[1])}", m[2]))
        elif b.startswith("- "): out.append(("ul", [x.strip() for x in re.split(r"\n?^- ", b, flags=re.M) if x.strip()]))
        elif re.match(r"\d+\. ", b): out.append(("ol", [x.strip() for x in re.split(r"\n?^\d+\. ", b, flags=re.M) if x.strip()]))
        else: out.append(("p", b))
    return out

# ---------------------------------------------------------------- PDF
def tex(t):
    t = quotes(t)
    t = re.sub(r"([#$%&_{}])", r"\\\1", t).replace("^", r"\^{}").replace("~", r"\~{}")
    t = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", t, flags=re.S); t = re.sub(r"\*(.+?)\*", r"\\textit{\1}", t, flags=re.S)
    return t.replace("...", "…").replace("\n", "\\NL ")

MM = 72.27 / 25.4; LEAD, COL = 11.6, 58.4   # column width in mm
def box(p):
    """-> width and height in mm, and for a picture in the column its height in lines with the caption"""
    a = p["size"][1] / p["size"][0]; W, H = {"col": (COL, 84), "small": (38, 46)}.get(p["kind"], (123, 184))
    w = min(W, H / a)
    if p["kind"] == "small": w = min(w, p["size"][0] * 25.4 / 180)   # the tiny figures of the margins: small rather than blurred
    h = w * a
    return f"{w:.2f}mm", f"{h:.2f}mm", -int(-(h * MM + 24.5) // LEAD) + 0
def tex_plate(p, cmd="Plate"): w, h, _ = box(p); return f"\\{cmd}{{{p['id']}}}{{{w}}}{{{h}}}{{{tex(p['title'])}}}{{{tex(p['by'])}}}"
def tex_pic(p): w, h, n = box(p); return f"\\Pic{{{p['id']}}}{{{n}}}{{{w}}}{{{h}}}{{{tex(p['title'])}}}{{{tex(p['by'])}}}"

def target(b, p):
    """the rows of a book are numbered through; a picture stands before the row after its verse"""
    n = 0; num, _, lab = p["place"].partition(":")
    for head, c, rows in b["ch"]:
        for k, l, _ in rows:
            n += 1
            if k == "v" and (l == lab and (c or "1") == num or l == p["place"]): return n
    raise SystemExit(f"{p['id']}: no verse {b['id']} {p['place']}")

def allowed(b):
    """-> the row numbers before which a picture may stand: not under a heading, nor beside a large chapter number"""
    ok, n = [], 0
    for head, c, rows in b["ch"]:
        for i, (k, l, t) in enumerate(rows):
            if i and rows[i - 1][0] in "vp" and not (i == 1 and len(rows[0][2]) < 140): ok.append(n)
            elif i == 0 and n: ok.append(n)
            n += 1
    return ok + [n]

def place(b, P):
    """Find for every picture in the columns the place nearest to its verse where it leaves no hole at the foot of a column.
    The book is set again and again with empty boxes and the first picture that stands badly is moved."""
    import json, hashlib
    P = [p for p in P if p["kind"] in ("col", "small")]
    if not P: return {}
    key = hashlib.sha1((repr(b) + repr([(p["id"], p["place"], box(p)) for p in P]) + open(f"{HERE}/bible.tex").read()).encode()).hexdigest(); cache = f"{WORK}/place_{b['id']}.json"
    if os.path.exists(cache):
        c = json.load(open(cache))
        if c["key"] == key: return c["at"]
    at = {p["id"]: target(b, p) for p in P}; want = dict(at); ok = allowed(b); H = {p["id"]: box(p)[2] for p in P}; tried = {p["id"]: [] for p in P}; fixed = {}
    for p in P: at[p["id"]] = min(ok, key=lambda r: (abs(r - at[p["id"]]), r))
    vrow = [n for n, k in enumerate(k for _, _, rows in b["ch"] for k, _, _ in rows) if k == "v"]
    base = lambda y: round((234 * MM - 20 * MM - 9) - y / 65536, 2)   # pt under the first line of a page
    for turn in range(60):
        job = f"place_{b['id']}"; write_tex(job, tex_book(b, at, P), solve=True); run_tex(job)
        ev = []; s = e = 0
        for l in open(f"{WORK}/{job}.places"):
            k, pg, x, y = l.split(); pg = int(pg); x = int(x) / 65536 / MM; left = 18 if pg % 2 else 14
            ev.append((k, pg * 2 + (x > left + 61.8), round(base(int(y)) / LEAD)))
        # events come in the order of the page: bring them into the order of the text
        S = [(c, l) for k, c, l in ev if k == "S"]; E = [(c, l) for k, c, l in ev if k == "E"]; assert len(S) == len(E) == len(vrow), (len(S), len(E), len(vrow))
        start, end = dict(zip(vrow, S)), dict(zip(vrow, E)); pos = {k[1:]: (c, l) for k, c, l in ev if k[0] == "P"}
        bad = None
        for p in P:
            i = p["id"]
            if i in fixed: continue
            prev = [r for r in vrow if r < at[i]]
            gap = 49 - end[prev[-1]][1] if prev and pos[i][0] > end[prev[-1]][0] else 0
            tried[i].append((gap, abs(at[i] - want[i]), at[i]))
            if gap <= 1: fixed[i] = at[i]; continue
            if len(tried[i]) > 6: at[i] = fixed[i] = min(tried[i])[2]; bad = p; break
            lines = lambda r: (end[r][1] - start[r][1] + 1 if end[r][0] == start[r][0] else 50 - start[r][1] + end[r][1] + 1) if r in end else 2
            seen = {t[2] for t in tried[i]}; fw = bw = None; n, r = 0, at[i]
            while r in end or r in range(vrow[-1] + 1):
                n += lines(r); r += 1
                if n > gap + 1 and r in ok and r not in seen: fw = (n, r); break
            n, r = 0, at[i]
            while r > 0:
                r -= 1; n += lines(r)
                if gap + n >= H[i] and r in ok and r not in seen: bw = (n, r); break
            c = [x for x in (fw, bw) if x]
            if not c: fixed[i] = at[i]; continue
            at[i] = min(c)[1]; bad = p; break
        if not bad: break
    print(f"  {b['id']}: {len(P)} pictures, {turn + 1} runs, holes left:", [(i, min(t)[0]) for i, t in tried.items() if t and min(t)[0] > 1] or "none", "| moved by rows:", [at[i] - want[i] for i in at], flush=True)
    json.dump(dict(key=key, at=at), open(cache, "w")); return at

def tex_book(b, at=None, P=()):
    L = [f"\\Book{{{tex(b['title'])}}}{{{tex(b['sub'])}}}{{{b['id']}}}"]; single = len(b["ch"]) == 1; here = {}; row = 0
    for p in P:
        if p["kind"] == "plate": here.setdefault(target(b, p), []).append(tex_plate(p))
        elif p["kind"] in ("col", "small"): here.setdefault(at[p["id"]], []).append(tex_pic(p))
    op = [tex_plate(p, "PlatePage") for p in P if p["kind"] == "open"]
    if at is None or op and not SOLVING: L.insert(0, f"\\Spread{{{op[0]}}}{{{op[1]}}}" if len(op) == 2 else "".join(op))
    for n, (head, num, rows) in enumerate(b["ch"]):
        if row: L += here.get(row, [])
        first = rows[0]; cid = f"{b['id']}.{n}"; drop = None
        if not single:
            name = head or f"Chapter {num}"
            L.append(f"\\Mark{{{cid}}}{{{tex(name)}}}")
            if head: L.append(f"\\Psalm{{{tex(head)}}}")
            elif first[0] == "v": drop = num
            else: L.append(f"\\Num{{{num}}}")
        for i, (k, lab, t) in enumerate(rows):
            if i: L += here.get(row, [])
            row += 1
            ref = "" if k != "v" else ("Psalm" if head and head[:5] == "Psalm" else tex(b["title"])) + " " + (lab if single or ":" in lab or not num else f"{num}:{lab}")
            t = tex(t)
            if k == "v" and drop: L.append(f"\\D{{{drop}}}{{{ref}}}{{{'' if lab == '1' else lab}}}{{{t}}}"); drop = None
            elif k == "v": L.append(f"\\V{{{ref}}}{{{lab}}}{{{t}}}")
            else: L.append({"h": "\\H", "i": "\\I", "p": "\\P"}[k] + f"{{{t}}}")
    return "\n".join(L + here.get(row, []) + ["\\EndBook", ""])

def texture(path, size, base, amp, seed, edge):
    """A sheet with faint fibres and slightly darker edges (paper), or grain (leather)."""
    import numpy as np
    from PIL import Image, ImageFilter
    w, h = size; r = np.random.default_rng(seed)
    def noise(blur, wx=1):
        a = Image.fromarray((r.random((h, w // wx)) * 255).astype("uint8")).resize((w, h)).filter(ImageFilter.GaussianBlur(blur))
        a = np.asarray(a, float); return (a - a.mean()) / (a.std() + 1e-6)
    n = noise(60) * .5 + noise(14) * .25 + noise(1.2, 3) * .25
    y, x = np.mgrid[0:h, 0:w]; d = np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) / w
    v = 1 + n * amp - edge * np.exp(-d / .05)
    Image.fromarray(np.clip(np.array(base)[None, None] * v[..., None], 0, 255).astype("uint8")).save(path, quality=82)

def find_tex():
    local = glob.glob(os.path.expanduser("~/.local/texlive-bible/bin/*/lualatex"))
    return local[0] if local else shutil.which("lualatex") or sys.exit("LuaLaTeX not found")

SOLVING = False
# LuaTeX remembers fonts by their full path and fails when the project folder has been moved: so its cache lies in build/, one for each place
CACHE = f"{WORK}/texcache_" + uuid.uuid5(uuid.NAMESPACE_URL, ROOT).hex[:8]
ENV = {**os.environ, "TEXMFCACHE": CACHE, "TEXMFVAR": CACHE}
def warm():
    """fill the cache once, before many runs start side by side"""
    if os.path.exists(f"{CACHE}/ready"): return
    os.makedirs(CACHE, exist_ok=True); write_tex("warm", "x \\textit{x} \\textbf{x}", solve=True); run_tex("warm"); open(f"{CACHE}/ready", "w").close()

def run_tex(job, runs=1):
    for run in range(runs):
        old = open(f"{WORK}/{job}.aux").read() if os.path.exists(f"{WORK}/{job}.aux") else ""
        r = subprocess.run([find_tex(), "-interaction=nonstopmode", "-halt-on-error", f"{job}.tex"], cwd=WORK, env=ENV, capture_output=True, text=True, errors="replace")
        if r.returncode:
            if os.path.exists(f"{WORK}/{job}.aux"): os.remove(f"{WORK}/{job}.aux")   # a run that was interrupted leaves half a file, which would stop every later run
            sys.exit(r.stdout[-2500:])
        if open(f"{WORK}/{job}.aux").read() == old: break
    return run + 1

def write_tex(job, body, toc="", post="", imprint=IMPRINT, plain=False, solve=False, ill=False, **more):
    imp = "\n\n".join(re.sub(r"(https?://[^\s\\]+)", r"\\url{\1}", tex(t)) for _, t in imprint); flag = lambda n, x: f"\\{n}true" if x else f"\\{n}false"
    defs = dict(TITLE=TITLE, SUB=SUB, EDITOR=EDITOR, SOURCE=SOURCE, PLACE=PLACE, YEAR=YEAR, LURL=LURL, FONTS=FONTS + "/", DATE=DATE, PLAIN=flag("plain", plain or solve), ILL=flag("ill", ill or solve),
                SOLVE=flag("solve", solve), IMPRINT=imp, TOC=toc, BODY=body, POSTFACE=post, EDITION="", COVER="", FRONTIS="\\thispagestyle{empty}\\null\\clearpage", ILLLINE="", GAP="17", LIST="", SUPPORT="")
    if ill: defs.update(EDITION=": Illustrated Edition", GAP="12", ILLLINE="\\vskip9mm{\\fontsize{14}{18}\\selectfont\\itshape Illustrated with miniatures\\\\from Armenian manuscripts\\par}",
        COVER="\\begingroup\\color{gold}\\null\\vfill\\noindent\\hskip-2mm\\makebox[\\textwidth][c]{\\Disp\\bfseries\\addfontfeatures{LetterSpace=12}\\fontsize{28}{30}\\selectfont THE HOLY BIBLE}\\vspace*{-4mm}\\par\\endgroup")
    defs.update(more); t = open(f"{HERE}/bible.tex", encoding="utf-8").read()
    t = re.sub(r"@@(\w+)@@", lambda m: defs[m[1]], t); open(f"{WORK}/{job}.tex", "w", encoding="utf-8").write(t)

def binding():
    """The cover of the illustrated edition: the silver binding of W.539 on its own dark ground, drawn out downwards to make room for the title."""
    from PIL import Image, ImageFilter
    im = Image.open(f"{pictures.SRC}/{pictures.COVER}").convert("RGB"); w = im.width; H = round(w * 234 / 156); up = round(w * .022); im = im.crop((0, up, w, im.height))
    im = im.point([min(255, round(i * 1.15)) for i in range(256)] * 3)
    c = Image.new("RGB", (w, H), (17, 6, 10)); m = Image.new("L", im.size, 255); m.paste(0, (0, im.height - 24, w, im.height)); m = m.filter(ImageFilter.GaussianBlur(10)); c.paste(im, (0, 0), m)
    c.save(f"{WORK}/binding.jpg", quality=90)

def pdf(only=None, plain=False, ill=False):
    os.makedirs(WORK, exist_ok=True)
    job = "proof" if only else "print" if plain else "bible"; bs = books(only)
    if not plain:
        texture(f"{WORK}/paper.jpg", (920, 1380), (249, 243, 229), .006, 7, .035)
        texture(f"{WORK}/leather.jpg", (1240, 1860), (74, 24, 24), .07, 3, .35)
    warm()
    L, toc, part, P, at = [], [], None, {}, {}
    if ill:
        global SOLVING
        job = "proof_illustrated" if only else "illustrated"; binding()
        for p in pictures.prepare(f"{WORK}/pic"): P.setdefault(p["book"], []).append(p)
        from concurrent.futures import ThreadPoolExecutor
        SOLVING = True; todo = [b for b in bs if b["id"] in P]
        with ThreadPoolExecutor(14) as ex: at = dict(zip([b["id"] for b in todo], ex.map(lambda b: place(b, P[b["id"]]), todo)))
        SOLVING = False
    for b in bs:
        if b["part"] != part:
            if part: toc.append("\\end{multicols}")
            part = b["part"]; L.append("\\renewcommand\\PartPic{" + "".join(tex_plate(p, "PlateBox") for p in P.get(part, [])) + "}" + f"\\Part{{{PARTS[part]}}}{{{part}}}"); toc.append(f"\\TocPart{{{PARTS[part]}}}{{{part}}}\\begin{{multicols}}{{2}}")
        L.append(tex_book(b, at.get(b["id"], {}), P.get(b["id"], [])) if ill else tex_book(b, {})); s = f"~\\textit{{({tex(b['sub'])})}}" if b["sub"] else ""
        toc.append(f"\\TocLine{{{tex(b['title'])}{s}}}{{{b['id']}}}")
    toc.append("\\end{multicols}\\TocLast{Postface}{postface}" + ("\\vskip-7mm\\TocLast{List of Illustrations}{illustrations}" if ill else "") + f"\\vskip-7mm\\TocLast{{{support.TITLE}}}{{support}}")
    pics, P = P, []
    for k, t in postface():
        if k == "h1": P.append(f"\\PostTitle{{{tex(t)}}}")
        elif k == "h2": P.append(f"\\PostHead{{{tex(t)}}}")
        elif k == "p" and re.match(r"\*\*[^*]+\*\*$", t): P.append(f"\\PostSub{{{tex(t[2:-2])}}}")
        elif k == "p": P.append(tex(t) + "\\par")
        else: e = {"ul": "itemize", "ol": "enumerate"}[k]; P.append(f"\\begin{{{e}}}\n" + "\n".join("\\item " + tex(x) for x in t) + f"\n\\end{{{e}}}")
    more = {}
    if ill:
        names = {b["id"]: b["title"] for b in bs}; Q = [f"\\ListHead{{List of Illustrations}}{{{tex(LIST_INTRO[0])}}}{{{tex(LIST_INTRO[1])}}}\\begin{{multicols}}{{2}}\\raggedcolumns"]; last = None
        for p in sum(([*pics.get("-", []), *pics.get("OT", [])], *[pics.get(b["id"], []) for b in bs]), []) if only else pictures.load():
            if only and p["book"] not in names and p["book"] != "-": continue
            g = {"-": "Frontispiece", **PARTS}.get(p["book"]) or names[p["book"]]
            if g != last: Q.append(f"\\ListBook{{{tex(g)}}}"); last = g
            Q.append(f"\\ListItem{{{p['id']}}}{{{tex(p['title'])}}}{{{tex(pictures.credit(p))}}}")
        more = dict(imprint=ILL_IMPRINT, LIST="\n".join(Q + ["\\end{multicols}"]), FRONTIS=tex_plate(pics["-"][0], "PlatePage"))
    support.check(); u = lambda a: a.replace("#", "\\#").replace("_", "\\_"); S = support
    for w in S.WAYS: shutil.copy(f"{S.QR}/{w[0]}.png", f"{WORK}/qr_{w[0]}.png")
    files = "\\par\n".join(f"\\textit{{{t}}}: " + " · ".join(f"\\href{{{u(S.raw(n, e))}}}{{\\Lk{{{w}}}}}" for e, w in (("pdf", "PDF"), ("epub", "ePub"))) for t, n in S.FILES)
    ways = "\n".join(f"\\Way{{qr_{f}.png}}{{{n}}}{{{net}}}{{" + (f"\\href{{{u(a)}}}{{{u(a[8:])}}}" if f == "card" else a) + "}" for f, n, net, a in S.WAYS)
    more["SUPPORT"] = (f"\\SupportPage{{{S.TITLE}}}{{{S.FREE}\\par {files}\\par \\href{{{S.REPO}}}{{\\Lk{{{S.REPO[8:]}}}}}}}"
                       f"{{{S.SUGGEST} \\href{{mailto:{MAIL}}}{{\\Lk{{{MAIL}}}}}.}}{{{S.DONATE}}}{{{ways}}}{{{S.NETWORK}}}").replace("Issues tab", f"\\href{{{S.ISSUES}}}{{\\Lk{{Issues}}}} tab")
    write_tex(job, "\n".join(L), "\n".join(toc), "\n".join(P), plain=plain, ill=ill, **more)
    run = run_tex(job, 4) - 1
    log = open(f"{WORK}/{job}.log", errors="replace").read()
    print(re.findall(r"Output written.*?\)", log, re.S)[-1].replace("\n", ""), "| overfull:", log.count("Overfull \\hbox"), "| missing glyphs:", len(re.findall("Missing character", log)), "| runs:", run + 1)
    if not only: shutil.copy(f"{WORK}/{job}.pdf", f"{OUT}/The_Holy_Bible{'_Illustrated' if ill else ''}{'_for_print' if plain else ''}.pdf")
    if job in ("bible", "illustrated"):
        cov = f"{WORK}/cover{'_illustrated' if ill else ''}"
        subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", "1", "-l", "1", "-scale-to-x", "1600", "-scale-to-y", "2400", f"{WORK}/{job}.pdf", cov], check=True)
        from PIL import Image
        Image.open(cov + ".png").convert("RGB").save(cov + ".jpg", quality=88)

# ---------------------------------------------------------------- ePub
def xh(t):
    t = html.escape(quotes(t), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t, flags=re.S); t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t, flags=re.S)
    t = re.sub(r"(https?://[^\s<]+)", r'<a href="\1">\1</a>', t)
    return t.replace("...", "…").replace("\n", "<br/>")

def page(title, body, kind="bodymatter", cls=""):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">\n'
            f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body epub:type="{kind}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>\n{body}\n</body></html>\n')

def fig(p, kind=None):
    k = kind or {"col": "col", "small": "small"}.get(p["kind"], "plate")
    return (f'<figure class="{k}" id="pl{p["id"]}"><img src="pic/{p["id"]}.jpg" alt="{html.escape(quotes("Miniature: " + p["title"]))}"/>'
            f'<figcaption>{xh(p["title"])}<br/><span class="by">{xh(p["by"])}</span></figcaption></figure>')

def epub_book(b, P=()):
    single = len(b["ch"]) == 1; ids = set(); here = {}; row = 0
    for p in P:
        if p["kind"] != "open": here.setdefault(target(b, p), []).append(fig(p))
    L = ['<section epub:type="chapter">', *[fig(p) for p in P if p['kind'] == 'open'], f'<h1 id="top">{xh(b["title"])}' + (f'<br/><span class="sub">{xh(b["sub"])}</span>' if b["sub"] else "") + "</h1>"]
    if not single:
        L.append('<p class="jump">' + " ".join(f'<a href="#c{n}">{num or xh(h)}</a>' for n, (h, num, _) in enumerate(b["ch"])) + "</p>")
    for n, (head, num, rows) in enumerate(b["ch"]):
        if not single: L.append(f'<h2 id="c{n}" class="{"psalm" if head else "num"}">{xh(head) if head else num}</h2>')
        for k, lab, t in rows:
            L += here.pop(row, []); row += 1
            if k == "h": L.append(f"<h3>{xh(t)}</h3>"); continue
            if k != "v": L.append(f'<p class="{"it" if k == "i" else "p"}">{xh(t)}</p>'); continue
            v = f'v{num or n + 1}.{lab.replace(":", ".")}'
            while v in ids: v += "x"
            ids.add(v)
            L.append(f'<p id="{v}"><span class="v">{lab}</span>\u00a0' + xh(t) + "</p>")
        L += here.pop(row, [])
    return "\n".join(L + ["</section>"])

def epub(ill=False):
    bs = books(); F = {}; os.makedirs(WORK, exist_ok=True); pics = {}; title = TITLE + (": Illustrated Edition" if ill else ""); cover = f"{WORK}/cover{'_illustrated' if ill else ''}.jpg"
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "The Holy Bible, Armenian, Kaliningrad 2027, illustrated")) if ill else UID
    if ill:
        for p in pictures.prepare(f"{WORK}/pic"): pics.setdefault(p["book"], []).append(p)
    F["style.css"] = open(f"{HERE}/epub.css", encoding="utf-8").read()
    F["cover.xhtml"] = page(TITLE, f'<div class="cover"><img src="cover.jpg" alt="{TITLE}"/></div>', "cover", "coverpage")
    F["title.xhtml"] = page(TITLE, f'<section epub:type="titlepage" class="title"><h1>{TITLE}</h1><p class="subt">{SUB}</p><p class="src">{SOURCE}</p>' + (f'<p class="subt">{ILL}</p>' if ill else "") +
                            f'<p class="ed">Edited by<br/><b>{EDITOR}</b></p><p class="pl">{PLACE}<br/>{YEAR}</p></section>', "frontmatter")
    F["imprint.xhtml"] = page("Imprint", '<section epub:type="copyright-page" class="imprint">' + "".join(f"<p>{xh(t)}</p>" for _, t in (ILL_IMPRINT if ill else IMPRINT)) + "</section>", "frontmatter")
    order = ["cover", "title", "imprint", "nav"]
    if ill: F["frontis.xhtml"] = page("Frontispiece", fig(pics["-"][0]), "frontmatter"); order.insert(1, "frontis")
    nav, ncx, part = [], [], None; n = 0
    def np(label, src, kids=""):
        nonlocal n; n += 1; i = n
        return f'<navPoint id="n{i}" playOrder="@@"><navLabel><text>{html.escape(quotes(label))}</text></navLabel><content src="{src}"/>{kids}</navPoint>'
    def close():
        if part: nav.append("</ol></li>"); ncx.append("</navPoint>")
    for b in bs:
        if b["part"] != part:
            close(); part = b["part"]; f = f"part_{part}"; order.append(f)
            F[f + ".xhtml"] = page(PARTS[part], f'<section epub:type="part" class="part"><h1>{PARTS[part]}</h1></section>' + "".join(fig(p) for p in pics.get(part, [])))
            nav.append(f'<li class="pt"><a href="{f}.xhtml">{PARTS[part]}</a><ol>'); ncx.append(np(PARTS[part], f + ".xhtml").removesuffix("</navPoint>"))
        f = "b" + b["id"]; order.append(f); F[f + ".xhtml"] = page(quotes(b["title"]), epub_book(b, pics.get(b["id"], [])))
        full = b["title"] + (f" ({b['sub']})" if b["sub"] else "")
        nav.append(f'<li><a href="{f}.xhtml">{xh(full)}</a></li>')
        kids = "" if len(b["ch"]) == 1 else "".join(np(h or f"Chapter {c}", f"{f}.xhtml#c{i}") for i, (h, c, _) in enumerate(b["ch"]))
        ncx.append(np(full, f + ".xhtml", kids))
    close(); nav.append('<li class="pt"><a href="postface.xhtml">Postface</a></li>'); ncx.append(np("Postface", "postface.xhtml")); order.append("postface")
    P = []
    for k, t in postface():
        if k in ("h1", "h2"): P.append(f"<{k}>{xh(t)}</{k}>")
        elif k == "p": P.append(f"<h3>{xh(t[2:-2])}</h3>" if re.match(r"\*\*[^*]+\*\*$", t) else f"<p>{xh(t)}</p>")
        else: P.append(f"<{k}>" + "".join(f"<li>{xh(x)}</li>" for x in t) + f"</{k}>")
    F["postface.xhtml"] = page("Postface", '<section epub:type="afterword">' + "\n".join(P) + "</section>", "backmatter", "postface")
    if ill:
        Q, last = ["<h1>List of Illustrations</h1>", *[f"<p>{xh(t)}</p>" for t in LIST_INTRO]], None; names = {b["id"]: b["title"] for b in bs}
        for p in pictures.load():
            g = {"-": "Frontispiece", **PARTS}.get(p["book"]) or names[p["book"]]; f = {"-": "frontis"}.get(p["book"]) or ("part_" if p["book"] in PARTS else "b") + p["book"]
            if g != last: Q.append(f"<h2>{xh(g)}</h2>"); last = g
            Q.append(f'<p><a href="{f}.xhtml#pl{p["id"]}"><i>{xh(p["title"])}</i></a><br/>{xh(pictures.credit(p))}</p>')
        F["illustrations.xhtml"] = page("List of Illustrations", '<section epub:type="loi">' + "\n".join(Q) + "</section>", "backmatter", "postface loi")
        order.append("illustrations"); nav.append('<li class="pt"><a href="illustrations.xhtml">List of Illustrations</a></li>'); ncx.append(np("List of Illustrations", "illustrations.xhtml"))
    S = support; S.check(); lk = lambda a, t: f'<a class="lk" href="{html.escape(a)}">{t}</a>'
    F["support.xhtml"] = page(S.TITLE, f'<section class="support"><h1>{S.TITLE}</h1><p>{S.FREE}</p>' + "".join(f'<p class="c"><i>{t}</i>: {lk(S.raw(x, "pdf"), "PDF")} · {lk(S.raw(x, "epub"), "ePub")}</p>' for t, x in S.FILES) +
        f'<p class="c">{lk(S.REPO, S.REPO[8:])}</p><h2>Suggestions</h2><p>{S.SUGGEST.replace("Issues", lk(S.ISSUES, "Issues"))} {lk("mailto:" + MAIL, MAIL)}.</p><h2>Donations</h2><p>{S.DONATE}</p>' +
        "".join(f'<div class="way"><p class="c"><b>{t}</b><br/>{net}</p><p class="c"><img src="qr/{f}.png" alt="QR code: {t}"/></p><p class="c ad">{lk(a, a[8:]) if f == "card" else a}</p></div>' for f, t, net, a in S.WAYS) +
        f"<p>{S.NETWORK}</p></section>", "backmatter", "postface")
    order.append("support"); nav.append(f'<li class="pt"><a href="support.xhtml">{S.TITLE}</a></li>'); ncx.append(np(S.TITLE, "support.xhtml"))
    F["nav.xhtml"] = page("Contents", '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "\n".join(nav) + '</ol></nav>\n<nav epub:type="landmarks" hidden="hidden"><ol>'
                          '<li><a epub:type="cover" href="cover.xhtml">Cover</a></li><li><a epub:type="toc" href="nav.xhtml">Contents</a></li>'
                          f'<li><a epub:type="bodymatter" href="part_{bs[0]["part"]}.xhtml">Start</a></li></ol></nav>', "frontmatter")
    c = iter(range(1, n + 1)); body = re.sub("@@", lambda m: str(next(c)), "\n".join(ncx))
    F["toc.ncx"] = (f'<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/></head>'
                    f"<docTitle><text>{title}</text></docTitle><navMap>{body}</navMap></ncx>")
    fonts = [x for x in sorted(os.listdir(FONTS)) if x.endswith(".ttf")]
    used = "".join(map(chr, range(32, 0x250))) + "ʻʼḀ" + "".join(sorted(set("".join(F.values()))))
    data = {"cover.jpg": open(cover, "rb").read()}
    for p in sum(pics.values(), []): data[f"pic/{p['id']}.jpg"] = open(f"{WORK}/pic/{p['id']}_e.jpg", "rb").read()
    for w in support.WAYS: data[f"qr/{w[0]}.png"] = open(f"{support.QR}/{w[0]}.png", "rb").read()
    for x in fonts:   # only the letters the book needs
        o = f"{WORK}/{x[:-4]}.woff2"
        subprocess.run([os.path.dirname(sys.executable) + "/pyftsubset", f"{FONTS}/{x}", f"--text={used}", "--layout-features=*", "--flavor=woff2", f"--output-file={o}"], check=True)
        data[f"fonts/{x[:-4]}.woff2"] = open(o, "rb").read()
    man = "".join(f'<item id="{f}" href="{f}.xhtml" media-type="application/xhtml+xml"{" properties=" + chr(34) + "nav" + chr(34) if f == "nav" else ""}/>' for f in order)
    man += "".join(f'<item id="{os.path.basename(x)[:-6]}" href="{x}" media-type="font/woff2"/>' for x in data if x.endswith("woff2"))
    man += "".join(f'<item id="pic_{os.path.basename(x)[:-4]}" href="{x}" media-type="image/jpeg"/>' for x in data if x.startswith("pic/"))
    man += "".join(f'<item id="qr_{os.path.basename(x)[:-4]}" href="{x}" media-type="image/png"/>' for x in data if x.startswith("qr/"))
    mode = '<meta property="schema:accessMode">visual</meta>' if ill else ""; only_img = "The pictures illustrate the text and have short descriptions; nothing in the text depends on them." if ill else "The only images are the cover and the QR codes on the last page, whose content is also given in writing."
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    F["content.opf"] = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en-GB">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title id="t">{title}</dc:title><meta refines="#t" property="title-type">main</meta>
<dc:title id="s">{SUB}</dc:title><meta refines="#s" property="title-type">subtitle</meta>
<dc:language>en-GB</dc:language><dc:date>{DATE}</dc:date>
<dc:contributor id="ed">{EDITOR}</dc:contributor><meta refines="#ed" property="role" scheme="marc:relators">edt</meta>
<dc:contributor id="ai">Claude Opus 5.6 (Anthropic)</dc:contributor><meta refines="#ai" property="role" scheme="marc:relators">trl</meta><meta refines="#ai" property="role" scheme="marc:relators">bkd</meta>
<dc:description>{SUB}. {SOURCE}.{" " + ILL + "." if ill else ""}</dc:description><dc:subject>Bible</dc:subject>
<dc:source>Zohrab, Yovhannes, ed. Astuatsashunch’ matean hin ew nor ktakarants’. Venice, 1805</dc:source>
<dc:rights>© {YEAR} {EDITOR}. {LICENCE}. {LURL}</dc:rights><link rel="dcterms:license" href="{LURL}"/>
<meta property="dcterms:modified">{now}</meta><meta name="cover" content="cover-image"/>
<meta property="schema:accessMode">textual</meta>{mode}<meta property="schema:accessModeSufficient">textual</meta><meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityFeature">readingOrder</meta><meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">Reflowable text with a table of contents and a heading for every chapter. {only_img}</meta>
</metadata>
<manifest>{man}<item id="css" href="style.css" media-type="text/css"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/></manifest>
<spine toc="ncx">{"".join(f'<itemref idref="{f}"/>' for f in order)}</spine></package>'''
    out = f"{OUT}/The_Holy_Bible{'_Illustrated' if ill else ''}.epub"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        for k, v in {**F, **data}.items(): z.writestr("OEBPS/" + k, v, zipfile.ZIP_STORED if k.endswith(".jpg") else None)
    print(out, os.path.getsize(out) // 1024, "KB")

if __name__ == "__main__":
    a = sys.argv[1:]; only = a[a.index("--only") + 1].split(",") if "--only" in a else None
    ill = "--illustrated" in a
    if "epub" not in a: pdf(only, "--plain" in a, ill)
    if "pdf" not in a and not only: epub(ill)

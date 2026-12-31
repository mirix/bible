#!/usr/bin/env python3
"""Make the book (PDF and ePub) out of `scriptures/`.

    ../.bible/bin/python tools/book/build.py            both, into book/
    ../.bible/bin/python tools/book/build.py pdf        only the PDF        (epub: only the ePub, needs the cover of a PDF run)
    ... pdf --plain                                     white pages, no cover: for a printer who supplies cream paper
    ... pdf --only 01_Genesis,24_Psalms                 a proof with a few books (book/work/proof.pdf)

Needs a TeX Live with LuaLaTeX in ~/.local/texlive-bible (or in PATH), numpy, Pillow, fonttools.
Never edit the output: correct `output_translation/`, run tools/distil.py, then this.
"""
import re, glob, os, sys, subprocess, html, zipfile, shutil, uuid, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC, OUT, FONTS = f"{ROOT}/scriptures", f"{ROOT}/book", f"{HERE}/fonts"
WORK = f"{OUT}/work"
sys.path.insert(0, os.path.dirname(HERE))
from books import BOOKS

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

def tex_book(b):
    L = [f"\\Book{{{tex(b['title'])}}}{{{tex(b['sub'])}}}{{{b['id']}}}"]; single = len(b["ch"]) == 1
    for n, (head, num, rows) in enumerate(b["ch"]):
        first = rows[0]; cid = f"{b['id']}.{n}"; drop = None
        if not single:
            name = head or f"Chapter {num}"
            L.append(f"\\Mark{{{cid}}}{{{tex(name)}}}")
            if head: L.append(f"\\Psalm{{{tex(head)}}}")
            elif first[0] == "v": drop = num
            else: L.append(f"\\Num{{{num}}}")
        for i, (k, lab, t) in enumerate(rows):
            ref = "" if k != "v" else ("Psalm" if head and head[:5] == "Psalm" else tex(b["title"])) + " " + (lab if single or ":" in lab or not num else f"{num}:{lab}")
            t = tex(t)
            if k == "v" and drop: L.append(f"\\D{{{drop}}}{{{ref}}}{{{'' if lab == '1' else lab}}}{{{t}}}"); drop = None
            elif k == "v": L.append(f"\\V{{{ref}}}{{{lab}}}{{{t}}}")
            else: L.append({"h": "\\H", "i": "\\I", "p": "\\P"}[k] + f"{{{t}}}")
    return "\n".join(L + ["\\EndBook", ""])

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

def pdf(only=None, plain=False):
    os.makedirs(WORK, exist_ok=True)
    job = "proof" if only else "print" if plain else "bible"; bs = books(only)
    if not plain:
        texture(f"{WORK}/paper.jpg", (920, 1380), (249, 243, 229), .006, 7, .035)
        texture(f"{WORK}/leather.jpg", (1240, 1860), (74, 24, 24), .07, 3, .35)
    L, toc, part = [], [], None
    for b in bs:
        if b["part"] != part:
            if part: toc.append("\\end{multicols}")
            part = b["part"]; L.append(f"\\Part{{{PARTS[part]}}}{{{part}}}"); toc.append(f"\\TocPart{{{PARTS[part]}}}{{{part}}}\\begin{{multicols}}{{2}}")
        L.append(tex_book(b)); s = f"~\\textit{{({tex(b['sub'])})}}" if b["sub"] else ""
        toc.append(f"\\TocLine{{{tex(b['title'])}{s}}}{{{b['id']}}}")
    toc.append("\\end{multicols}\\TocLast{Postface}{postface}")
    P = []
    for k, t in postface():
        if k == "h1": P.append(f"\\PostTitle{{{tex(t)}}}")
        elif k == "h2": P.append(f"\\PostHead{{{tex(t)}}}")
        elif k == "p" and re.match(r"\*\*[^*]+\*\*$", t): P.append(f"\\PostSub{{{tex(t[2:-2])}}}")
        elif k == "p": P.append(tex(t) + "\\par")
        else: e = {"ul": "itemize", "ol": "enumerate"}[k]; P.append(f"\\begin{{{e}}}\n" + "\n".join("\\item " + tex(x) for x in t) + f"\n\\end{{{e}}}")
    imp = "\n\n".join(re.sub(r"(https?://\S+)", r"\\url{\1}", tex(t)) for _, t in IMPRINT)
    defs = dict(TITLE=TITLE, SUB=SUB, EDITOR=EDITOR, SOURCE=SOURCE, PLACE=PLACE, YEAR=YEAR, LURL=LURL, FONTS=FONTS + "/", DATE=DATE,
                PLAIN="\\plaintrue" if plain else "\\plainfalse", IMPRINT=imp, TOC="\n".join(toc), BODY="\n".join(L), POSTFACE="\n".join(P))
    t = open(f"{HERE}/bible.tex", encoding="utf-8").read()
    t = re.sub(r"@@(\w+)@@", lambda m: defs[m[1]], t); open(f"{WORK}/{job}.tex", "w", encoding="utf-8").write(t)
    for run in range(4):
        old = open(f"{WORK}/{job}.aux").read() if os.path.exists(f"{WORK}/{job}.aux") else ""
        r = subprocess.run([find_tex(), "-interaction=nonstopmode", "-halt-on-error", f"{job}.tex"], cwd=WORK, capture_output=True, text=True, errors="replace")
        if r.returncode: sys.exit(r.stdout[-2500:])
        if open(f"{WORK}/{job}.aux").read() == old: break
    log = open(f"{WORK}/{job}.log", errors="replace").read()
    print(re.findall(r"Output written.*?\)", log, re.S)[-1].replace("\n", ""), "| overfull:", log.count("Overfull \\hbox"), "| missing glyphs:", len(re.findall("Missing character", log)), "| runs:", run + 1)
    if not only: shutil.copy(f"{WORK}/{job}.pdf", f"{OUT}/The_Holy_Bible{'_for_print' if plain else ''}.pdf")
    if job == "bible":
        subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", "1", "-l", "1", "-scale-to-x", "1600", "-scale-to-y", "2400", f"{WORK}/bible.pdf", f"{WORK}/cover"], check=True)
        from PIL import Image
        Image.open(f"{WORK}/cover.png").convert("RGB").save(f"{WORK}/cover.jpg", quality=88)

# ---------------------------------------------------------------- ePub
def xh(t):
    t = html.escape(quotes(t), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t, flags=re.S); t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t, flags=re.S)
    t = re.sub(r"(https?://[^\s<]+)", r'<a href="\1">\1</a>', t)
    return t.replace("...", "…").replace("\n", "<br/>")

def page(title, body, kind="bodymatter", cls=""):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">\n'
            f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body epub:type="{kind}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>\n{body}\n</body></html>\n')

def epub_book(b):
    single = len(b["ch"]) == 1; ids = set()
    L = ['<section epub:type="chapter">', f'<h1 id="top">{xh(b["title"])}' + (f'<br/><span class="sub">{xh(b["sub"])}</span>' if b["sub"] else "") + "</h1>"]
    if not single:
        L.append('<p class="jump">' + " ".join(f'<a href="#c{n}">{num or xh(h)}</a>' for n, (h, num, _) in enumerate(b["ch"])) + "</p>")
    for n, (head, num, rows) in enumerate(b["ch"]):
        if not single: L.append(f'<h2 id="c{n}" class="{"psalm" if head else "num"}">{xh(head) if head else num}</h2>')
        for k, lab, t in rows:
            if k == "h": L.append(f"<h3>{xh(t)}</h3>"); continue
            if k != "v": L.append(f'<p class="{"it" if k == "i" else "p"}">{xh(t)}</p>'); continue
            v = f'v{num or n + 1}.{lab.replace(":", ".")}'
            while v in ids: v += "x"
            ids.add(v)
            L.append(f'<p id="{v}"><span class="v">{lab}</span>\u00a0' + xh(t) + "</p>")
    return "\n".join(L + ["</section>"])

def epub():
    bs = books(); F = {}; os.makedirs(WORK, exist_ok=True)
    F["style.css"] = open(f"{HERE}/epub.css", encoding="utf-8").read()
    F["cover.xhtml"] = page(TITLE, f'<div class="cover"><img src="cover.jpg" alt="{TITLE}"/></div>', "cover", "coverpage")
    F["title.xhtml"] = page(TITLE, f'<section epub:type="titlepage" class="title"><h1>{TITLE}</h1><p class="subt">{SUB}</p><p class="src">{SOURCE}</p>'
                            f'<p class="ed">Edited by<br/><b>{EDITOR}</b></p><p class="pl">{PLACE}<br/>{YEAR}</p></section>', "frontmatter")
    F["imprint.xhtml"] = page("Imprint", '<section epub:type="copyright-page" class="imprint">' + "".join(f"<p>{xh(t)}</p>" for _, t in IMPRINT) + "</section>", "frontmatter")
    order = ["cover", "title", "imprint", "nav"]; nav, ncx, part = [], [], None; n = 0
    def np(label, src, kids=""):
        nonlocal n; n += 1; i = n
        return f'<navPoint id="n{i}" playOrder="@@"><navLabel><text>{html.escape(quotes(label))}</text></navLabel><content src="{src}"/>{kids}</navPoint>'
    def close():
        if part: nav.append("</ol></li>"); ncx.append("</navPoint>")
    for b in bs:
        if b["part"] != part:
            close(); part = b["part"]; f = f"part_{part}"; order.append(f)
            F[f + ".xhtml"] = page(PARTS[part], f'<section epub:type="part" class="part"><h1>{PARTS[part]}</h1></section>')
            nav.append(f'<li class="pt"><a href="{f}.xhtml">{PARTS[part]}</a><ol>'); ncx.append(np(PARTS[part], f + ".xhtml").removesuffix("</navPoint>"))
        f = "b" + b["id"]; order.append(f); F[f + ".xhtml"] = page(quotes(b["title"]), epub_book(b))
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
    F["nav.xhtml"] = page("Contents", '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "\n".join(nav) + '</ol></nav>\n<nav epub:type="landmarks" hidden="hidden"><ol>'
                          '<li><a epub:type="cover" href="cover.xhtml">Cover</a></li><li><a epub:type="toc" href="nav.xhtml">Contents</a></li>'
                          f'<li><a epub:type="bodymatter" href="part_{bs[0]["part"]}.xhtml">Start</a></li></ol></nav>', "frontmatter")
    c = iter(range(1, n + 1)); body = re.sub("@@", lambda m: str(next(c)), "\n".join(ncx))
    F["toc.ncx"] = (f'<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{UID}"/></head>'
                    f"<docTitle><text>{TITLE}</text></docTitle><navMap>{body}</navMap></ncx>")
    fonts = [x for x in sorted(os.listdir(FONTS)) if x.endswith(".ttf")]
    used = "".join(map(chr, range(32, 0x250))) + "ʻʼḀ" + "".join(sorted(set("".join(F.values()))))
    data = {"cover.jpg": open(f"{WORK}/cover.jpg", "rb").read()}
    for x in fonts:   # only the letters the book needs
        o = f"{WORK}/{x[:-4]}.woff2"
        subprocess.run([os.path.dirname(sys.executable) + "/pyftsubset", f"{FONTS}/{x}", f"--text={used}", "--layout-features=*", "--flavor=woff2", f"--output-file={o}"], check=True)
        data[f"fonts/{x[:-4]}.woff2"] = open(o, "rb").read()
    man = "".join(f'<item id="{f}" href="{f}.xhtml" media-type="application/xhtml+xml"{" properties=" + chr(34) + "nav" + chr(34) if f == "nav" else ""}/>' for f in order)
    man += "".join(f'<item id="{os.path.basename(x)[:-6]}" href="{x}" media-type="font/woff2"/>' for x in data if x.endswith("woff2"))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    F["content.opf"] = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en-GB">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{UID}</dc:identifier><dc:title id="t">{TITLE}</dc:title><meta refines="#t" property="title-type">main</meta>
<dc:title id="s">{SUB}</dc:title><meta refines="#s" property="title-type">subtitle</meta>
<dc:language>en-GB</dc:language><dc:date>{DATE}</dc:date>
<dc:contributor id="ed">{EDITOR}</dc:contributor><meta refines="#ed" property="role" scheme="marc:relators">edt</meta>
<dc:contributor id="ai">Claude Opus 5.6 (Anthropic)</dc:contributor><meta refines="#ai" property="role" scheme="marc:relators">trl</meta><meta refines="#ai" property="role" scheme="marc:relators">bkd</meta>
<dc:description>{SUB}. {SOURCE}.</dc:description><dc:subject>Bible</dc:subject>
<dc:source>Zohrab, Yovhannes, ed. Astuatsashunch’ matean hin ew nor ktakarants’. Venice, 1805</dc:source>
<dc:rights>© {YEAR} {EDITOR}. {LICENCE}. {LURL}</dc:rights><link rel="dcterms:license" href="{LURL}"/>
<meta property="dcterms:modified">{now}</meta><meta name="cover" content="cover-image"/>
<meta property="schema:accessMode">textual</meta><meta property="schema:accessModeSufficient">textual</meta><meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityFeature">readingOrder</meta><meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">Reflowable text with a table of contents and a heading for every chapter. The only image is the cover.</meta>
</metadata>
<manifest>{man}<item id="css" href="style.css" media-type="text/css"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/></manifest>
<spine toc="ncx">{"".join(f'<itemref idref="{f}"/>' for f in order)}</spine></package>'''
    out = f"{OUT}/The_Holy_Bible.epub"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        for k, v in {**F, **data}.items(): z.writestr("OEBPS/" + k, v)
    print(out, os.path.getsize(out) // 1024, "KB")

if __name__ == "__main__":
    a = sys.argv[1:]; only = a[a.index("--only") + 1].split(",") if "--only" in a else None
    if "epub" not in a: pdf(only, "--plain" in a)
    if "pdf" not in a and not only: epub()

#!/usr/bin/env python3
"""Make the text-only edition (`scriptures/`) out of `translation/`.

`scriptures/Postface.md` is written by hand and is only copied into `Complete_Bible.md`.
Leaves out: introductions, notes, flags, closing lines of the manuscripts, Origen's asterisk, the Greek verse numbers,
the line counts of the Psalter, and the piece of Euthalius (not scripture).
Run: python3 tools/distil.py
"""
import re, glob, os, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from books import BOOKS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = f"{ROOT}/translation", f"{ROOT}/scriptures"
TITLE = {"1_Kingdoms": "1 Kingdoms (1 Samuel)", "2_Kingdoms": "2 Kingdoms (2 Samuel)", "3_Kingdoms": "3 Kingdoms (1 Kings)",
         "4_Kingdoms": "4 Kingdoms (2 Kings)", "1_Ezra": "1 Ezra (1 Esdras)", "2_Ezra": "2 Ezra (Ezra)",
         "3_Ezra": "3 Ezra (4 Ezra 3–14)", "Rest_of_John": "The Rest of John", "Prayer_of_Manasseh": "The Prayer of Manasseh"}
PART = {"OT": "The Old Testament", "NT": "The New Testament", "AP": "Appendix"}
ESTHER = [(11, 0, 0, 99), (12, 0, 0, 99), (1, 0, 0, 99), (2, 0, 0, 99), (3, 0, 0, 99), (13, 0, 0, 99), (4, 0, 0, 8), (15, 0, 0, 99),
          (4, 0, 12, 99), (13, 1, 0, 99), (14, 0, 0, 99), (15, 1, 0, 99), (5, 0, 0, 99), (6, 0, 0, 99), (7, 0, 0, 99), (8, 0, 0, 12),
          (16, 0, 0, 99), (8, 0, 13, 99), (9, 0, 0, 99), (10, 0, 0, 99), (11, 1, 0, 99)]
DROP = re.compile(r"^(\*Lines: .*\*|\*\((Follows|Chapter|11:1, the end).*\)\*|Ecclesiastes\. Lines.*|---|> .*|"
                  r"\*In the long stretch after verse 35.*|\*Zohrab prints this passage here.*|\*The verses stand in the order of the printed page.*|\*End of the whole of the Old.*)$")

COLO = re.compile(r"^\*?(Completed is .*|Finished are .*|Here ends .*|End of the book\.|Song of Songs\.|Proverbs of Solomon\. Stanzas.*|\*?The completion.*|Baruch\.|Canon: .*|The (end\b.*|.{3,60} (is|are) (ended|completed|finished))\.|(The (first|second|letter)|To|First|Second).*(was written|\d+ (verses|lines)).*|"
                  r"Tobit is completed\.|.{3,60} is (ended|completed|finished)\.|These words are from Kingdoms\.|\((The|13:|15:|4:)[^)]*(follow|stand|goes on)[^)]*\))\*?$")

def clean(t):
    t = t.replace("※", " ")
    t = re.sub(r"\((asterisk)\)", "", t)
    t = re.sub(r"\[Zohrab begins again with \d+\]", "", t)
    t = re.sub(r"\[(Greek |Cambridge )?\d+[a-z]?[^\]A-Z]*(Cambridge [\d:]+)?\]", "", t)
    t = re.sub(r"\(\d+:\d+(–\d+)?\)", "", t)
    t = t.replace("(?)", "")
    t = re.sub(r"\*\*(Words of the Assembler,)\*\*", r"\1", t)
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r" +([,;:.!?])", r"\1", t).strip()

def parse(path, psalm=False):
    """-> list of ('v', 'c:v', text) | ('h', text) | ('p', text)"""
    w = open(path, encoding="utf-8").read()
    body = "\n".join(("### " + h + "\n" if h[0] == "T" and "story" in h or h.startswith("Found") else "") + b for h, b in
                     re.findall(r"^## ((?:Clean )?Translation|The story[^\n]*|Found elsewhere[^\n]*)\n(.*?)(?=^## |^### Notes|\Z)", w, re.M | re.S))
    out = []; near_next = False
    for l in body.split("\n"):
        l = l.strip(); near, near_next = near_next, bool(l)
        if not l or DROP.match(l) or COLO.match(l): continue
        if l.startswith("#"): out.append(("h", re.sub(r"\s*\((7:53–8:11|this is the beginning of the book|after 10:13)\)", "", l.lstrip("# ")))); continue
        if s := re.match(r"\*\*\[(\d+)\]\*\* (.*)", l): out.append(("v", f"0:{s[1]}", clean(s[2]))); continue
        if re.match(r"\*\*\[Section \d+\]\*\*", l): continue
        v = re.match(r"\*\*(\d+:\d+\w?)\*\*\s*(.*)$", l)
        if v:
            t = clean(v[2])
            if psalm: t = re.sub(r"^((?:\*\([^)]*\)\*\s*)?\*[^*]*?)(?:\s*(?<=\. )Psalm)?\s*\d+\.\*", r"\1*", t)
            out.append(("v", v[1], t)); continue
        l = clean(re.sub(r"^\*\[[\d, –]+\]\*", "", l))
        if out and out[-1][0] == "v" and not l.startswith("*") and near:
            out[-1] = ("v", out[-1][1], out[-1][2] + "\n" + l)
        elif l:
            if psalm: l = re.sub(r"(?:\s*(?<=\. )Psalm)?\s*\d+\.\*$", "*", l)
            out.append(("p", l))
    return out

def esther(ch):
    """The printed order: the parts that the Latin Bible puts at the end stand in their places.
    ESTHER lists (chapter, part of the file between its headings, first verse, last verse)."""
    parts = {}
    for c, rows in ch:
        n = 0
        for i, r in enumerate(rows):
            if r[0] == "h":
                n += i > 0; continue
            parts.setdefault((c, n), []).append(r)
    out, used = [], 0
    for c, n, lo, hi in ESTHER:
        take, on = [], False
        for r in parts[c, n]:
            if r[0] == "v": on = lo <= int(re.match(r"\d+", r[1].split(":")[1])[0]) <= hi
            if on or (r[0] == "p" and not take and lo == 0): take.append(r)
        used += len(take); out.append((c, take))
    assert used == sum(map(len, parts.values())), "Esther: a verse is lost or doubled"
    return out

def book(k):
    d = f"{SRC}/{BOOKS[k]['out']}"; ch = []
    num = lambda f: int(re.search(r"Chapter_(\d+)", f)[1])
    for f in sorted(glob.glob(d + "/Chapter_*.md"), key=lambda f: (num(f), f)):
        n = num(f)
        if n: ch.append((n, parse(f, k == "Psalms")))
    if k == "Daniel": ch = [c for c in ch if c[0] == 13] + [c for c in ch if c[0] != 13]
    if k == "Esther": ch = esther(ch)
    name = TITLE.get(k, k.replace("_", " ")); L = [f"# {name}", ""]
    single = len(ch) == 1
    for c, rows in ch:
        if not single: L += ["## Words of Sirach" if (k, c) == ("Sirach", 44) else f"## {'Psalm' if k == 'Psalms' else 'Chapter'} {c}", ""]
        for r in rows:
            if r[0] == "h": L += [f"### {r[1]}", ""]
            elif r[0] == "p": L += [r[1], ""]
            else:
                a, v = r[1].split(":")
                lab = v if int(a) in (0, c) else r[1]
                t = r[2].replace("\n", "  \n")
                L += [f"**{lab}** {t}", ""]
    return "\n".join(L).rstrip() + "\n"

def main():
    keep = open(f"{OUT}/Postface.md", encoding="utf-8").read() if os.path.exists(f"{OUT}/Postface.md") else ""
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(OUT + "/*.md"):
        if not f.endswith("Postface.md"): os.remove(f)
    full = ["# The Bible, from the Classical Armenian", ""]; part = None; i = 0
    for k, b in BOOKS.items():
        if k == "Euthalius": continue
        i += 1; p = b["out"][:2]; t = book(k)
        open(f"{OUT}/{i:02d}_{k}.md", "w", encoding="utf-8").write(t)
        if p != part: full += [f"# {PART[p].upper()}", ""]; part = p
        full.append(t)
    if keep: full.append(keep)
    open(f"{OUT}/Complete_Bible.md", "w", encoding="utf-8").write("\n".join(full))
if __name__ == "__main__": main()

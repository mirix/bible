"""Print one chapter from every witness.  python3 tools/load.py Genesis 1   (or: Genesis intro)"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from books import BOOKS
ROOT = Path(__file__).resolve().parent.parent
HEAD = re.compile(r"(?m)^(\d+)\n(?:Գլուխ|ԳԼՈՒԽ|Գուխ|Սաղմոս)[^\n]*$")


def armfile(n):
    return next((ROOT / "sources/armenian/text").glob(f"{int(n):02d}_*" if str(n).isdigit() else f"{n}_*"))


def split(text):
    """-> (body, {note number: text})"""
    p = re.split(r"(?m)^\[(\d+)\]\s*\n?(?=[ \t]*\n[^\n]|\t)", text)
    first = None
    seen = set()
    for m in re.finditer(r"\[(\d+)\]", text):
        if m[1] in seen:
            first = m.start()
            break
        seen.add(m[1])
    if first is None:
        return text, {}
    body, tail = text[:first], text[first:]
    q = re.split(r"(?m)^\[(\d+)\]", tail)
    return body, {q[i]: note(q[i + 1]) for i in range(1, len(q) - 1, 2)}


def note(t):
    """Join a footnote. In a note on words that are lacking (պակաս), the page sets the lacking words in the
    small type of Zohrab's own remarks; the source keeps them as lines without a leading blank: mark them ‹ ›."""
    if "պակաս" not in t:
        return " ".join(t.split())
    out = [l.strip() if l[0] in " \t" or l.rstrip().endswith(".") and len(l.split()) > 1 else f"‹{l.strip()}›"
           for l in t.split("\n") if l.strip()]
    return " ".join(" ".join(out).split())


def chapters(body):
    """-> ordered list of (chapter number, text); a number can occur twice (Esther, Proverbs)"""
    head = HEAD
    if body.startswith("ԳԻՐՔ ՍԱՂՄՈՍԱՑ"):  # Psalms: the psalm number stands alone before an empty line
        head = re.compile(r"(?m)^(\d+)\n[ \t]*\n")
    ms = list(head.finditer(body))
    if not ms:
        return [(1, body)]
    out = [(0, body[:ms[0].start()])]
    for m, n in zip(ms, ms[1:] + [None]):
        out.append((int(m[1]), body[m.start():n.start() if n else len(body)]))
    return out


def tidy(t):
    t = re.sub(r"\n?\[(\d+)\]\n?", r" [\1] ", t)
    # rejoin a verse number split over two lines (1 / 2 -> 12) when it continues the count
    lines, last = t.split("\n"), 0
    out = []
    i = 0
    while i < len(lines):
        a = lines[i].strip()
        if a.isdigit():
            b2 = lines[i + 1].strip() if i + 1 < len(lines) else ""
            if b2.isdigit() and int(a + b2) in (last + 1, last + 2):
                a, i = a + b2, i + 1
            last = int(a)
            out.append(a)
        else:
            out.append(lines[i])
        i += 1
    t = "\n".join(out)
    t = re.sub(r"(?m)^(\d+)\n+(?=\s|\d)", r"\n@\1 ", t)
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", t)).strip()


def main():
    b = BOOKS[sys.argv[1]]
    ch = sys.argv[2]
    if ch == "intro":
        for n in b["intro"]:
            print(armfile(n).read_text(encoding="utf-8"))
        return
    body, notes = split(armfile(b["arm"]).read_text(encoding="utf-8"))
    print("### ARMENIAN", armfile(b["arm"]).name)
    for n, t in chapters(body):
        if str(n) == ch:
            print(tidy(t))
            print("--- Zohrab's notes")
            for k in re.findall(r"\[(\d+)\]", t):
                print(f"[{k}]", notes.get(k, "?"))
    for folder, tag in b["wit"]:
        for f in sorted((ROOT / folder).iterdir()):
            if (f.name.endswith(tag) if tag.startswith("_") else f.name.startswith(tag)):
                t = f.read_text(encoding="utf-8")
                parts = re.split(r"(?m)^## Chapter (\d+)$", t)
                hit = "".join(parts[i + 1] for i in range(1, len(parts), 2) if parts[i] == ch)
                print("###", f.name, "\n" + re.sub(r"\n\n+", "\n", hit).replace("**", "").strip() if hit else "(no such chapter)")


if __name__ == "__main__":
    main()

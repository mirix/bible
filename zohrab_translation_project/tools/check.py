"""Check saved chapters: verse sequence, last verse against the Armenian, uncited Zohrab notes, missing Scan line.
python3 tools/check.py Genesis"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from load import BOOKS, ROOT, armfile, chapters, split, tidy
b = BOOKS[sys.argv[1]]
arm = {}
for c, t in chapters(split(armfile(b["arm"]).read_text(encoding="utf-8"))[0]):
    arm[c] = arm.get(c, "") + t
have = set()
for f in sorted((ROOT / "output_translation" / b["out"]).glob("Chapter_*.md")):
    m = re.fullmatch(r"Chapter_(\d+)", f.stem)
    if not m or int(m[1]) not in arm:
        continue
    c = int(m[1])
    have.add(c)
    t = f.read_text(encoding="utf-8")
    vs = re.findall(rf"(?m)^\*\*{c}:(\d+\w*)\*\* ", t)
    av = re.findall(r"@(\d+)", tidy(arm[c]))
    miss = [k for k in re.findall(r"\[(\d+)\]", arm[c]) if f"[{k}]" not in t]
    bad = []
    if [int(re.match(r"\d+", v)[0]) for v in vs] != list(range(1, len(vs) + 1)):
        bad.append("verse sequence")
    if av and vs and int(av[-1]) != int(re.match(r"\d+", vs[-1])[0]):
        bad.append(f"last verse {vs[-1]}, Armenian {av[-1]}")
    if miss:
        bad.append(f"uncited notes {miss}")
    if "**Scan:**" not in t:
        bad.append("no Scan line")
    if bad:
        print(c, "; ".join(bad))
print("chapters saved:", len(have), "of", len([c for c in arm if c]))

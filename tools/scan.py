"""Render printed pages of the 1805 one-volume Zohrab.
python3 tools/scan.py OUTDIR 5 6 7      (appendix pages: a13 a14)"""
import subprocess
import sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "sources/armenian/scans"
out = Path(sys.argv[1])
jobs = []
for p in sys.argv[2:]:
    n = int(p.lstrip("a"))
    if p[0] == "a":
        f, q = "3_NT_Appendix", n + 188
    elif n <= 392:
        f, q = "1_Genesis_3Maccabees", n + 16
    elif n <= 648:
        f, q = "2_Psalms_Ezekiel", n - 392
    else:
        f, q = "3_NT_Appendix", n - 648
    jobs.append(subprocess.Popen(["pdftoppm", "-png", "-singlefile", "-gray", "-f", str(q), "-l", str(q), "-r", "175",
                    "-x", "50", "-y", "70", "-W", "1360", "-H", "1660",
                    str(D / f"Zohrab_1805_OneVolume_{f}.pdf"), str(out / p)]))
if any([j.wait() for j in jobs]):
    sys.exit("pdftoppm failed")

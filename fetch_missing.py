"""Adds the material setup_corpus.py leaves out. Never overwrites an existing file.

Run from the folder that contains zohrab_translation_project/, after setup_corpus.py.
"""
import html
import re
import shutil
import sqlite3
import subprocess
import urllib.request
import zipfile
from collections import OrderedDict
from pathlib import Path

B = Path("zohrab_translation_project")
RAW, SCANS = B / "raw_sources", B / "00_zohrab_1805_scans"
IA = "https://archive.org/download/"


def write(path, text):
    if path.exists():
        print("[SKIP]", path.name)
    else:
        path.write_text(text, encoding="utf-8")
        print("[OK]  ", path.name)


# 1. Scans: Volume 3, and the clearer one-volume copy (UNC Chapel Hill)
def scans():
    d = RAW / "ia_downloads"
    d.mkdir(parents=True, exist_ok=True)
    for item, name in [("OldTestamentInClassicalArmenian-3", "ZohrabOT3.pdf"),
                       ("astuatsashunchma00zohr", "astuatsashunchma00zohr.pdf")]:
        if not (d / name).exists():
            tmp = d / (name + ".tmp")
            with urllib.request.urlopen(f"{IA}{item}/{name}") as r, open(tmp, "wb") as o:
                shutil.copyfileobj(r, o)
            tmp.rename(d / name)
    # Background witnesses, kept in the git-ignored raw_sources/ folder
    s = RAW / "supplementary"
    s.mkdir(exist_ok=True)
    extra = {
        "Old_Syriac_Gospels_Burkitt_1904_Vol1.pdf": IA + "cu31924092359680/cu31924092359680.pdf",
        "Old_Syriac_Gospels_Lewis_1910.pdf": IA + "oldsyriacgospels00lewirich/oldsyriacgospels00lewirich.pdf",
        "Fourth_Ezra_Latin_Bensly_1895.pdf": IA + "textsandstudies203unknuoft/textsandstudies203unknuoft.pdf",
        "Texts_and_Studies_Vol3_Tyconius_Euthaliana.pdf": IA + "textsandstudiesc03robiuoft/textsandstudiesc03robiuoft.pdf",
        "Acts_of_John_Bonnet_grc.xml": "https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/"
                                       "master/data/tlg0317/tlg001/tlg0317.tlg001.1st1K-grc1.xml",
    }
    for name, url in extra.items():
        if not (s / name).exists():
            tmp = s / (name + ".tmp")
            with urllib.request.urlopen(url) as r, open(tmp, "wb") as o:
                shutil.copyfileobj(r, o)
            tmp.rename(s / name)
    v3 = SCANS / "Zohrab_1805_OT_Vol3_Psalms_Ezekiel.pdf"
    if not v3.exists():
        shutil.copy(d / "ZohrabOT3.pdf", v3)
    # Split so that each part stays under GitHub's 100 MB limit
    for name, pages in [("1_Genesis_3Maccabees", "1-408"), ("2_Psalms_Ezekiel", "409-666"),
                        ("3_NT_Appendix", "667-888")]:
        out = SCANS / f"Zohrab_1805_OneVolume_{name}.pdf"
        if not out.exists():
            subprocess.run(["qpdf", str(d / "astuatsashunchma00zohr.pdf"), "--pages", ".", pages, "--", str(out)],
                           check=True)


# 2. Greek: the alternate text streams, with Rahlfs's own verse labels
ALT = {"Joshua A": "06a_Joshua_A", "Judges A": "07a_Judges_A",
       "Daniel Th": "27a_Daniel_Theodotion", "Bel Th": "73a_Bel_Theodotion",
       "Susanna Th": "75a_Susanna_Theodotion", "Tobit S": "88a_Tobit_S"}


def greek():
    db = B / "lexicon_db" / "morphologyLXX.sqlite"
    if not db.exists():
        subprocess.run(["7z", "x", str(db) + ".7z", f"-o{db.parent}"], check=True)
    c = sqlite3.connect(db)
    for name, out in ALT.items():
        vs = OrderedDict()
        for ref, w, p in c.execute(
                "SELECT VerseRahlfs, FormattedWord, Punctuation FROM morphology "
                "WHERE Source='alternate' AND BookName=? ORDER BY WordID", (name,)):
            vs.setdefault(ref, []).append(f"{w or ''}{p or ''}".strip())
        t, ch = f"# {name} (Rahlfs 1935 Septuagint, alternate text)\n\n", None
        for ref, ws in vs.items():
            if ref.split(":")[0] != ch:
                ch = ref.split(":")[0]
                t += f"## Chapter {ch}\n\n"
            t += f"**{ref}** {' '.join(x for x in ws if x)}\n\n"
        write(B / "02_lxx_septuagint_md" / f"{out}.md", t)


# 3. Syriac
OT = ["Tobit_A", "Tobit_B", "Judith", "Wisdom_of_Solomon", "Sirach", "Baruch",
      "Letter_of_Jeremiah", "Susanna", "Bel_and_the_Dragon", "Maccabees_1_A",
      "Maccabees_1_B", "Maccabees_2", "Maccabees_3", "Esdras_3", "Esdras_4",
      "Prayer_of_Manasseh_A", "Prayer_of_Manasseh_B", "Odes", "Apocryphal_Psalms"]
NT = [(23, "2_Peter"), (24, "2_John"), (25, "3_John"), (26, "Jude"), (27, "Revelation")]
OT_NOTE = ("*Text: electronic Leiden Peshitta (ETCBC/peshitta 0.2, doi 10.5281/zenodo.1464757), "
           "CC BY-NC. Verse 0 is the Syriac title.*\n\n")
NT_NOTE = ("*Text: ETCBC/syrnt 0.1. **Not part of the original Peshitta**, whose canon has 22 books. "
           "Printed Syriac New Testaments supply this book from a later (6th-century or after) version. "
           "Do not use it as evidence for an Arm1 reading.*\n\n")

# ETCBC/syrnt stops at Rev 22:20; this verse is from the Digital Syriac Corpus (no. 145, CC BY), vowels removed
REV_22_21 = ("\n**22:21** ܛܝܒܘܬܗ ܕܡܪܢ ܝܫܘܥ ܡܫܝܚܐ ܥܡ ܟܠܗܘܢ ܩܕܝܫܘܗܝ ܐܡܝܢ\n\n"
             "*(22:21 is missing from ETCBC/syrnt and is supplied from the Digital Syriac Corpus, no. 145, CC BY.)*\n")


def syriac():
    for r in ("peshitta", "syrnt"):
        if not (RAW / f"etcbc_{r}").exists():
            subprocess.run(["git", "clone", "--depth", "1", f"https://github.com/ETCBC/{r}",
                            str(RAW / f"etcbc_{r}")], check=True)
    dst = B / "04_peshitta_syriac_md"

    def conv(src, title, note):
        t, ch = f"# {title}\n\n{note}", None
        body = src.read_text(encoding="utf-8")
        for line in body.splitlines():
            line = line.strip()
            if not line or (line.startswith(src.stem) and "(" in line):
                continue
            m = re.fullmatch(r"(?:Chapter|[1-3]?[A-Z][A-Za-z]*) (\d+)", line)
            if m:
                ch = m[1]
                t += f"\n\n## Chapter {ch}"
                continue
            m = re.match(r"(\d+\w*) (.*)", line)
            if m:
                t += f"\n\n**{ch}:{m[1]}** {m[2]}"
            else:
                t += " " + line
        return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"

    for i, n in enumerate(OT, 40):
        write(dst / f"OT_{i}_{n}.md",
              conv(RAW / "etcbc_peshitta/plain/0.2" / f"{n}.txt", f"{n.replace('_', ' ')} (Syriac OT, Leiden)", OT_NOTE))
    for i, n in NT:
        write(dst / f"NT_{i}_{n}.md",
              conv(RAW / "etcbc_syrnt/plain/0.1" / f"{n}.txt", f"{n.replace('_', ' ')} (later Syriac version)", NT_NOTE) + (REV_22_21 if n == "Revelation" else ""))


# 4. Armenian: the short heading setup_corpus.py dropped (its sections-under-200-characters filter)
def armenian():
    z = zipfile.ZipFile(RAW / "zohrab.epub")
    n = next(x for x in z.namelist() if x.endswith("OT-57.xhtml"))
    b = re.sub(r"(?s)<head.*?</head>", "", z.read(n).decode("utf-8"))
    t = html.unescape(re.sub(r"<[^>]+>", "", b))
    t = "\n\n".join(x.strip() for x in t.splitlines() if x.strip())
    write(B / "01_zohrab_grabar_md" / "60a_ԳԻՐՔ_ՏԵՍԼԵԱՆՑ_ԵՐԿՈՏԱՍԱՆ_ՄԱՐԳԱՐԷԻՑ.md", t + "\n")


if __name__ == "__main__":
    armenian()
    greek()
    syriac()
    scans()

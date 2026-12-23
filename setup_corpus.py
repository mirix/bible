import csv
import re
import sqlite3
import subprocess
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path("zohrab_translation_project")
DIRS = {
    "raw": BASE_DIR / "raw_sources",
    "scans": BASE_DIR / "00_zohrab_1805_scans",
    "scans_books": BASE_DIR / "00_zohrab_1805_scans" / "by_book",
    "zohrab": BASE_DIR / "01_zohrab_grabar_md",
    "lxx": BASE_DIR / "02_lxx_septuagint_md",
    "sblgnt": BASE_DIR / "03_sblgnt_alexandrian_md",
    "peshitta": BASE_DIR / "04_peshitta_syriac_md",
    "byzantine": BASE_DIR / "05_byzantine_nt_md",
    "output": BASE_DIR / "output_translation",
}

for d in DIRS.values():
    d.mkdir(parents=True, exist_ok=True)


def clone_repo(url: str, target_dir: Path):
    if not target_dir.exists():
        print(f"[GIT] Cloning {url}...")
        subprocess.run(["git", "clone", "--depth", "1", url, str(target_dir)], check=True)
    else:
        print(f"[GIT] Already exists: {target_dir}")


def download_file(url: str, dest: Path):
    if dest.exists():
        print(f"[DL] Already exists: {dest.name}")
        return
    print(f"[DL] Downloading {dest.name}...")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp, open(dest, "wb") as out:
        while chunk := resp.read(1024 * 1024):
            out.write(chunk)


def find_col(fieldnames, candidates):
    lower_map = {c.lower().strip(): c for c in (fieldnames or [])}
    for cand in candidates:
        if cand in lower_map:
            return lower_map[cand]
    return None


# ---------------------------------------------------------
# 1. CLONE ALL UP-TO-DATE GITHUB REPOSITORIES
# ---------------------------------------------------------
GH = "https://github.com/"
IA = "https://archive.org/"

REPOS = {
    "lxx": (
        GH + "accordbible/accord-rahlfs-septuagint.git",
        DIRS["raw"] / "accord-rahlfs-septuagint",
    ),
    "sblgnt": (
        GH + "Faithlife/SBLGNT.git",
        DIRS["raw"] / "SBLGNT",
    ),
    "byz": (
        GH + "byztxt/byzantine-majority-text.git",
        DIRS["raw"] / "byzantine-majority-text",
    ),
    "peshitta": (
        GH + "Jossifresben/aramaic-root-atlas.git",
        DIRS["raw"] / "aramaic-root-atlas",
    ),
}

for url, path in REPOS.values():
    clone_repo(url, path)


# ---------------------------------------------------------
# 2. DOWNLOAD ZOHRAB 1805 PDF SCANS (CONTAINS FOOTNOTES)
# ---------------------------------------------------------
ZOHRAB_PDFS = {
    "Zohrab_1805_OT_Vol1_Gen_Ruth.pdf": (
        IA + "OldTestamentInClassicalArmenian/Old%20Testament%20in%20Classical%20Armenian.pdf"
    ),
    "Zohrab_1805_OT_Vol2_Kings_2Macc.pdf": (
        IA + "OldTestamentInClassicalArmenian-2/Old%20Testament%20in%20Classical%20Armenian%202.pdf"
    ),
    "Zohrab_1805_NT.pdf": (
        IA + "armenian_zohrab_nt/armenian_zohrab_nt.pdf"
    ),
}

for filename, url in ZOHRAB_PDFS.items():
    try:
        download_file(url, DIRS["scans"] / filename)
    except Exception as e:
        print(f"[WARN] Could not auto-download {filename}: {e}")


# ---------------------------------------------------------
# 3. CONVERT ACCORD RAHLFS SEPTUAGINT (SQLITE -> MD)
# ---------------------------------------------------------
def convert_lxx():
    zip_path = REPOS["lxx"][1] / "morphologyLXX.sqlite.zip"
    db_path = DIRS["raw"] / "morphologyLXX.sqlite"
    if not db_path.exists() and zip_path.exists():
        print("[LXX] Extracting morphologyLXX.sqlite...")
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(DIRS["raw"])

    if not db_path.exists():
        print("[WARN] morphologyLXX.sqlite not found.")
        return

    print("[LXX] Converting Rahlfs Septuagint to Markdown...")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    table = "morphology" if "morphology" in tables else tables[0]
    cols = {r[1].lower(): r[1] for r in cur.execute(f"PRAGMA table_info({table})").fetchall()}

    b_col = cols.get("book") or cols.get("bookid")
    name_col = cols.get("bookname") or cols.get("bookcode")
    c_col = cols.get("chapter")
    v_col = cols.get("verse")
    w_col = cols.get("formattedword") or cols.get("word")
    p_col = cols.get("punctuation")
    src_col = cols.get("source")
    id_col = cols.get("wordid") or "rowid"

    where_clause = f"WHERE {src_col} = 'main'" if src_col else ""
    punct_expr = p_col if p_col else "''"
    query = (
        f"SELECT {b_col}, {name_col}, {c_col}, {v_col}, {w_col}, {punct_expr} "
        f"FROM {table} {where_clause} ORDER BY {id_col}"
    )

    books = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    book_order = {}
    for b_num, b_name, chap, verse, word, punct in cur.execute(query):
        book_order[b_name] = int(b_num)
        token = f"{word or ''}{punct or ''}".strip()
        if token:
            books[b_name][int(chap)][int(verse)].append(token)
    conn.close()

    for b_name, chapters in books.items():
        safe = re.sub(r"[^A-Za-z0-9_-]+", "_", str(b_name)).strip("_")
        out_file = DIRS["lxx"] / f"{book_order[b_name]:02d}_{safe}.md"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(f"# {b_name} (Rahlfs 1935 Septuagint)\n\n")
            for chap in sorted(chapters):
                f.write(f"## Chapter {chap}\n\n")
                for verse in sorted(chapters[chap]):
                    f.write(f"**{chap}:{verse}** {' '.join(chapters[chap][verse])}\n\n")


# ---------------------------------------------------------
# 4. CONVERT FAITHLIFE SBLGNT (TXT -> MD)
# ---------------------------------------------------------
def convert_sblgnt():
    txt_dir = REPOS["sblgnt"][1] / "data" / "sblgnt" / "text"
    if not txt_dir.exists():
        print("[WARN] SBLGNT text directory not found.")
        return

    print("[SBLGNT] Converting Alexandrian Greek NT to Markdown...")
    for idx, txt_file in enumerate(sorted(txt_dir.glob("*.txt")), start=1):
        chapters = defaultdict(list)
        with open(txt_file, "r", encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^[1-3]?\s?[A-Za-z]+\s+(\d+):(\d+)\s+(.*)$", line.strip())
                if m:
                    chap, verse, text = m.groups()
                    chapters[int(chap)].append((int(verse), text))

        if not chapters:
            continue
        out_file = DIRS["sblgnt"] / f"{idx:02d}_{txt_file.stem}.md"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(f"# {txt_file.stem} (SBLGNT Alexandrian Greek)\n\n")
            for chap in sorted(chapters):
                f.write(f"## Chapter {chap}\n\n")
                for verse, text in chapters[chap]:
                    f.write(f"**{chap}:{verse}** {text}\n\n")


# ---------------------------------------------------------
# 5. CONVERT BYZANTINE MAJORITY TEXT (CSV -> MD)
# ---------------------------------------------------------
def convert_byzantine():
    csv_files = sorted(REPOS["byz"][1].rglob("*.csv"))
    csv_files = [p for p in csv_files if "accent" not in p.stem.lower() and "parsed" not in p.stem.lower()]
    if not csv_files:
        print("[WARN] Byzantine CSV files not found.")
        return

    print("[BYZ] Converting Byzantine Majority NT to Markdown...")
    for idx, csv_file in enumerate(csv_files, start=1):
        chapters = defaultdict(list)
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            c_col = find_col(reader.fieldnames, ["chapter", "chap"])
            v_col = find_col(reader.fieldnames, ["verse", "vs"])
            t_col = find_col(reader.fieldnames, ["text", "unicode", "greek"])
            if not (c_col and v_col and t_col):
                continue
            for row in reader:
                if row.get(c_col) and row.get(v_col) and row.get(t_col):
                    chapters[int(row[c_col])].append((int(row[v_col]), row[t_col].strip()))

        if not chapters:
            continue
        out_file = DIRS["byzantine"] / f"{idx:02d}_{csv_file.stem}.md"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(f"# {csv_file.stem} (Byzantine Majority Text)\n\n")
            for chap in sorted(chapters):
                f.write(f"## Chapter {chap}\n\n")
                for verse, text in chapters[chap]:
                    f.write(f"**{chap}:{verse}** {text}\n\n")


# ---------------------------------------------------------
# 6. CONVERT SYRIAC PESHITTA (CSV -> MD)
# ---------------------------------------------------------
def convert_peshitta():
    corpora_dir = REPOS["peshitta"][1] / "data" / "corpora"
    for label, fname in [("OT", "peshitta_ot.csv"), ("NT", "peshitta_nt.csv")]:
        csv_path = corpora_dir / fname
        if not csv_path.exists():
            print(f"[WARN] {fname} missing.")
            continue

        print(f"[PESHITTA] Converting {fname} to Markdown...")
        books = defaultdict(lambda: defaultdict(list))
        book_seq = []
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            b_col = find_col(reader.fieldnames, ["book", "book_name", "bookname"])
            c_col = find_col(reader.fieldnames, ["chapter", "chap"])
            v_col = find_col(reader.fieldnames, ["verse", "vs"])
            t_col = find_col(reader.fieldnames, ["syriac", "text", "unicode"])
            for row in reader:
                b_val, c_val, v_val, t_val = row.get(b_col), row.get(c_col), row.get(v_col), row.get(t_col)
                if b_val and c_val and v_val and t_val:
                    if b_val not in book_seq:
                        book_seq.append(b_val)
                    books[b_val][int(c_val)].append((int(v_val), t_val.strip()))
        for idx, book in enumerate(book_seq, start=1):
            safe = re.sub(r"[^A-Za-z0-9_-]+", "_", book).strip("_")
            out_file = DIRS["peshitta"] / f"{label}_{idx:02d}_{safe}.md"
            with open(out_file, "w", encoding="utf-8") as f:
                f.write(f"# {book} (Syriac Peshitta {label})\n\n")
                for chap in sorted(books[book]):
                    f.write(f"## Chapter {chap}\n\n")
                    for verse, text in books[book][chap]:
                        f.write(f"**{chap}:{verse}** {text}\n\n")


def convert_zohrab_epub():
    epub_path = DIRS["raw"] / "zohrab.epub"
    if not epub_path.exists():
        print("[ZOHRAB] Place your clean Zohrab EPUB at raw_sources/zohrab.epub and re-run.")
        return

    import ebooklib
    from bs4 import BeautifulSoup
    from ebooklib import epub

    print("[ZOHRAB] Splitting zohrab.epub into Markdown books...")
    book = epub.read_epub(str(epub_path))
    idx = 0
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        soup = BeautifulSoup(item.get_content(), "html.parser")
        text = soup.get_text("\n").strip()
        if len(text) < 200:
            continue
        idx += 1
        title_tag = soup.find(["h1", "h2", "title"])
        raw_title = title_tag.get_text().strip() if title_tag else f"Book_{idx:02d}"
        safe_title = re.sub(r"[^A-Za-z0-9\u0530-\u058F_-]+", "_", raw_title).strip("_")
        out_file = DIRS["zohrab"] / f"{idx:02d}_{safe_title[:40]}.md"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    convert_lxx()
    convert_sblgnt()
    convert_byzantine()
    convert_peshitta()
    convert_zohrab_epub()
    print("\n[DONE] Corpus conversion complete!")


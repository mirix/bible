import json
import urllib.parse
import urllib.request
from pathlib import Path

SCANS_DIR = Path("zohrab_translation_project/00_zohrab_1805_scans")
SCANS_DIR.mkdir(parents=True, exist_ok=True)

IA_HOST = "https://archive.org"

ITEMS = {
    "OldTestamentInClassicalArmenian": "Zohrab_1805_OT_Vol1_Gen_Ruth.pdf",
    "OldTestamentInClassicalArmenian-2": "Zohrab_1805_OT_Vol2_Kings_2Macc.pdf",
    "armenian_zohrab_nt": "Zohrab_1805_NT.pdf",
}

for item_id, out_name in ITEMS.items():
    dest = SCANS_DIR / out_name
    if dest.exists():
        print(f"[SKIP] Already exists: {out_name}")
        continue

    meta_url = urllib.parse.urljoin(IA_HOST, f"metadata/{item_id}")
    req = urllib.request.Request(meta_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp:
        meta = json.loads(resp.read().decode("utf-8"))

    pdfs = [
        f["name"] for f in meta.get("files", [])
        if f.get("name", "").lower().endswith(".pdf") and "_text" not in f.get("name", "").lower()
    ]
    if not pdfs:
        pdfs = [f["name"] for f in meta.get("files", []) if f.get("name", "").lower().endswith(".pdf")]

    if not pdfs:
        print(f"[WARN] No PDF found in metadata for {item_id}")
        continue

    pdf_filename = pdfs[0]
    dl_url = urllib.parse.urljoin(IA_HOST, f"download/{item_id}/{urllib.parse.quote(pdf_filename)}")
    print(f"[DL] Fetching {pdf_filename} -> {out_name}...")
    dl_req = urllib.request.Request(dl_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(dl_req) as resp, open(dest, "wb") as out:
        while chunk := resp.read(1024 * 1024):
            out.write(chunk)
    print(f"[OK] Saved {out_name}")

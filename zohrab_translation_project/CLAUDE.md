# Project: Pre-Imperial & Pre-Masoretic Biblical Translation (Zohrab Grabar Anchor)

## 1. Core Objective
Produce an accurate, philologically transparent translation from **5th-century Classical Armenian (Grabar)** using the **1805 Zohrab Bible** as the primary anchor text, cross-checked against early pre-imperial and pre-Masoretic witnesses (**Rahlfs Septuagint**, **SBLGNT Alexandrian Greek**, and the **Syriac Peshitta**).

The primary textual goal is to **strip away later Constantinopolitan/Roman imperial smoothing and post-Second-Temple Masoretic Hebrew standardization**, recovering the earliest shared 1st–5th century textual layer.

---

## 2. Directory Map
- `01_zohrab_grabar_md/` — **Primary Anchor Text.** Clean Unicode Classical Armenian (main text of Zohrab 1805, reproducing Venice MS 1508 from 1319 CE).
- `02_lxx_septuagint_md/` — **Old Testament Greek Witness.** Rahlfs 1935 Septuagint (pre-Masoretic 3rd–2nd c. BCE Greek tradition).
- `03_sblgnt_alexandrian_md/` — **New Testament Greek Baseline.** SBLGNT (reconstructs 2nd–4th c. pre-Constantine Alexandrian papyri and uncials).
- `04_peshitta_syriac_md/` — **Semitic / Aramaic Witness.** Syriac Peshitta (OT & NT). Essential for recognizing Semitic idioms and the earliest *Arm1* (pre-431 CE) Armenian translation layer.
- `05_byzantine_nt_md/` — **Diagnostic Filter ONLY (Do NOT translate from this).** Constantinopolitan Majority Text. Used solely to identify whether a divergence in Zohrab's NT is a post-431 CE Byzantine revision (*Arm2*).
- `00_zohrab_1805_scans/` — **Raw 1805 Venice PDF Scans.** Contains Zohrab's critical apparatus footnotes at the bottom of every page.
- `output_translation/` — Destination for completed chapter translations and textual commentary.

---

## 3. Strict Rules for Handling PDFs & Files
1. **NEVER run OCR or automated text extraction (`pdftotext`, `pypdf` text dump, Tesseract) on `00_zohrab_1805_scans/`.** The 1805 Venice ligatures and double-column footnotes produce corrupted text under OCR.
2. **Visual Footnote Inspection Only:** Only inspect pages in `00_zohrab_1805_scans/` (or `by_book/`) visually when a specific verse exhibits a major textual divergence between Zohrab and SBLGNT/LXX/Peshitta, in order to verify whether Zohrab's bottom apparatus preserves the older *Arm1* reading.
3. **Chapter-by-Chapter Scope:** Always load the matching chapter across the relevant `.md` folders before translating so verse-level alignment is verified.

---

## 4. Textual Decision Hierarchy (How to Resolve Divergences)

### A. Old Testament (`01_zohrab_grabar_md` + `02_lxx_septuagint_md` + `04_peshitta_syriac_md`)
1. **Default Translation Base:** Translate the 5th-century *Grabar* of `01_zohrab_grabar_md` faithfully, recognizing that its syntax reflects the underlying Greek Septuagint and Syriac Peshitta.
2. **Pre-Masoretic Priority:** Where the Septuagint and Zohrab preserve longer, shorter, or structurally distinct readings compared to later Masoretic Hebrew traditions, **retain the Zohrab/LXX reading** and briefly note the divergence.
3. **Arm1 Syriacisms:** Where Zohrab's wording diverges from the Septuagint and aligns with `04_peshitta_syriac_md`, preserve the Zohrab/Syriac reading as an authentic archaic *Arm1* layer and document it in a footnote.

### B. New Testament (`01_zohrab_grabar_md` + `03_sblgnt_alexandrian_md` + `04_peshitta_syriac_md` + `05_byzantine_nt_md`)
Apply this 4-step diagnostic rule to every verse:
1. **Consensus (`Zohrab == SBLGNT`):** High-confidence pre-imperial text. Translate directly from Zohrab *Grabar*.
2. **Byzantine Expansion Check (`Zohrab != SBLGNT` AND `Zohrab == 05_byzantine_nt_md`):**
   - This indicates a post-431 CE Constantinopolitan revision (*Arm2*) that overwrote the older Armenian text.
   - **Action:** Prioritize the earlier **SBLGNT** (and **Peshitta**) reading in the main translation (or bracket the Byzantine expansion), and record the exact Zohrab *Arm2* reading in the textual notes.
3. **Archaic *Arm1* / Old Syriac Witness (`Zohrab != SBLGNT` AND `Zohrab != 05_byzantine_nt_md`, especially if `Zohrab == 04_peshitta_syriac_md`):**
   - This indicates an authentic, unsmoothed 5th-century Armenian/Syriac reading that escaped imperial standardization.
   - **Action:** Retain the **Zohrab** reading in the main translation and highlight its Syriac/pre-Byzantine pedigree in the notes.
4. **Contested Pericopes:** Flag major post-4th-century interpolations (e.g., Mark 16:9–20, John 7:53–8:11, 1 John 5:7–8) with explicit manuscript notes based on SBLGNT, Peshitta, and Zohrab's placement/apparatus.

---

## 5. Linguistic & Stylistic Rules for Classical Armenian (*Grabar*)
- **Prevent Modern Armenian Semantic Drift:** Interpret all vocabulary strictly according to 5th-century Golden Age *Grabar* usage (*Nor Bargirk' Haykazean Lezui*), never modern Eastern or Western Armenian meanings.
- **Preserve *Grabar* & Semitic Idioms:** Retain Hebraic/Aramaic constructions mediated through *Grabar* (e.g., cognate accusatives, parataxis with *և* "and", concrete anthropological terms like *սիրտ* "heart" and *հոգի* "breath/spirit") rather than flattening them into abstract modern theological jargon.
- **Theological & Institutional Terms:** Render institutional terms according to their 1st-century civic/communal sense rather than later Roman ecclesiastical anachronisms (e.g., *եկեղեցի* -> "assembly / congregation" rather than "church"; *երէց / երիցունք* -> "elder / elders" rather than "priest"; *վերակացու / եպիսկոպոս* -> "overseer" rather than "bishop"; *սարկաւագ* -> "servant / minister" rather than "deacon").

---

## 6. Output Format (Per Chapter)
Save each translated chapter to `output_translation/<Book_Name>/Chapter_<XX>.md` using this structure:
1. **Clean Translation:** Verse-numbered (`**1:1** ...`), elevated, literal-idiomatic prose without clutter.
2. **Textual & Philological Apparatus (End of Chapter):** Bullet list of verses where:
   - Zohrab diverges from SBLGNT/LXX or aligns with the Syriac Peshitta.
   - A Byzantine (*Arm2*) expansion was bracketed or noted.
   - A specific 1805 Zohrab PDF page should be visually checked for footnote variants.

---   
   
## 7. Navigating Unsplit 1805 PDF Scans & SQLite Lexicon Data

### A. Visual Footnote Lookup in Unsplit 1805 PDFs (`00_zohrab_1805_scans/`)
- **Never extract text/OCR** from the 1805 PDFs.
- When a verse requires checking Zohrab's critical apparatus footnotes:
  1. Check total pages of the relevant volume (`Zohrab_1805_OT_Vol1_Gen_Ruth.pdf`, `Zohrab_1805_OT_Vol2_Kings_2Macc.pdf`, or `Zohrab_1805_NT.pdf`) using `pdfinfo` or Python (`pypdf`).
  2. Estimate the target page proportionally based on canonical book/chapter position, and render a small 3-page window to `/tmp/` at 180 DPI using `pdftoppm -png -f <start> -l <end> -r 180 <pdf> /tmp/zohrab_check`.
  3. Visually inspect the rendered PNGs—use the **running book/chapter header at the top of each page** to adjust by a few pages if needed, then read the **bottom apparatus footnotes** below the horizontal divider line.
  4. Delete temporary `/tmp/zohrab_check*.png` files after inspecting.

### B. Querying `raw_sources/morphologyLXX.sqlite` for Deep Lexical & Alternate-Text Checks
- Use `02_lxx_septuagint_md/` for normal chapter reading.
- When resolving difficult Greek Septuagint terms, ambiguous syntax, or alternate LXX streams (`Joshua A`, `Judges A`, `Tobit S`, `Daniel/Bel/Susanna` Theodotion), query `lexicon_db/morphologyLXX.sqlite` directly via `sqlite3` or Python:
  - Main columns of interest: `Source` (`'main'` or `'alternate'`), `BookName`, `Chapter`, `Verse`, `FormattedWord`, `Lexeme`, `Morphology`, `LSJContextSpecific`, `BDAGContextSpecific`.
  
--- 
  
## 8. Book-by-Book Session Pacing & Terminology Consistency
- **Chapter-by-Chapter Execution:** Never attempt to translate or output more than **1–2 chapters in a single turn**. For long books (e.g., Genesis, Psalms, Isaiah, Gospels, Acts, Romans), process and write chapters sequentially (`Chapter_01.md`, `Chapter_02.md`, ...) one or two at a time until the entire book is saved in `output_translation/<Book_Name>/`.
- **Book-Level Glossary Log (`output_translation/<Book_Name>/_glossary_notes.md`):** While working through a multi-chapter book, maintain a short `_glossary_notes.md` file in that book's output folder recording recurring proper names, key *Grabar* theological/institutional renderings, and notable *Arm1*/*Arm2* textual decisions so later chapters stay 100% consistent with Chapter 1.
- **Session Reset Hygiene:** Each session covers **one book**. Once all chapters of a book are saved and verified, summarize any major textual findings briefly so the user can commit the book and run `/clear` before starting the next book.

--- 

### Note on `01_zohrab_grabar_md/` File Pairing
- Because of how the source EPUB was structured, most biblical books in `01_zohrab_grabar_md/` span **two consecutive numbered files**:
  1. An opening title / Chapter 1 file bearing the Armenian book title (e.g., `05_ԾՆՈՒՆԴՔ_1.md` for Genesis, `83_ԱՒԵՏԱՐԱՆ_ԸՍՏ_ՄԱՏԹԷՈՍԻ_3.md` for Matthew).
  2. The immediately following `XX_Book_XX.md` file containing the remaining chapters of that book (e.g., `06_Book_06.md` for Genesis 2–50, `84_Book_84.md` for Matthew 2–28).
- Always check both the titled file and its following `Book_XX.md` companion when reading a book.

### Note on `lexicon_db/morphologyLXX.sqlite.7z`
- The SQLite database is stored compressed at `lexicon_db/morphologyLXX.sqlite.7z`.
- Before running any `sqlite3` or Python lexical queries, unpack it once locally via `7z x lexicon_db/morphologyLXX.sqlite.7z -olexicon_db/` (the extracted `.sqlite` file is git-ignored so it will not bloat commits).


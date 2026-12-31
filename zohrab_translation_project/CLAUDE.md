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
- **Pacing (changed by the user, December 2026):** the 1–2 chapter limit and the `/clear` between books are lifted; work straight through the whole Bible. Still load every chapter fresh from disk before translating it, and never translate from memory or from a summary. For long books (e.g., Genesis, Psalms, Isaiah, Gospels, Acts, Romans), process and write chapters sequentially (`Chapter_01.md`, `Chapter_02.md`, ...) one or two at a time until the entire book is saved in `output_translation/<Book_Name>/`.
- **Book-Level Glossary Log (`output_translation/<Book_Name>/_glossary_notes.md`):** While working through a multi-chapter book, maintain a short `_glossary_notes.md` file in that book's output folder recording recurring proper names, key *Grabar* theological/institutional renderings, and notable *Arm1*/*Arm2* textual decisions so later chapters stay 100% consistent with Chapter 1.
- **At the end of each book:** check that every chapter and verse is present (`python3 tools/check.py Genesis` lists gaps in verse numbers, Zohrab notes not cited, and missing Scan lines), bring `_glossary_notes.md` up to date, and go on to the next book. Commit only when the user asks.

--- 

### Note on `01_zohrab_grabar_md/` File Pairing
- Because of how the source EPUB was structured, most biblical books in `01_zohrab_grabar_md/` span **two consecutive numbered files**:
  1. An opening title / Chapter 1 file bearing the Armenian book title (e.g., `05_ԾՆՈՒՆԴՔ_1.md` for Genesis, `83_ԱՒԵՏԱՐԱՆ_ԸՍՏ_ՄԱՏԹԷՈՍԻ_3.md` for Matthew).
  2. The immediately following `XX_Book_XX.md` file containing the remaining chapters of that book (e.g., `06_Book_06.md` for Genesis 2–50, `84_Book_84.md` for Matthew 2–28).
- Always check both the titled file and its following `Book_XX.md` companion when reading a book.

### Note on `lexicon_db/morphologyLXX.sqlite.7z`
- The SQLite database is stored compressed at `lexicon_db/morphologyLXX.sqlite.7z`.
- Before running any `sqlite3` or Python lexical queries, unpack it once locally via `7z x lexicon_db/morphologyLXX.sqlite.7z -olexicon_db/` (the extracted `.sqlite` file is git-ignored so it will not bloat commits).

### Note on tooling
- There is a Python environment ../.bible in the parent directory that can be freely used to install any new modules required.
- If system-wide tools are required, do not hesitate to ask.

---

## 9. Additions of December 2026 (these take precedence over older wording above)

### A. Loading a chapter
- `python3 tools/load.py Genesis 4` prints the Armenian chapter, Zohrab's footnotes to it, and every Greek and Syriac witness. `python3 tools/load.py Genesis intro` prints the Armenian introduction. `tools/books.py` holds the book names, order and output folders (`output_translation/OT_01_Genesis/`, `NT_01_Matthew/`, `AP_01_Sirach/`).
- Introductions go in `Chapter_00_Introduction.md` of the book. They are later than the biblical text and are not evidence for it.

### B. Zohrab's footnotes and signs
- His footnotes are already in the digital text as `[1]`–`[13116]`. Use them for every chapter. *Ոմանք* = some copies, *Այլք* = others, *Բազումք* = many, *Յօրինակին* = in the base manuscript, *Ոսկան* = Oskan's 1666 edition.
- A note's marker can sit on the wrong verse: note 21 is attached to Gen 3:12 but the printed page keys it to 3:21. If a note's words do not occur in its verse, find the verse where they do, and check the scan if doubt remains.
- `※` is Origen's asterisk (Zohrab explains it in his preface): words added to the Greek from the Hebrew. Report it wherever it appears. Agreement with the Syriac under an asterisk is **not** *Arm1* evidence.
- Agreement with the Syriac against Rahlfs can also come from other Greek manuscripts, which this project does not have. Say "agrees with the Syriac"; call it *Arm1* only when the wording itself is Syriac-like.

### C. Scans
- **Read the printed page of every chapter, without exception** (user's instruction). The digital texts contain transcription errors. `python3 tools/scan.py <scratch folder> 5 6` renders printed pages 5 and 6 (appendix: `a13`); look at them, compare them with the digital text, and follow the page where they differ. Check numbers, names, signs (`※`), verse numbers and footnotes with special care. The digital text sometimes puts the reading of a footnote into the text itself (4 Kingdoms 23:7, 23:8, 23:11): whenever a note repeats the words of its verse exactly, enlarge that place on the page. End each chapter's notes with a **Scan** line that says which pages were read and what differed. Never write that a page was read when it was not. This replaces the "only when a verse diverges" rule in §3 and §7A; OCR stays forbidden.
- The Greek and Syriac files have no scans here. If a Greek or Syriac reading looks odd, say so instead of building on it.
- Use `Zohrab_1805_OneVolume_1/2/3` first: they are the printing behind the digital text. PDF page = printed page + 16 (part 1), − 392 (part 2), − 648 (part 3, NT), + 188 (part 3, appendix). Opening pages of all books are in `output_translation/00_Front_Matter/_glossary_notes.md`.

### D. Added witnesses
- Greek second forms: `06a_Joshua_A`, `07a_Judges_A`, `27a_Daniel_Theodotion`, `73a_Bel_Theodotion`, `75a_Susanna_Theodotion`, `88a_Tobit_S`. Main Greek files now carry Rahlfs verse labels (letters included).
- Syriac `OT_40`–`OT_58`: the books outside the Hebrew canon.
- Syriac `NT_23`–`NT_27` (2 Peter, 2–3 John, Jude, Revelation) are a later version, not the original Peshitta. **Never** *Arm1* evidence.
- `raw_sources/supplementary/`: Old Syriac Gospels (scans), Latin 4 Ezra, Euthaliana, Greek Acts of John.
- `raw_sources/critical_editions/` (not in git): the large Cambridge Septuagint (Brooke–McLean, Genesis to Tobit), Field's Hexapla, Holmes–Parsons 3–5, Ceriani's facsimiles of the Peshitta codex 7a1 (whole Old Testament, 703 pages) and of the Syro-Hexapla (550 pages, the later books: Psalms to the Prophets; its margins carry Aquila, Symmachus and Theodotion). Read the pages as pictures. **Check the Cambridge apparatus before calling a reading Syriac or "not in the Greek".** 𝔄 = Armenian (𝔄-ed = Zohrab's text, 𝔄-codd = his notes); b, o, c₂, e₂ = "Lucianic"; A, c, x = often Hexaplaric (words added from the Hebrew); α′ σ′ θ′ = Aquila, Symmachus, Theodotion. Text page = PDF page + 646 (1_4), − 16 (2_1 Samuel), + 188 (2_2 Kings). Render: `pdftoppm -png -singlefile -gray -r 165 -x 120 -y 130 -W 1130 -H 1430 -f N -l N <pdf> <out>`.
- `raw_sources/critical_editions/CATSS_lxxvar/` (not in git; non-commercial, never commit): Greek variants as text. `0-Explan.htm` and `0-betacode.txt` explain the format. Use it above all where the Cambridge edition stops: Job, Psalms (`3Poetic/`), Minor Prophets, Baruch, Lamentations, Letter of Jeremiah, part of Isaiah (`4Prophets/`), 1–2 Maccabees, Wisdom, Judith, Tobit (`5Apocrypha/`), 3–4 Maccabees (`new/`), 1 Esdras (`old/1esd.953`). Not covered: Chronicles, Proverbs, Ecclesiastes, Song, Jeremiah, Ezekiel, Daniel, Sirach.
- The Dead Sea Scrolls are for comparison only and never decide a reading (user's instruction). The Syriac is not automatically the older witness either (see Deut 32:8).
- What could not be obtained: `output_translation/00_Front_Matter/_sources_not_available.md`.
- 3 Corinthians: the papyrus itself (Bodmer X) is in `raw_sources/Corinthians 3/` (scans) and `raw_sources/supplementary/3_Corinthians_Bodmer_X_transcription_from_scans.md` (transcription read from them, with the page order). Use these as the Greek witness. `3_Corinthians_Bodmer_X_UNVERIFIED.txt` does not reproduce the papyrus: never cite it.

### E. Material Zohrab doubted
- Everything he considered suspicious goes at the end of the appendix (`AP_*`) with a flag at the top of the file: `> **Flag:** ...reason...`. The user has decided to keep all of it (31 December 2026). This includes Revelation (his place for it: after Philemon) and Sirach.

---

## 10. Revision of 31 December 2026 (takes precedence over everything above)

The checklist and its state are in `REVISION_PLAN.md`. Follow it in order.

### A. What is translated
1. The reference is the Classical Armenian Bible, as early as its own copies let us see it. Zohrab's printed text is the way to it, not the authority.
2. **The Armenian text is never replaced by the Greek or the Syriac.** §4B.2 is cancelled: a reading shared with the Byzantine text is translated like any other. No brackets in the text.
3. Where the Armenian copies differ, the Greek and the Syriac help to tell the older Armenian reading. Take the reading of the other copies when it has good support among them (*Այլք*: all the others against the base manuscript; *Բազումք*: more than half) **and** the base manuscript stands alone against the Greek and the Syriac, or has an addition they lack.
4. With only *Ոմանք* (some) behind it, take the other reading only if the base has an evident slip (one or two letters, or no sense), or an addition that neither SBLGNT nor the Syriac has.
5. **Agreement with the Greek is not enough.** Where the base agrees with the Syriac, or is hard but makes sense, the other copies may have been corrected to the Greek: keep the base (Psalm 15:2).
6. One copy, or Oskan alone, is not enough. Keep the base manuscript in Revelation unless it has an evident slip. When in doubt, keep the base.
7. Read the Armenian of the verse and of the note before changing anything (our English notes sometimes say "some" where Zohrab has "others").
8. Every change is noted in the chapter: "Many copies are followed; the base manuscript has …".

### B. Style (one for the whole Bible)
- Speech: a colon and a capital letter, no quotation marks ("And he says: Come"), as in the gospels. The Armenian has no quotation marks.
- Close to the Armenian, but English: mend what is only clumsy ("they left the nets, went after him" -> "they left the nets and went after him"). Keep "And", the historic present, doubled verbs and concrete words.
- One form for each name and each recurring term: the list is made before the style work begins, in `output_translation/00_Front_Matter/_style_list.md`.

### C. The text-only edition
- `scriptures/` is made from `output_translation/` by `python3 tools/distil.py`. Correct the academic text and run the script again; never edit the book files in `scriptures/`. Only `scriptures/Postface.md` is written by hand.

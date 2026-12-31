# Helpers for reading pages and writing chapters

Run from the project root. First: `export ZS=<scratchpad folder>`.

- `python3 tools/scan.py $ZS 528 529`: render printed pages (two per process).
- `python3 tools/page/crop.py 528`: cuts to `p528_1`–`_4` (columns) and `_5` (footnotes); `top.py`: `p528T` (top lines). Odd pages also `lc.py` (`p…La`, `p…Lb`: left column from the edge) and `mg.py` (`p…M`: left margin; only pages 393–648).
- `python3 tools/page/z.py p528_1,x1,y1,x2,y2`: enlarged strip in `z1.png`.
- `bash tools/page/hp.sh 4 128`: apparatus of Holmes–Parsons vol. 4, PDF page 128, to `hp128.png`; `hh.py 180 240`: page headers to `hq.png`. Isaiah ends at PDF 128; Jeremiah 13 is at 180, 36 at 240; Lamentations about 300; Ezekiel 20 at 360, 44 at 425, end at 438; Daniel (Theodotion) 453–510, chapter by chapter in its glossary. `hh5.py`: the same page headers for vol. 5 (Susanna 129, Three Children 134, Bel 138). Sirach in vol. 5 begins at PDF 172; its page list is in the glossary of `AP_01_Sirach`.
- `. tools/page/write.sh output_translation/OT_31_Hosea Hosea`, then `W 1 <<'E' … E`: writes `Chapter_01.md`. `@v ` at line start = verse; `- @v ` = note; `@H` = heading of the apparatus.
- Load the chapter with `tools/load.py` in the same session, before writing it.
- `zg.py <Book> <chapter> [all]` — variants of the Göttingen Septuagint (CATSS) for the Twelve Prophets. For Joel only the apparatus exists, without the running text. By default it lists the entries that cite the Armenian, the Hebrew, the Lucianic copies or a sign of Origen; `all` lists every one.
- `nt.py <Book> <chapter>`: New Testament: Armenian, Zohrab's notes, SBLGNT, the Byzantine differences as `[SBL -> Byz]`, and the Peshitta.
- `os.py <first> <last>`: English of the Old Syriac Gospels (Burkitt), by PDF page; only odd pages have text. First page of each chapter:
  - Matthew: 1 at 27, 27 at 189, 28 at 197.
  - Mark: 9 at 225, 10 231, 11 239, 12 243, 13 249, 14 253, 15 261, 16 267.
  - Luke: 1 271, 2 277, 3 285, 4 291, 5 295, 6 301, 7 307, 8 313, 9 327, 10 337, 11 343, 12 355, 13 363, 14 369, 15 375, 16 381, 17 387, 18 393, 19 401, 20 407, 21 415, 22 421, 23 431, 24 439.
  - John: 1 449, 3 455, 4 461, 5 467, 7 489, 8 497, 9 503, 10 509, 11 513, 12 521, 13 527, 14 533, 15 537, 16 541, 17 545, 18 547, 19 551, 20 555, 21 557.
- Zohrab's notes with *պակասի* / *պակասէր* ("is / was lacking"): only the words set in the **small type** of his own remarks are lacking; the words in text type beside them show the place. `load.py` marks the small type as ‹ › where the source has kept it; where nothing is marked, enlarge the note on the page.

# Helpers for reading pages and writing chapters

Run from the project root. First: `export ZS=<scratchpad folder>`.

- `python3 tools/scan.py $ZS 528 529`: render printed pages (two per process).
- `python3 tools/page/crop.py 528`: cuts to `p528_1`–`_4` (columns) and `_5` (footnotes); `top.py`: `p528T` (top lines). Odd pages also `lc.py` (`p…La`, `p…Lb`: left column from the edge) and `mg.py` (`p…M`: left margin; only pages 393–648).
- `python3 tools/page/z.py p528_1,x1,y1,x2,y2`: enlarged strip in `z1.png`.
- `bash tools/page/hp.sh 4 128`: apparatus of Holmes–Parsons vol. 4, PDF page 128, to `hp128.png`; `hh.py 180 240`: page headers to `hq.png`. Isaiah ends at PDF 128; Jeremiah 13 is at 180, 36 at 240; Lamentations about 300; Ezekiel 20 at 360, 44 at 425, end at 438; Daniel (Theodotion) 453–510, chapter by chapter in its glossary. `hh5.py`: the same page headers for vol. 5 (Susanna 129, Three Children 134, Bel 138).
- `. tools/page/write.sh output_translation/OT_31_Hosea Hosea`, then `W 1 <<'E' … E`: writes `Chapter_01.md`. `@v ` at line start = verse; `- @v ` = note; `@H` = heading of the apparatus.
- Load the chapter with `tools/load.py` in the same session, before writing it.
- `zg.py <Book> <chapter> [all]` — variants of the Göttingen Septuagint (CATSS) for the Twelve Prophets. For Joel only the apparatus exists, without the running text. By default it lists the entries that cite the Armenian, the Hebrew, the Lucianic copies or a sign of Origen; `all` lists every one.

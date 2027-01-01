# How to correct the text and make the books again

All commands are run from the root of the project.

## What is needed
- Python 3.12 or later: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`. Use `.venv/bin/python` for the book scripts; the others run with any Python 3.
- Poppler (`pdftoppm`, `pdftotext`, `pdfimages`).
- A TeX Live with LuaLaTeX, in the `PATH` or in `~/.local/texlive-bible`. Packages: geometry, babel (with British English), fontspec, microtype, xcolor, graphics, tools (multicol), eso-pic, etoolbox, enumitem, fancyhdr, hyperref, bookmark, hyperxmp. The typefaces are in `tools/book/fonts/`.
- 7-Zip, only for the Greek lexicon: `7z x sources/lexicon/morphologyLXX.sqlite.7z -osources/lexicon/`

## From a correction to the books
1. Correct the chapter in `translation/`.
2. `python3 tools/check.py Genesis`: verses and notes complete?
3. `python3 tools/distil.py`: makes `scriptures/` again.
4. `python tools/book/build.py`: the plain edition (a few minutes). `--illustrated`: the illustrated edition. `pdf --only 01_Genesis`: a quick proof in `build/`. `pdf --plain`: white pages, for a printer.
5. `python tools/book/check.py`, and the same with `--illustrated`: compares both books with `scriptures/`, letter by letter.

`build/` holds working files and can be deleted at any time. The first run after that takes about a minute longer, because LuaTeX reads the typefaces again.

## The last page: downloads, suggestions, donations
Text and addresses are in `tools/book/support.py`; the README has them too, and the build stops if the addresses differ. After a change of address run `python tools/book/support.py` (needs qrencode), which makes the QR codes in `images/support/` again. The card link in the books leads to the section "Support this work" of the README: keep that heading. The link to Polar stands only there, with its own QR code (`POLAR` in `support.py`); it must be a permanent *Checkout Link*, not the address of an open checkout, which expires after a day.

## Pictures
Each line of `tools/book/pictures.tsv` is one picture: where it stands, how it is cropped, its title, manuscript, file, licence, and the name of the original file. The words about each manuscript are in `tools/book/pictures.py`. Crops are given as parts of the whole picture, so a picture can be replaced by a larger copy without changing them.

## The scripts
| Script | What it does |
|---|---|
| `tools/load.py` | prints a chapter in all witnesses |
| `tools/scan.py` | renders printed pages of Zohrab |
| `tools/check.py` | checks the chapters of a book |
| `tools/distil.py` | makes `scriptures/` out of `translation/` |
| `tools/books.py` | names, order and witnesses of the books |
| `tools/page/` | helpers for reading pages and apparatus |
| `tools/book/` | makes and checks the books |

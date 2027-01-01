# Instructions for work on this Bible

The one set of rules for this project. It replaces all earlier prompts, which contradicted each other in places; they can be read in the Git history.

## 1. Aim
A faithful translation of the **Classical Armenian (Grabar) Bible** of the 5th century, as early as its own copies let us see it. The way to it is the edition of Y. Zohrab (Venice, 1805), which prints one manuscript of 1319 and gives the differences of his other copies in 13,116 notes. Zohrab's printed text is the way to the Armenian Bible, not the authority.

It is not an attempt to restore the Hebrew, the Greek or the Syriac.

## 2. Where things are
| Folder | Content |
|---|---|
| `translation/` | The academic edition: every chapter with its notes. **The only place where the text is corrected** |
| `scriptures/` | The text alone, made by `tools/distil.py`. Never edit it, except `Postface.md`, which is written by hand |
| `books/` | The finished PDFs and ePubs, made by `tools/book/build.py`. Never edit them |
| `sources/` | Armenian, Greek, Syriac, Latin, lexicon. What each file is: `docs/sources.md` |
| `images/` | Pictures of the illustrated edition; choice, crop and place in `tools/book/pictures.tsv` |
| `docs/` | Sources, style list, how to rebuild, prompts |

Folders in `translation/`: `OT_01_Genesis` … `NT_26_Philemon`, then `AP_*`, the appendix: all that Zohrab doubted, Sirach and Revelation included, each with a **Flag** at the top. `Chapter_00_Introduction.md` holds the Armenian introduction; it is later than the biblical text and no evidence for it. `tools/books.py` lists names, order and witnesses.

## 3. Working on a chapter
1. **Load it from disk, in the same session:** `python3 tools/load.py Genesis 4` (or `Genesis intro`) prints the Armenian, Zohrab's notes and every Greek and Syriac witness. Never translate or correct from memory or from a summary. This was done several times and produced errors each time.
2. **Look at the printed page:** `python3 tools/scan.py <scratch folder> 5 6` renders printed pages (appendix: `a13`). The digital text has transcription errors; where page and digital text differ, follow the page. Check numbers, names, signs (`※`), verse numbers and footnotes with special care. If a note repeats the words of its verse exactly, enlarge the place: the digital text sometimes puts the reading of a note into the text (4 Kingdoms 23:7, 23:8, 23:11).
3. Read the book's `_glossary_notes.md` and `docs/style_list.md` before writing; keep both up to date.
4. Write one or two chapters at a time. At the end of a book run `python3 tools/check.py Genesis` (gaps in verses, notes not cited, missing Scan line).
5. **Never run OCR on Zohrab's scans,** and do not trust text layers: read the pages as pictures.
6. Never write that a page was read when it was not.

Opening pages of all books: `translation/00_Front_Matter/_glossary_notes.md`. Helpers for cutting and enlarging pages: `tools/page/README.md`.

## 4. Zohrab's notes and signs
- *Ոմանք* = some copies (two, up to about half); *Բազումք* = many (more than half); *Այլք* = all the others against the base manuscript; *Օրինակ մի* = one copy; *Յօրինակին* = in the base manuscript (a slip he corrected from the others); *Ոսկան* = Oskan's edition of 1666.
- A note can hang on the wrong verse: note 21 is attached to Genesis 3:12, but the page keys it to 3:21. If its words do not occur in the verse, find the verse where they do.
- In notes on words "lacking" or "added", only the words in the small type of Zohrab's own remarks are meant; `load.py` marks them ‹ ›.
- `※` is Origen's asterisk: words added to the Greek from the Hebrew. Report it wherever it stands. Agreement with the Syriac under an asterisk is no evidence for the first Armenian translation.

## 5. Which reading is translated
1. **The Armenian is never replaced by the Greek or the Syriac,** not even where it agrees with the later Byzantine text. No brackets in the text.
2. Where the Armenian copies differ, the Greek and the Syriac help to tell the older Armenian reading. Take the reading of the other copies when it has good support (*Այլք*, *Բազումք*) **and** the base manuscript stands alone against the Greek and the Syriac, or has an addition they lack.
3. With only *Ոմանք* behind it, take the other reading only if the base has an evident slip (one or two letters, or no sense), or an addition that neither the SBLGNT nor the Syriac has.
4. **Agreement with the Greek is not enough.** Where the base agrees with the Syriac, or is hard but makes sense, the other copies may have been corrected to the Greek: keep the base (Psalm 15:2).
5. One copy, or Oskan alone, is not enough. In Revelation keep the base manuscript unless it has an evident slip. **When in doubt, keep the base.**
6. Read the Armenian of verse and note before changing anything; the English notes sometimes say "some" where Zohrab has "others".
7. Note every change in the chapter: "Many copies are followed; the base manuscript has …".
8. Longer, shorter or differently ordered text than the later Hebrew is kept as the Armenian has it. Contested passages (Mark 16:9–20, John 7:53–8:11, John 5:4, 1 John 5:7) are treated as the Postface says, with a note.

## 6. How far the other witnesses prove anything
- **First Armenian translation (*Arm1*, largely from Syriac) and revision after the Greek (*Arm2*).** Say "agrees with the Syriac"; say *Arm1* only when the wording itself is Syriac-like. Agreement with the Syriac against Rahlfs can also come from Greek manuscripts.
- **Check the Cambridge Septuagint (Genesis to Tobit), Holmes–Parsons or CATSS before calling a reading Syriac or "not in the Greek".** Sigla and page numbers: `docs/sources.md`.
- The Syriac of 2 Peter, 2–3 John, Jude and Revelation is a later version: never *Arm1* evidence. The Syriac is not always the older witness either (Deuteronomy 32:8).
- The Byzantine New Testament only shows where the Armenian follows the later Greek text.
- The Dead Sea Scrolls are for comparison and never decide a reading.
- 3 Corinthians: the Greek witness is Papyrus Bodmer X (`sources/greek/papyrus_bodmer_x/`).
- If a Greek or Syriac digital reading looks odd, say so; do not build on it.

## 7. Language
These hold for any target language:
- Words have their 5th-century meaning, never the modern Armenian one.
- Keep what is Semitic or Armenian in the thought: doubled verbs, "and" at the head of sentences, concrete words (*սիրտ* heart, *հոգի* spirit), the change from past to present in a story.
- Offices are named by what they were: *եկեղեցի* assembly (not church), *եպիսկոպոս* overseer (not bishop), *երէց* elder (not priest), *սարկաւագ* servant, attendant (not deacon).
- Mend only what is clumsy, not what is foreign.

For the English:
- Speech after a colon, with a capital letter and no quotation marks: "And he says: Come".
- "You" throughout. British spelling. One form for each name and recurring term: `docs/style_list.md`.

## 8. Form of a chapter file
`translation/<Book>/Chapter_<NN>.md`:
1. `# Genesis 4`, then `## Translation` with verses as `**4:1** …`, without signs or brackets other than `※`.
2. `## Textual & Philological Apparatus`: a list by verse of readings chosen, differences from the Greek and Syriac, Zohrab's notes with their numbers `[123]`, and doubtful renderings.
3. A last line `- **Scan:**` saying which printed pages were read and what differed.

## 9. After a correction
`python3 tools/distil.py`, then build and check the books: `docs/rebuild.md`. If a rule changes, change it here, and in `scriptures/Postface.md` if readers are told of it.

## 10. Git
Commit and push only when the user asks. No file over 100 MB. Before adding a source, record it in `docs/sources.md` with its origin and terms.

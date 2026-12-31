# Revision plan

The rules are in `CLAUDE.md`, section 10. Tick a line only when it is finished and checked.

## 1. Readings (in the existing translation)
- [x] New Testament and Revelation (31 December 2026): 191 pairs of brackets removed (with 4 Kingdoms); 37 places changed to the reading of other Armenian copies.
- [x] Daniel 9:26: double brackets removed.
- [x] Old Testament, book by book: read every note with "others", "many", "margin", and "some" where the base has a slip; read the Armenian; change the text by the rule; note it.
  - [x] Genesis  - [x] Exodus  - [x] Leviticus  - [x] Numbers  - [x] Deuteronomy
  - [x] Joshua  - [x] Judges  - [x] Ruth  - [x] 1 Kingdoms  - [x] 2 Kingdoms  - [x] 3 Kingdoms  - [x] 4 Kingdoms
  - [x] 1 Chronicles  - [x] 2 Chronicles  - [x] 1 Ezra  - [x] 2 Ezra  - [x] Nehemiah  - [x] Esther  - [x] Judith  - [x] Tobit
  - [x] 1 Maccabees  - [x] 2 Maccabees  - [x] 3 Maccabees
  - [x] Psalms  - [x] Proverbs  - [x] Ecclesiastes  - [x] Song of Songs  - [x] Wisdom  - [x] Job
  - [x] Isaiah  - [x] Hosea  - [x] Amos  - [x] Micah  - [x] Joel  - [x] Obadiah  - [x] Jonah  - [x] Nahum  - [x] Habakkuk  - [x] Zephaniah  - [x] Haggai  - [x] Zechariah  - [x] Malachi
  - [x] Jeremiah  - [x] Baruch  - [x] Lamentations  - [x] Daniel  - [x] Ezekiel
- [x] Appendix: Sirach, 3 Ezra, Prayer of Manasseh, 3 Corinthians, Rest of John.
- [x] New Testament, second look: notes with "some" where the base may have a slip and the note does not name the Greek or the Syriac (the first pass searched only the notes that do).

Known candidates: Exodus 7:17, 8:23; Leviticus 18:8, 22:28, 25:16, 26:7; Numbers 1:41, 3:10, 28:26; Joshua 7:15; 1 Kingdoms 26:3, 30:1; 2 Kingdoms 2:3; 3 Kingdoms 7:12, 12:31, 22:10; 1 Chronicles 22:10, 28:13; 2 Chronicles 10:7, 20:22; Nehemiah 6:8; Psalm 113:9.

## 2. Style list
- [x] `output_translation/00_Front_Matter/_style_list.md`: rules, terms and names; the glossaries were brought into line for the main terms.

## 3. Style
- [x] Speech in one form (colon and capital letter, no quotation marks).
- [x] Names and terms by the list, checked against the Armenian word verse by verse.
- [x] Clumsy English: found by searches (verbs without "and", ", says", "thou" in 2–3 Maccabees) and mended. **Not** a fresh reading of every verse; random samples were read afterwards.

## 4. Checks
- [x] Every chapter and verse present (`tools/check.py`, and a comparison of the verse numbers with the Armenian).
- [x] Consistency: the terms of the list searched through the whole Bible, also where the Armenian word carries a stress mark inside.

## 5. Project two: the Scriptures alone
- [x] `scriptures/`: one file for each of 79 books, and `Complete_Bible.md`. Made by `python3 tools/distil.py`; correct the text in `output_translation/` and run it again, never by hand in `scriptures/`. Every verse was compared with the academic text by program: none is missing or changed.
- [x] `scriptures/Postface.md` (written by hand; the script only copies it).

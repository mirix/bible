# Prompt: translate into another language

Read `CLAUDE.md` and `docs/style_list.md`. We are going to translate this Bible into <language>, **from the Armenian**, not from the English.

**Before the first chapter**
1. Make the folder `translation_<code>/` with the same book folders. Leave `translation/` as it is.
2. Write `docs/style_list_<code>.md`: the same terms and names as in the English list, with their form in <language>, and the rules of style that take the place of the "For the English" part of `CLAUDE.md` section 7 (speech, pronouns of address, spelling, names). Show it to me before going on.

**Each chapter**
1. Load it with `tools/load.py`. Translate the Armenian.
2. Then read the English chapter with its notes. The choice of readings there is binding, and the printed page has already been compared (see its Scan line); look at the page again only where something is doubtful.
3. Where your translation and the English differ in meaning, go back to the Armenian. If the English is wrong, tell me.
4. Save the chapter in the same form. Notes: <translate them / only the text / only those that explain a choice>.

**Each book:** check that no verse is missing, and that names and terms follow the list.

**Scripts.** `tools/check.py` and `tools/distil.py` read `translation/`, and `distil.py` and `tools/book/build.py` contain English titles and headings. Make versions for <language> when the first book is finished, and try them on that book. The postface has to be translated and adapted, not only copied.

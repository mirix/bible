# Sources

What each file in `sources/` and `images/` is, where it comes from, what it was used for, and on what terms.

## Armenian (`sources/armenian/`)
| File | What it is | Origin |
|---|---|---|
| `text/` | Zohrab's Bible (Venice, 1805) as text: introductions, Scripture, appendix and his 13,116 notes. Most books take two files: introduction and book (`tools/books.py` knows which) | made from `Zohrab_1805.epub` |
| `Zohrab_1805.epub` | the digital edition itself. Its markup also keeps Zohrab's small type | digital library edition; the file calls the work free of known copyright |
| `scans/Zohrab_1805_OneVolume_1`–`3` | the printed pages (one-volume printing, copy of the University of North Carolina), the printing behind the digital text. In three parts, because of GitHub's limit for files | Internet Archive, `astuatsashunchma00zohr` |
| `scans/Zohrab_1805_FourVolumes_cited_pages.pdf` | 13 pages of the four-volume printing, cited in the notes | Internet Archive, `OldTestamentInClassicalArmenian`, `…-2`, `…-3`, `armenian_zohrab_nt` |

PDF page = printed page + 16 (part 1), − 392 (part 2), − 648 (part 3, New Testament), + 188 (part 3, appendix).

## Greek (`sources/greek/`)
| File | What it is | Origin and terms |
|---|---|---|
| `septuagint/` | Rahlfs, *Septuaginta*, 1935. Second forms: `06a` Joshua A, `07a` Judges A, `27a` `73a` `75a` Daniel, Bel and Susanna in Theodotion's version, `88a` Tobit S | `accordbible/accord-rahlfs-septuagint` (GitHub) and the lexicon database below |
| `sblgnt/` | *The Greek New Testament: SBL Edition*, 2010 | `Faithlife/SBLGNT` (GitHub), with its own licence |
| `byzantine/` | the Byzantine text of the New Testament; for comparison only | `byztxt/byzantine-majority-text` (GitHub) |
| `critical_editions/Brooke_McLean_*` | the large Cambridge Septuagint, Genesis to Tobit, 1906–1940 | scans |
| `critical_editions/Field_Hexapla_*` | F. Field, *Origenis Hexaplorum quae supersunt*, 1875 | scans |
| `critical_editions/Holmes_Parsons_3`–`5` | *Vetus Testamentum Graecum*, 1798–1827. Reduced to 300 dpi and cut into parts | scans |
| `catss_variants/` | Septuagint variants as text (CATSS). Complete but for six old files that the server did not deliver (Habakkuk, Jonah, Nahum, Zephaniah, Numbers 24–36); newer files cover these books | http://ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxvar/ . **Own terms:** not commercial, controlled access, name the source (`0-readme.txt`, `0-user-declaration.txt`) |
| `papyrus_bodmer_x/` | photographs of 3 Corinthians in Greek, and our transcription | Bodmer images |
| `Acts_of_John_Bonnet.xml` | the Greek *Acts of John*, ed. M. Bonnet, 1898 | `OpenGreekAndLatin/First1KGreek` (GitHub) |

### Finding pages and reading signs
- **Parts of a scan:** the page numbers in the notes are those of the *whole* scan. `Holmes_Parsons_4_pp001-….pdf` begins with page 1, the next part with the number in its name. The helpers in `tools/page/` find the part themselves.
- **Cambridge:** text page = PDF page + 646 (part 1.4), − 16 (2.1 Samuel), + 188 (2.2 Kings), − 16 (3.1). 𝔄 = the Armenian (𝔄-ed = Zohrab's text, 𝔄-codd = his notes); b, o, c₂, e₂ = "Lucianic"; A, c, x = often Hexaplaric; α′ σ′ θ′ = Aquila, Symmachus, Theodotion.
- **Holmes–Parsons:** page lists are in the glossaries of the books and in `tools/page/README.md`.
- **CATSS:** the format is explained in `0-Explan.htm` and `0-betacode.txt`. Use it where the Cambridge edition stops: Job, Psalms, the Twelve, Baruch, Lamentations, Letter of Jeremiah, part of Isaiah, 1–4 Maccabees, Wisdom, Judith, Tobit, 1 Esdras. It lacks Chronicles, Proverbs, Ecclesiastes, Song, Jeremiah, Ezekiel, Daniel and Sirach.

## Syriac (`sources/syriac/`)
| File | What it is | Origin and terms |
|---|---|---|
| `peshitta/` OT 01–39, NT 01–22 | the Peshitta | `Jossifresben/aramaic-root-atlas` (GitHub) |
| `peshitta/` OT 40–58 | the books outside the Hebrew canon | the electronic Leiden Peshitta: W. Th. van Peursen, G. J. Veldman, C. Sikkel, H. Vlaardingerbroek, D. Roorda, *ETCBC/peshitta*, doi 10.5281/zenodo.1464757. **CC BY-NC 4.0** |
| `peshitta/` NT 23–27 | 2 Peter, 2–3 John, Jude, Revelation: a **later** version, not the original Peshitta | `ETCBC/syrnt`, from the SEDRA database of G. A. Kiraz and J. W. Bennett; Revelation 22:21 from the Digital Syriac Corpus, no. 145, CC BY |
| `old_syriac_gospels/Burkitt_1904_1.pdf` | F. C. Burkitt, *Evangelion da-Mepharreshe*, vol. 1 | Internet Archive, `cu31924092359680` |
| `ceriani/Ceriani_Peshitta_7a1_*` | facsimile of the oldest complete Peshitta codex (Ambrosianus 7a1), 703 pages. **Not yet used for the notes**; kept for checking the Syriac | scans, reduced |
| `ceriani/Ceriani_Syro-Hexapla_*` | facsimile of the Syro-Hexapla, 550 pages, Psalms to the Prophets; its margins carry Aquila, Symmachus and Theodotion. **Not yet used directly**: where the notes cite the Syro-Hexapla it is through the Greek editions | scans, reduced |

## Latin (`sources/latin/`)
| File | What it is | Origin |
|---|---|---|
| `Fourth_Ezra_Bensly_1895.pdf` | 4 Ezra in Latin, for 3 Ezra | Internet Archive, `textsandstudies203unknuoft` |
| `Tyconius_Texts_and_Studies_3.pdf` | Tyconius, *Book of Rules*, and the Euthaliana (Isaiah 19:2) | Internet Archive, `textsandstudiesc03robiuoft` |

## Lexicon (`sources/lexicon/`)
`morphologyLXX.sqlite.7z`: every word of the Septuagint with its form, lexeme and meaning. Unpack it with `7z x sources/lexicon/morphologyLXX.sqlite.7z -osources/lexicon/`. Table `morphology`; useful columns `Source` (`main`, `alternate`), `BookName`, `Chapter`, `Verse`, `VerseRahlfs`, `FormattedWord`, `Lexeme`, `Morphology`, `Interlinear`.

## Pictures (`images/`)
115 miniatures and the binding of Walters W.539 for the cover. `tools/book/pictures.tsv` gives for each the title, manuscript, original file name and licence. 104 come from Wikimedia Commons, one and the binding from the Walters Art Museum, ten from L. A. Durnovo, *Armenian Miniatures*, 1961. Seventeen very large photographs were reduced to 5,000 pixels; the others are unchanged.

## Terms
`LICENSE-BOOK.md` (CC BY-SA 4.0) covers the translation, its notes and the design of the books; `LICENSE-CODE.md` (GPL 3) the scripts. **They do not cover the sources and the photographs**, which keep the terms of their owners. Old works are in the public domain, but the terms of these have not yet been settled with the holders: the CATSS files, the photographs of Papyrus Bodmer X, and the ten pictures from Durnovo. Anything to which a holder objects will be removed.

## Known, but not obtained
| Source | Why it would help | What stands in the way |
|---|---|---|
| Göttingen Septuagint | the fullest modern apparatus | in copyright; single volumes on archive.org for lending only |
| M. Testuz, *Papyrus Bodmer X–XII*, 1959 | printed edition of 3 Corinthians | archive.org, lending only: `papyrusbodmerxxi0000mich_z7o4` |
| C. Cox, *The Armenian Translation of Deuteronomy*, 1981 | critical Armenian text | seems to be lending only: `armeniantranslat0000clau` |
| P. Cowe, *The Armenian Version of Daniel*, 1992 | critical Armenian text | seems to be lending only: `armenianversiono0000cowe` |
| M. Stone, *The Armenian Version of IV Ezra*, 1979, and commentary, 1990 | critical Armenian text | seem to be lending only: `armenianversiono0000unse_h8a5`, `textualcommentar0000ston` |
| A. Zeytunyan's critical Armenian editions | the standard Armenian texts | no digital copy found |
| Leiden Peshitta, volumes with apparatus | variants of the Syriac | not found free; in its place, Ceriani's facsimile |
| Oskan's Bible, 1666 | Zohrab quotes it as *Oskan* | probably scanned at https://www.loc.gov/item/2005554925 , which refused automatic access |

Free, but not used: Conybeare, *The Armenian Version of Revelation* (1907), `armenianversiono00conyuoft`; Sabatier's Old Latin; Holmes–Parsons 1–2; A. S. Lewis, *The Old Syriac Gospels* (1910), `oldsyriacgospels00lewirich`.

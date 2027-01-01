# The Holy Bible, from the Classical Armenian

<p align="center"><img src="images/cover_CPS_W.539.binding-9_Fp_DD.jpg" alt="Silver binding of the Gospels painted by Toros Roslin, 1262" width="260"/></p>

A new English translation of the Armenian Bible of the 5th century, made from the edition of Yovhannes Zohrab (Venice, 1805), with the notes, sources and tools needed to check it, correct it, or translate it into another language.

## Read it
| | PDF | ePub |
|---|---|---|
| **The Holy Bible** | [PDF](https://github.com/mirix/bible/raw/main/books/The_Holy_Bible.pdf) | [ePub](https://github.com/mirix/bible/raw/main/books/The_Holy_Bible.epub) |
| **Illustrated edition**, with 115 miniatures from Armenian manuscripts | [PDF](https://github.com/mirix/bible/raw/main/books/The_Holy_Bible_Illustrated.pdf) | [ePub](https://github.com/mirix/bible/raw/main/books/The_Holy_Bible_Illustrated.epub) |

Or here: [the text alone](scriptures/), book by book, and the [academic edition](translation/), where every chapter has its notes.

All four books are free, and will always be. They can be downloaded anonymously and without registration, and passed on under their [licence](#licence).

## What it is
The Armenians received the Bible in their own language in the first half of the fifth century, soon after Mesrop Mashtots had made their alphabet. The first translation seems to have been made largely from Syriac; it was then revised after Greek manuscripts brought from Constantinople.

The aim here is to give that Bible in English, as early as its own copies let us see it. It is not a new attempt to restore the Hebrew or the Greek. Where the Armenian says something that no other Bible says, the Armenian is what you read. The Old Testament therefore follows the Greek Septuagint, as the first Christians did: there are four books of Kingdoms, and the Psalms are numbered one lower than in most English Bibles.

## How the readings were chosen
1. The Armenian is never replaced by the Greek or the Syriac. They help to understand a hard word, and to judge between Armenian copies that differ.
2. Where the copies differ, the manuscript of 1319 that Zohrab printed is followed, unless most or all of the others stand against it and it is alone against the Greek and the Syriac, or has an evident slip or an addition.
3. Agreement with the Greek is not enough: later scribes corrected the Armenian to the Greek.
4. In doubt, the manuscript of 1319 is kept.

Every such choice is recorded in the academic edition. More in the [Postface](scriptures/Postface.md); the full rules are in [CLAUDE.md](CLAUDE.md).

## How it was made, and its limits
The translation was made by Claude, an artificial intelligence made by Anthropic, under the direction of the editor, who set the aim and the rules and decided the doubtful cases. The Armenian was read from a digital copy and compared, chapter by chapter, with images of the printed pages. The whole was then revised twice, for the readings and for the style.

- The text is known through one manuscript some nine hundred years later than the translation, and through what Zohrab chose to report of the others. The modern critical editions of a few Armenian books could not be used.
- The revision of the style was done by searches and samples, not by a fresh reading of every verse. Some roughness will remain.
- Whoever wishes to rely on a verse should look it up in the academic edition and in the Armenian itself.

## What is in this repository
| Folder | Content |
|---|---|
| [`books/`](books/) | the finished books |
| [`translation/`](translation/) | the academic edition: the text with its notes, one file for each chapter. Corrections are made here |
| [`scriptures/`](scriptures/) | the text alone, made from `translation/` by a script |
| [`sources/`](sources/) | the Armenian text and scans; Greek, Syriac and Latin witnesses; a Greek lexicon |
| [`images/`](images/) | the pictures of the illustrated edition |
| [`tools/`](tools/) | scripts to load, check and distil the text and to make the books |
| [`docs/`](docs/) | [sources and their terms](docs/sources.md), [style list](docs/style_list.md), [how to make the books again](docs/rebuild.md), [prompts](docs/prompts/) |

The scans make the repository large (about 2 GB). For the text alone: `git clone --filter=blob:none --sparse <address>`, then `git sparse-checkout set translation scriptures docs tools`.

## Working on it
- **Correct something:** change the chapter in `translation/`, then follow [docs/rebuild.md](docs/rebuild.md).
- **See a chapter in all its witnesses:** `python3 tools/load.py Genesis 4`
- **With an AI assistant:** the rules are in [CLAUDE.md](CLAUDE.md); ready prompts for [a correction](docs/prompts/correct_a_passage.md), [a revision by other criteria](docs/prompts/revise_by_other_criteria.md) and [a translation into another language](docs/prompts/translate_into_another_language.md).

## Support this work
Corrections and suggestions are welcome, from every reader: in the [Issues](https://github.com/mirix/bible/issues) tab, or by email to Adalamar.Maganmann@proton.me.

Readers who wish to contribute may also make a voluntary donation. Donations are used to pay reviewers, to improve the present translation, and to provide translations into other languages.

| Credit card | Bitcoin (BTC) | Tether (USDT) | USD Coin (USDC) |
|:---:|:---:|:---:|:---:|
| [**Pay with Polar**](https://buy.polar.sh/polar_cl_K1N6i4JSTTlIQ6jf1YBbYTvcrdX4hGwOmFtkK2FLK2g) | Bitcoin network | Tron network (TRC-20) | Polygon network |
| <a href="https://buy.polar.sh/polar_cl_K1N6i4JSTTlIQ6jf1YBbYTvcrdX4hGwOmFtkK2FLK2g"><img src="images/support/polar.png" alt="QR code of the Polar payment page" width="170"/></a> | <img src="images/support/btc.png" alt="QR code of the Bitcoin address" width="170"/> | <img src="images/support/usdt_trc20.png" alt="QR code of the USDT address" width="170"/> | <img src="images/support/usdc_polygon.png" alt="QR code of the USDC address" width="170"/> |

```text
BTC   bc1q9dkwu4e99qw9rm3z0l07x24aq9r07xyyvl2hg2
USDT  TMGyDbHxNNEV7FVaEu2Kse8yTxQyuKGjxT
USDC  0xFd9Cb99D48971F7b9e4fc48fE4165b2EA6CA0C2b
```

By card you pay what you wish for the book, from zero upwards. Please send each cryptocurrency only on the network named above it; on another network it may be lost.

## Licence
The translation, its notes and the design of the books: [CC BY-SA 4.0](LICENSE-BOOK.md). The scripts: [GPL 3](LICENSE-CODE.md). The typefaces: SIL Open Font License (`tools/book/fonts/`). The sources and photographs keep the terms of their owners; see [docs/sources.md](docs/sources.md#terms). If you hold rights in any of them and object to its being here, please write to the address below.

Editor: Adalamar Maganmann Noviocomgabala, Adalamar.Maganmann@proton.me. Kaliningrad, 2027.

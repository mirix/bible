"""Book map: key -> (output folder, Armenian file no., intro file nos., Greek files, Syriac files, Byzantine files)."""
G, A, Y, Z = "sources/greek/septuagint", "sources/greek/sblgnt", "sources/syriac/peshitta", "sources/greek/byzantine"
_ot = [
 ("Genesis", 5, [4], ["01"], ["OT_01"]), ("Exodus", 7, [6], ["02"], ["OT_02"]),
 ("Leviticus", 9, [8], ["03"], ["OT_03"]), ("Numbers", 11, [10], ["04"], ["OT_04"]),
 ("Deuteronomy", 13, [12], ["05"], ["OT_05"]), ("Joshua", 15, [14], ["06", "06a"], ["OT_06"]),
 ("Judges", 17, [16], ["07a", "07"], ["OT_07"]), ("Ruth", 19, [18], ["08"], ["OT_08"]),
 ("1_Kingdoms", 21, [20], ["09"], ["OT_09"]), ("2_Kingdoms", 22, [], ["10"], ["OT_10"]),
 ("3_Kingdoms", 23, [], ["11"], ["OT_11"]), ("4_Kingdoms", 24, [], ["12"], ["OT_12"]),
 ("1_Chronicles", 26, [25], ["13"], ["OT_13"]), ("2_Chronicles", 27, [], ["14"], ["OT_14"]),
 ("1_Ezra", 29, [28], ["77"], ["OT_53"]), ("2_Ezra", 30, [], ["15"], ["OT_15"]),
 ("Nehemiah", 32, [31], ["16"], ["OT_16"]), ("Esther", 34, [33], ["17"], ["OT_17"]),
 ("Judith", 36, [35], ["80"], ["OT_42"]), ("Tobit", 38, [37], ["88", "88a"], ["OT_40", "OT_41"]),
 ("1_Maccabees", 40, [39], ["81"], ["OT_49", "OT_50"]), ("2_Maccabees", 42, [41], ["82"], ["OT_51"]),
 ("3_Maccabees", 44, [43], ["83"], ["OT_52"]), ("Psalms", 46, [45], ["19"], ["OT_19", "OT_58"]),
 ("Proverbs", 48, [47], ["20"], ["OT_20"]), ("Ecclesiastes", 50, [49], ["21"], ["OT_21"]),
 ("Song_of_Songs", 52, [51], ["22"], ["OT_22"]), ("Wisdom", 54, [53], ["89"], ["OT_43"]),
 ("Job", 56, [55], ["18"], ["OT_18"]), ("Isaiah", 58, [57], ["23"], ["OT_23"]),
 ("Hosea", 61, [59, 60, "60a"], ["28"], ["OT_28"]), ("Amos", 62, [], ["30"], ["OT_30"]),
 ("Micah", 63, [], ["33"], ["OT_33"]), ("Joel", 64, [], ["29"], ["OT_29"]),
 ("Obadiah", 65, [], ["31"], ["OT_31"]), ("Jonah", 66, [], ["32"], ["OT_32"]),
 ("Nahum", 67, [], ["34"], ["OT_34"]), ("Habakkuk", 68, [], ["35"], ["OT_35"]),
 ("Zephaniah", 69, [], ["36"], ["OT_36"]), ("Haggai", 70, [], ["37"], ["OT_37"]),
 ("Zechariah", 71, [], ["38"], ["OT_38"]), ("Malachi", 72, [], ["39"], ["OT_39"]),
 ("Jeremiah", 74, [73], ["24"], ["OT_24"]), ("Baruch", 75, [], ["70"], ["OT_45"]),
 ("Lamentations", 76, [], ["25"], ["OT_25"]),
 ("Daniel", 78, [77], ["27a", "75a", "73a", "27"], ["OT_27", "OT_47", "OT_48"]),
 ("Ezekiel", 80, [79], ["26"], ["OT_26"]),
]
_nt = [
 ("Matthew", 83, [82], "Matt", "01", "MAT"), ("Mark", 86, [85], "Mark", "02", "MAR"),
 ("Luke", 89, [88], "Luke", "03", "LUK"), ("John", 92, [91], "John", "04", "JOH"),
 ("Acts", 94, [93], "Acts", "05", "ACT"), ("James", 97, [96], "Jas", "20", "JAM"),
 ("1_Peter", 99, [98], "1Pet", "21", "1PE"), ("2_Peter", 101, [100], "2Pet", "23", "2PE"),
 ("1_John", 103, [102], "1John", "22", "1JO"), ("2_John", 105, [104], "2John", "24", "2JO"),
 ("3_John", 107, [106], "3John", "25", "3JO"), ("Jude", 109, [108], "Jude", "26", "JUD"),
 ("Romans", 112, [111], "Rom", "06", "ROM"), ("1_Corinthians", 114, [113], "1Cor", "07", "1CO"),
 ("2_Corinthians", 116, [115], "2Cor", "08", "2CO"), ("Galatians", 118, [117], "Gal", "09", "GAL"),
 ("Ephesians", 120, [119], "Eph", "10", "EPH"), ("Philippians", 122, [121], "Phil", "11", "PHP"),
 ("Colossians", 124, [123], "Col", "12", "COL"), ("1_Thessalonians", 126, [125], "1Thess", "13", "1TH"),
 ("2_Thessalonians", 128, [127], "2Thess", "14", "2TH"), ("Hebrews", 130, [129], "Heb", "19", "HEB"),
 ("1_Timothy", 132, [131], "1Tim", "15", "1TI"), ("2_Timothy", 134, [133], "2Tim", "16", "2TI"),
 ("Titus", 136, [135], "Titus", "17", "TIT"), ("Philemon", 138, [137], "Phlm", "18", "PHM"),
]
BOOKS = {}
for i, (k, a, intro, g, s) in enumerate(_ot, 1):
    BOOKS[k] = dict(out=f"OT_{i:02d}_{k}", arm=a, intro=intro, wit=[(G, x + "_") for x in g] + [(Y, x + "_") for x in s])
for i, (k, a, intro, sb, s, bz) in enumerate(_nt, 1):
    BOOKS[k] = dict(out=f"NT_{i:02d}_{k}", arm=a, intro=intro,
                    wit=[(A, "_" + sb + ".md"), (Z, "_" + bz + ".md"), (Y, f"NT_{s}_")])
_ap = [("Sirach", 142, [141], [(G, "87_"), (Y, "OT_44_")]), ("3_Ezra", 143, [], [(Y, "OT_54_")]),
       ("Prayer_of_Manasseh", 144, [], [(G, "91_"), (Y, "OT_55_"), (Y, "OT_56_")]),
       ("3_Corinthians", 145, [], []), ("Rest_of_John", 146, [], []), ("Euthalius", 147, [], []),
       ("Revelation", 140, [139], [(A, "_Rev.md"), (Z, "_REV.md"), (Y, "NT_27_")])]
for i, (k, a, intro, w) in enumerate(_ap, 1):
    BOOKS[k] = dict(out=f"AP_{i:02d}_{k}", arm=a, intro=intro, wit=w)


def part(stem, page):
    """A large scan is cut into files NAME_pp001-220.pdf: -> (file, page in that file) for a page of the whole scan."""
    import re
    from pathlib import Path
    for f in Path(__file__).resolve().parent.parent.glob(f"sources/*/*/{stem}_pp*.pdf"):
        a, b = map(int, re.search(r"_pp(\d+)-(\d+)$", f.stem).groups())
        if a <= page <= b:
            return str(f), page - a + 1
    raise SystemExit(f"{stem}: no page {page}")

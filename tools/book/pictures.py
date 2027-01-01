"""The pictures of the illustrated edition: `pictures.tsv` says which, where and how they are cropped; this module prepares them and words their credits."""
import os, csv
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); SRC = f"{ROOT}/images"
# manuscript: (words under the picture, words in the list of illustrations)
MSS = {
 "roslin": ("Toros Roslin, 1262", "Gospels painted by Toros Roslin and his workshop, Hromkla, Cilicia, 1262. Baltimore, Walters Art Museum, W.539"),
 "roslin1266": ("Toros Roslin, 1266", "Ritual book (Mashtots) painted by Toros Roslin, Cilicia, 1266. Yerevan, Matenadaran, MS 2027"),
 "malnazar": ("Malnazar, 1637–1638", "Bible painted by Malnazar, 1637–1638. Los Angeles, J. Paul Getty Museum, MS Ludwig I 14"),
 "debry": ("Armenian painter, 1643–1646", "Armenian manuscript, 1643–1646, named after de Bry in the source"),
 "const1686": ("Markos and Maghakia, 1686", "Bible painted by Markos and Maghakia, Constantinople, 1686. Yerevan, Matenadaran, MS 349"),
 "jesse": ("Armenian miniature", "Armenian manuscript, not further identified in the source"),
 "minas": ("Minas, 1455", "Gospels painted by Minas, 1455"),
 "lect1286": ("Lectionary of Prince Hetum, 1286", "Lectionary of Prince Hetum, Cilicia, 1286 (dated 1288 by Durnovo, who exchanges the titles of the two pictures of Jonah). Yerevan, Matenadaran, MS 979"),
 "etch": ("Etchmiadzin Gospels, 989", "Etchmiadzin Gospels, monastery of Noravank, Siunik, 989. Yerevan, Matenadaran, MS 2374"),
 "etchold": ("Etchmiadzin Gospels, 6th–7th century", "Leaf of the 6th or 7th century, among the oldest Armenian paintings in a book, bound into the Etchmiadzin Gospels of 989. Yerevan, Matenadaran, MS 2374"),
 "gagik": ("Gospels of King Gagik, 11th century", "Gospels of King Gagik-Abas of Kars, 11th century. Jerusalem, Armenian Patriarchate, MS 2556"),
 "haghpat": ("Margar, 1211", "Haghpat Gospels, painted by Margar, 1211. Yerevan, Matenadaran, MS 6288"),
 "targ": ("Grigor, 1232", "Targmanchats Gospels, painted by Grigor, 1232. Yerevan, Matenadaran, MS 2743"),
 "uranc": ("Daniel of Uranc, 1433", "Gospels painted by Daniel of Uranc, 1433"),
 "g1463": ("Karapet of Aghtamar, 1463", "Gospels painted by Karapet of Aghtamar, 1463"),
 "g13": ("Armenian painter, 13th century", "Armenian Gospels, 13th century"),
 "crimea1332": ("Grigor of Surkhat, 1332", "Gospels painted by Grigor at Surkhat, Crimea, 1332. Yerevan, Matenadaran, MS 7664"),
 "smbat": ("Gospels of Smbat, 13th century", "Gospels of Smbat the Constable, Cilicia, middle of the 13th century. Yerevan, Matenadaran, MS 7644"),
 "mughni": ("Mughni Gospels, 11th century", "Mughni Gospels, 11th century. Yerevan, Matenadaran, MS 7736"),
 "bodl": ("Mesrop of Khizan, 1609", "Gospels painted by Mesrop of Khizan, 1609. Oxford, Bodleian Library, MS Arm. d. 13"),
 "g1224": ("Gospel book of 1224", "Gospels of Khoranasat, 1224. Yerevan, Matenadaran, MS 4823"),
 "g1368": ("Crimean Bible, 1368", "Bible finished in Crimea in 1368, now in Bologna"),
 "julfa1645": ("Malnazar and Aghapir, 1645", "Gospels painted by Malnazar and Aghapir, New Julfa, 1645"),
 "w540": ("Gospel book of 1475", "Gospels written by Aristakes, 1475. Baltimore, Walters Art Museum, W.540"),
 "w543": ("Khachatur of Khizan, 1455", "Gospels painted by Khachatur, monastery of Gamaghiel, Khizan, 1455. Baltimore, Walters Art Museum, W.543"),
 "w546": ("Hohannes, 17th century", "Gospels painted by Hohannes, 17th century, perhaps Constantinople. Baltimore, Walters Art Museum, W.546"),
 "w547": ("Hymnal of Yakob, 1678", "Hymnal by the priest Yakob, Constantinople, 1678. Baltimore, Walters Art Museum, W.547")}
COVER = "cover_CPS_W.539.binding-9_Fp_DD.jpg"

def load():
    K = "id kind book place crop title ms folio file licence photo original".split(); out = []
    for r in csv.reader(open(f"{HERE}/pictures.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        if not r or r[0][0] == "#": continue
        p = dict(zip(K, r)); p["by"], p["about"] = MSS[p["ms"]]; out.append(p)
    return out

def credit(p):
    if p["photo"].startswith("Durnovo"): src = f"After L. A. Durnovo, Armenian Miniatures, 1961, page {p['photo'].split()[1]}"
    elif p["photo"] == "Walters": src = "Photograph: Walters Art Museum"
    elif p["licence"]: src = "Wikimedia Commons, " + {"CC0": "CC0", "Public domain": "public domain"}[p["licence"]]
    else: src = "Wikimedia Commons (the page no longer exists; a painting of 1686 is in the public domain)"
    return p["about"] + (f", {p['folio']}" if p["folio"] else "") + ". " + src + "."

def one(a):
    from PIL import Image, ImageOps
    p, out = a; Image.MAX_IMAGE_PIXELS = None; to = f"{out}/{p['id']}"
    src = f"{SRC}/{p['file']}"
    stamp = repr((p["crop"], p["kind"], p["file"], os.path.getmtime(src), 4))
    if all(map(os.path.exists, (to + ".jpg", to + "_e.jpg", to + ".txt"))) and open(to + ".txt").read() == stamp: return p["id"], Image.open(to + ".jpg").size
    im = Image.open(src); im.draft("RGB", (4000, 4000)); im = ImageOps.exif_transpose(im).convert("RGB")
    if p["crop"]:
        c = [float(x) for x in p["crop"].split()]; im = im.crop((round(c[0] * im.width), round(c[1] * im.height), round(c[2] * im.width), round(c[3] * im.height)))
    if "Walters Manuscript" in p["original"] or p["photo"] == "Walters":   # these photographs are dark: lighten them evenly, colours unchanged
        h = im.convert("L").histogram(); n = sum(h); s = 0
        for v in range(255, 0, -1):
            s += h[v]
            if s > n * .03: break
        f = min(1.35, max(1, 236 / v)); im = im.point([min(255, round(i * f)) for i in range(256)] * 3)
    w = {"col": 760, "small": 760}.get(p["kind"], 1500); a = im.copy(); a.thumbnail((w, 2250), Image.LANCZOS); a.save(to + ".jpg", quality=84, dpi=(300, 300))
    e = im; e.thumbnail((1000, 1400) if p["kind"] in ("col", "small") else (1200, 1600), Image.LANCZOS); e.save(to + "_e.jpg", quality=80, optimize=True)
    open(to + ".txt", "w").write(stamp); return p["id"], a.size

def prepare(out):
    """-> pictures with their size in pixels; the files go to `out`/<id>.jpg (print) and <id>_e.jpg (ePub)"""
    os.makedirs(out, exist_ok=True); P = load()
    with ProcessPoolExecutor(12) as ex: size = dict(ex.map(one, [(p, out) for p in P]))
    for p in P: p["size"] = size[p["id"]]
    return P

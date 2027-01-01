"""The last page of the books: free downloads, suggestions, donations. The README says the same by hand: check() compares the addresses.
The card link in the books leads to the README, because the link of the payment service may change and a downloaded book cannot.
    python tools/book/support.py      makes the QR codes in images/support/ again (needs qrencode); if zbarimg is there, reads them back"""
import os, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); QR = f"{ROOT}/images/support"
REPO = "https://github.com/mirix/bible"; ISSUES = f"{REPO}/issues"; GIVE = f"{REPO}#support-this-work"
POLAR = "https://buy.polar.sh/polar_cl_K1N6i4JSTTlIQ6jf1YBbYTvcrdX4hGwOmFtkK2FLK2g"   # only in the README
FILES = [("The Holy Bible", "The_Holy_Bible"), ("Illustrated Edition", "The_Holy_Bible_Illustrated")]
raw = lambda name, ext: f"{REPO}/raw/main/books/{name}.{ext}"
TITLE = "Support This Work"
FREE = "This Bible is free, and will always be. Every edition can be downloaded anonymously and without registration, and may be copied and passed on under its licence."
SUGGEST = "Corrections and suggestions are welcome, from every reader: in the Issues tab on GitHub, or by email to"
DONATE = ("Readers who wish to contribute may also make a voluntary donation. Donations are used to pay reviewers, to improve the present translation, "
          "and to provide translations into other languages.")
NETWORK = "Please send each currency only on the network named beside it; on another network it may be lost."
WAYS = [  # file, name, network or service, what the QR code holds
    ("card", "Credit card", "by the link on the project page", GIVE),
    ("btc", "Bitcoin (BTC)", "Bitcoin network", "bc1q9dkwu4e99qw9rm3z0l07x24aq9r07xyyvl2hg2"),
    ("usdt_trc20", "Tether (USDT)", "Tron network (TRC-20)", "TMGyDbHxNNEV7FVaEu2Kse8yTxQyuKGjxT"),
    ("usdc_polygon", "USD Coin (USDC)", "Polygon network", "0xFd9Cb99D48971F7b9e4fc48fE4165b2EA6CA0C2b")]

def check():
    t = open(f"{ROOT}/README.md", encoding="utf-8").read()
    for f, name, _, a in WAYS:
        assert os.path.exists(f"{QR}/{f}.png"), f"no QR code for {name}"
        assert f == "card" or a in t, f"the README has another address for {name}"
    assert t.count(POLAR) == 2 and os.path.exists(f"{QR}/polar.png"), "the README has another card link"
    assert "\n## Support this work\n" in t, "the card link of the books leads to this heading of the README"

if __name__ == "__main__":
    os.makedirs(QR, exist_ok=True)
    for f, name, _, a in WAYS + [("polar", "Polar", "", POLAR)]:
        subprocess.run(["qrencode", "-l", "M", "-m", "4", "-s", "10", "-o", f"{QR}/{f}.png", a], check=True)
        if shutil.which("zbarimg"):
            r = subprocess.run(["zbarimg", "-q", "--raw", f"{QR}/{f}.png"], capture_output=True, text=True).stdout.strip(); assert r == a, (name, r)
    check(); print("QR codes made and read back")

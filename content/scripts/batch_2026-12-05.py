"""Batch made 3 Dec 2026 (9 AM run).
Fill Sat 5 Dec (2 days out, evergreen): 1300 meme reel (guest-only showcase cups), 1730 image (Gru plan: mall window shopping),
2100 mascot reel (winter scooty 37 kicks), 1000 mood + 1330 teaser + 2130 question stories. No trend swap.
Run from repo root: python content/scripts/batch_2026-12-05.py [reels|images|stories]"""


import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from brand import *  # noqa: E402,F403
from memes import reel_template, template_meme  # noqa: E402
from reel import render_reel  # noqa: E402
from stories import mood_story, question_story, teaser_story  # noqa: E402

Q = ROOT / "content" / "queue"

REELS = {
    "mehmaan-cup": ("2026-12-05_1300_mehmaan-cup-reel", [
        dict(dur=2.4, tag="SATURDAY SUBAH, MUMMY:", head="'SHAAM KO SHARMA AUNTY AA RAHI HAI'", level=0.7, mood="tired", sfx="ding"),
        dict(dur=2.8, tag="AGLE 3 GHANTE:", box="Naye cushion cover\nSofa ka plastic hata\nShowcase wale cup\nBAHAR nikle", level=0.4, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="HUM, PEHLI BAAR WOH CUP DEKHTE HUE:", draw=reel_template("hera-pheri-trio-shock"), sfx="tick"),
        dict(dur=3.8, head="6 BAJE, AUNTY KA CALL", box="'Aaj nahi aa paayenge'\nCup wapas showcase,\nagle 6 saal ke liye",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Woh cup humare liye nahi hai. Kabhi the hi nahi 🙂
desi memes aur indian parents memes for every thaka hua desi jiske ghar mein guest wale cup alag hai

Send karo us dost ko jiske ghar mein bhi 'showcase wale cup' hai 👇

#thakahuadesi #desimemes #indianparents #relatablememes #middleclassmemes
"""),
    "scooty-kick": ("2026-12-05_2100_scooty-kick-reel", [
        dict(dur=2.4, tag="SARDI KI SUBAH, BAS 1 KAAM:", head="SCOOTY START KARNI HAI", level=0.8, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="SELF START FAIL. AB KICK:", box="Kick 1... Kick 7...\nKick 15...\nChoke kheencha,\nphir Kick 22", level=0.4, mood="tired", sfx="pop"),
        dict(dur=2.5, tag="KICK 30:", head="POORA MOHALLA BALCONY MEIN", level=0.15, mood="tired", sfx="tick"),
        dict(dur=3.8, head="KICK 37: START!", box="Pasina aa gaya,\nsardi chali gayi.\nBas ab yaad nahi\njaana kahan tha",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Gym ki zaroorat nahi, December mein scooty hi kaafi hai 🙂
desi memes aur winter memes for every thaka hua desi jiski scooty sardi mein naraz ho jaati hai

Send karo us dost ko jiski scooty 40 kick se pehle start nahi hoti 👇

#thakahuadesi #desimemes #wintermemes #relatablememes #middleclassmemes
"""),
}


def out(folder, kind, slides, caption):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    names = []
    for i, img in enumerate(slides, 1):
        n = f"{i}.png"
        save(img, f / n)
        names.append(n)
    (f / "caption.txt").write_text(caption.strip() + "\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": kind, "media": names}, indent=2), encoding="utf-8")
    print("built", folder, len(slides), "slides")


def images():
    img = template_meme("gru-plan", "Saturday ka plan:",
                        ["Mall jaunga", "Sirf dekhne\njaunga,\nlunga kuch\nnahi", "Parking 100\npopcorn 450\ncoffee 350", "Parking 100\npopcorn 450\ncoffee 350"],
                        footer="Kuch nahi khareeda, phir bhi Rs 900 gaye")
    out("2026-12-05_1730_mall-window", "image", [img], """
Kuch nahi khareeda, phir bhi wallet halka 🙂
desi memes aur middle class memes for every thaka hua desi jo mall bas 'dekhne' jaata hai

Send karo us dost ko jiske saath 'bas ghoomne' gaye the aur Rs 900 gaye 👇

#thakahuadesi #desimemes #middleclassmemes #weekendmemes #relatablememes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-05_1000_mood-story", mood_story("Shanivaar: no alarm", "alarm: band\nuthe: 11 baje\nchai: 2 (bed pe)\nplan: kuch nahi\nguilt: thoda sa", 0.6, "happy"))
    story("2026-12-05_1330_teaser-story", teaser_story("Showcase wale cup bahar aaye", "naya reel feed pe. bhejo us dost ko jiske ghar mein bhi guest wale cup hai",
          Q / "2026-12-05_1300_mehmaan-cup-reel" / "cover.png"))
    story("2026-12-05_2130_question-story", question_story("Sach bolo",
          "Tumhari scooty\nsardi mein\nkitni kick\nmein uthti hai?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

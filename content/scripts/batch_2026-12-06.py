"""Batch made 4 Dec 2026 (9 AM run).
Fill Sun 6 Dec (2 days out, evergreen): 1300 meme reel (winter Sunday chhat ki dhoop), 1730 image (Buff Doge: December bachpan vs ab),
2100 mascot reel (ghar mein 4 log, 1 charger), 1000 mood + 1330 teaser + 2130 question stories. No trend swap.
Run from repo root: python content/scripts/batch_2026-12-06.py [reels|images|stories]"""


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
    "chhat-dhoop": ("2026-12-06_1300_chhat-dhoop-reel", [
        dict(dur=2.4, tag="SARDI KA SUNDAY, MUMMY:", head="'SAB CHHAT PE, DHOOP AAYI!'", level=0.7, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="CHHAT PE SHIFT HUA:", box="Achaar ke martaban\nRajai, gadde, papad\nMungfali ka thaila\naur main, chair leke", level=0.5, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="3 BAJE, DHOOP SIRF PADOSI KI CHHAT PE:", draw=reel_template("squidward-window"), sfx="tick"),
        dict(dur=3.8, head="PURA SUNDAY CHHAT PE", box="Har 20 min chair\nkhiskayi. Kaam: zero.\nBas aadha chehra\nkaala ho gaya",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Dhoop ke peeche chair leke ghoomna hi December ka cardio hai 🙂
desi memes aur winter memes for every thaka hua desi jiska Sunday chhat pe nikal jaata hai

Send karo us dost ko jiski Mummy har Sunday achaar aur bachche dono dhoop mein rakhti hai 👇

#thakahuadesi #desimemes #wintermemes #indianmom #relatablememes
"""),
    "ek-charger": ("2026-12-06_2100_ek-charger-reel", [
        dict(dur=2.4, tag="SUNDAY RAAT, GHAR MEIN:", head="4 LOG, 1 CHARGER", level=0.6, mood="tired", sfx="ding"),
        dict(dur=2.8, tag="BATTERY STATUS:", box="Papa: 96%\nMummy: 81%\nBhai: 64%\nMain: 3%", level=0.3, mood="tired", sfx="pop"),
        dict(dur=2.5, tag="CHARGER DHOONDHA:", head="SOFA, BED, KITCHEN. GAYAB", level=0.1, mood="tired", sfx="tick"),
        dict(dur=3.8, head="MILA PAPA KE TAKIYE KE NEECHE", box="Phone 100% pe,\nphir bhi laga hai:\n'raat bhar lagao,\nbattery strong hoti hai'",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Ghar mein charger ek hai, aur uspe pehla haq Papa ka 🙂
desi memes aur indian parents memes for every thaka hua desi jiska phone 3% pe raat guzarta hai

Send karo us dost ko jiske ghar mein bhi charger ki ladai hoti hai 👇

#thakahuadesi #desimemes #indianparents #relatablememes #middleclassmemes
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
    img = template_meme("buff-doge-cheems", "December, bachpan vs ab:",
                        ["Bachpan: subah 7\nbaje cricket,\nhalf pant mein", "Ab: rajai se\nhaath nikalna\nbhi adventure"],
                        footer="Thand wahi hai, bas hum purane ho gaye")
    out("2026-12-06_1730_december-bachpan", "image", [img], """
Bachpan mein sardi khel thi, ab sardi boss hai 🙂
desi memes aur winter memes for every thaka hua desi jo kabhi half pant mein cricket khelta tha

Send karo us dost ko jiske saath chhat pe subah 7 baje cricket khela tha 👇

#thakahuadesi #desimemes #wintermemes #bachpanmemes #relatablememes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-06_1000_mood-story", mood_story("Ravivaar: chhutti", "uthe: 10 baje\nchai: 3, dhoop mein\nnahana: dekhte hai\nMonday dar: 6 se", 0.5, "happy"))
    story("2026-12-06_1330_teaser-story", teaser_story("Dhoop ke peeche chair", "naya reel feed pe. bhejo us dost ko jiska Sunday chhat pe nikalta hai",
          Q / "2026-12-06_1300_chhat-dhoop-reel" / "cover.png"))
    story("2026-12-06_2130_question-story", question_story("Sach bolo",
          "Tumhare ghar\nmein charger\npe pehla haq\nkiska hai?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

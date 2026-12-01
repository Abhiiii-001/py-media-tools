"""Batch made 1 Dec 2026 (9 AM run).
Fill Thu 3 Dec (2 days out, evergreen): 1300 meme reel (selling old phone online, '150 rupiya dega'),
1730 image (Is This A Pigeon: free trial -> auto-debit), 2100 mascot reel (room heater vs bijli bill),
1000 mood + 1330 teaser + 2130 question stories. No trend swap. Run from repo root: python content/scripts/batch_2026-12-03.py [reels|images|stories]"""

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
    "phone-bechna": ("2026-12-03_1300_phone-bechna-reel", [
        dict(dur=2.4, tag="PURANA PHONE ONLINE BECHA:", head="'RS 8,000. EKDUM MINT CONDITION'", level=0.8, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="5 MINUTE MEIN 14 MESSAGE:", box="'Is it available?'\n'Is it available?'\n'Is it available?'\n'Last kitna?'",
             level=0.5, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="BUYER, MERE RS 8,000 PE:", draw=reel_template("150-rupiya-dega"), sfx="tick"),
        dict(dur=3.8, head="FINAL DEAL", box="Rs 5,500 +\ncharger free +\ncover free +\n'bhai ghar tak de jao'",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Phone becha tha, lag raha hai phone ke saath izzat bhi free mein de di 🙂
desi memes aur relatable memes for every thaka hua desi jisne kabhi online kuch becha hai

Send karo us dost ko jo har cheez pe 'last kitna?' poochta hai 👇

#thakahuadesi #desimemes #relatablememes #indianmemes #middleclassmemes
"""),
    "heater-bill": ("2026-12-03_2100_heater-bill-reel", [
        dict(dur=2.3, tag="DECEMBER, RAAT 11 BAJE", head="'ROOM HEATER CHALA DETA HU'", level=0.9, mood="happy", sfx="ding"),
        dict(dur=2.6, tag="3 HAFTE BAAD:", box="Room: garam\nNeend: jannat\nBijli bill:\nRs 4,800",
             level=0.4, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="PAPA, BILL HAATH MEIN:", head="'HEATER KISNE CHALAYA?'", level=0.2, mood="tired", sfx="tick"),
        dict(dur=3.8, head="AB MERA HEATER", box="3 sweater,\n2 rajai,\n1 garam chai\naur Papa ka gussa",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Heater band ho gaya, ab sirf Papa ka gussa garmi de raha hai 🙂
winter memes aur desi memes for every thaka hua desi jiske ghar mein bijli bill hi asli thand hai

Send karo us dost ko jo 'bas aaj raat heater' bolke poori sardi chalata hai 👇

#thakahuadesi #desimemes #wintermemes #middleclassmemes #indianparents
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
    img = template_meme("is-this-a-pigeon", "Card details daalte waqt main:",
                        ["Main", "'7 din ka\nFREE trial'", "Yeh toh free hai na?"],
                        footer="8th din: Rs 1,499 auto-debit. Cancel: gayab")
    out("2026-12-03_1730_free-trial", "image", [img], """
Free trial 7 din ka tha, dukh poore saal ka subscription hai 🙂
desi memes aur salary memes for every thaka hua desi jiska paisa 'cancel karna bhool gaya' mein jaata hai

Send karo us dost ko jo har app ka free trial leta hai aur cancel kabhi nahi karta 👇

#thakahuadesi #desimemes #salarymemes #relatablememes #adultingmemes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-03_1000_mood-story", mood_story("Guruvaar: thand + kaam", "chai: 4 (garam)\nenergy: 30%\nrajai: abhi bhi yaad\nmotivation: Friday ko\nkal Friday hai", 0.3, "tired"))
    story("2026-12-03_1330_teaser-story", teaser_story("Rs 8,000 ka phone, '150 rupiya dega'", "naya reel feed pe. bhejo us dost ko jo har cheez pe 'last kitna?' poochta hai",
          Q / "2026-12-03_1300_phone-bechna-reel" / "cover.png"))
    story("2026-12-03_2130_question-story", question_story("Sach bolo",
          "Kitne free trial\ncancel karna\nbhool gaye ho?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

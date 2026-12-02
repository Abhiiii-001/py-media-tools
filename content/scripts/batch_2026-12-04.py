"""Batch made 2 Dec 2026 (9 AM run).
Fill Fri 4 Dec (2 days out, evergreen): 1300 meme reel (Rs 500 in old winter jacket),
1730 image (Distracted Boyfriend: rajai vs Saturday to-do list), 2100 mascot reel (Mummy 'kab aayega?' calls),
1000 mood + 1330 teaser + 2130 question stories. No trend swap. Run from repo root: python content/scripts/batch_2026-12-04.py [reels|images|stories]"""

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
    "jacket-500": ("2026-12-04_1300_jacket-500-reel", [
        dict(dur=2.4, tag="SARDI KI PEHLI SUBAH:", head="PURANI JACKET NIKAALI", level=0.6, mood="tired", sfx="ding"),
        dict(dur=2.6, tag="JEB MEIN HAATH DAALA:", head="RS 500 KA NOTE MILA", level=1.0, mood="happy", sfx="pop"),
        dict(dur=2.6, tag="MAIN, US WAQT:", draw=reel_template("raju-waiting-pose"), sfx="tick"),
        dict(dur=3.8, head="AGLE 20 MINUTE", box="Saari jackets, jeans,\nbag ki chain check kari\nMila: 2 Eclairs wrapper\naur 2019 ka bill",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Rs 500 mile, aur 20 minute ke liye main Ambani tha 🙂
desi memes aur winter memes for every thaka hua desi jisko salary se zyada khushi purani jeb deti hai

Send karo us dost ko jo har jacket ki jeb check karta hai 👇

#thakahuadesi #desimemes #wintermemes #relatablememes #middleclassmemes
"""),
    "kab-aayega": ("2026-12-04_2100_kab-aayega-reel", [
        dict(dur=2.3, tag="FRIDAY RAAT, DOSTO KE SAATH:", head="'MUMMY, 10 BAJE TAK AA JAUNGA'", level=0.9, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="PHONE PE:", box="9:00 Mummy: 'kab aayega?'\n9:15 Mummy: 'nikla?'\n9:30 Mummy: 'khaana garam\nkarun?'",
             level=0.5, mood="tired", sfx="pop"),
        dict(dur=2.5, tag="9:31 PM, INCOMING:", head="PAPA CALLING...", level=0.2, mood="tired", sfx="tick"),
        dict(dur=3.8, head="9:58 PM", box="Ghar pahucha. Mummy:\n'Itni jaldi?\nSab theek hai na?\nLadai hui kya?'",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Late aao toh 14 call, jaldi aao toh poochtaach. Jeetna allowed nahi hai 🙂
desi memes aur indian parents memes for every thaka hua desi jiska Friday night Mummy ke call pe chalta hai

Send karo us dost ko jiski Mummy har 15 minute mein 'kab aayega?' poochti hai 👇

#thakahuadesi #desimemes #indianparents #relatablememes #fridaymemes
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
    img = template_meme("distracted-boyfriend", "Saturday subah 7 baje alarm baja:",
                        ["Rajai,\n10 baje tak", "Main", "Saturday ki\nto-do list\n(14 kaam)"],
                        footer="List ko bhi pata hai, woh kabhi nahi jeetegi")
    out("2026-12-04_1730_rajai-vs-list", "image", [img], """
To-do list Friday raat banayi thi, rajai ne Saturday subah cancel kar di 🙂
desi memes aur weekend memes for every thaka hua desi jiska weekend plan sirf kaagaz pe hai

Send karo us dost ko jo har Friday 'kal bahut kaam karunga' bolta hai 👇

#thakahuadesi #desimemes #weekendmemes #wintermemes #relatablememes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-04_1000_mood-story", mood_story("Shukravaar: bas aaj ka din", "chai: 3\nenergy: 40%\nkaam: 'kar raha hu'\ndimaag: weekend pe\nrajai: wait kar rahi", 0.4, "tired"))
    story("2026-12-04_1330_teaser-story", teaser_story("Purani jacket, Rs 500, 20 min ka Ambani", "naya reel feed pe. bhejo us dost ko jo har jeb check karta hai",
          Q / "2026-12-04_1300_jacket-500-reel" / "cover.png"))
    story("2026-12-04_2130_question-story", question_story("Sach bolo",
          "Mummy ka\n'kab aayega?'\nroz kitni\nbaar?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

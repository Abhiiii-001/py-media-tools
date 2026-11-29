"""Batch made 29 Nov 2026 (9 AM run).
Fill Tue 1 Dec (2 days out, evergreen, salary day / 1 December): 1300 meme reel (salary credit hote hi sabko yaad aa gaya,
Hide the Pain), 1730 image (Buff Doge vs Cheems: 1 taareekh wala dildaar vs 10 taareekh wala UPI-split CA),
2100 mascot reel (1 December, 30 din mein saare 2026 resolutions), 1000 mood + 1330 teaser + 2130 question stories.
No trend swap. Run from repo root: python content/scripts/batch_2026-12-01.py [reels|images|stories]"""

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
    "salary-yaad": ("2026-12-01_1300_salary-yaad-reel", [
        dict(dur=2.4, tag="1 TAAREEKH, 9:02 AM", head="'SALARY CREDITED'", level=1.0, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="9:03 SE 9:20 TAK:", box="Dost: 'bhai woh 500?'\nRoommate: 'bijli ka bill'\nMummy: 'beta, cylinder'\nGym: 'renewal due'",
             level=0.6, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="SABKO PATA CHAL GAYA. MAIN:", draw=reel_template("hide-the-pain"), sfx="tick"),
        dict(dur=3.8, head="9:21 AM", box="Salary: Rs 1,140 bachi\nJisko 2000 diye the:\n'bro next month pakka'",
             level=0.05, mood="dead", sfx="trombone", shake=True),
    ], """
Salary ka SMS mujhe aata hai, notification poori duniya ko jaata hai 🙂
salary memes aur desi memes for every thaka hua desi jiski salary 18 minute mein baant di gayi

Send karo us dost ko jo sirf 1 taareekh ko 'bhai kaisa hai' bolta hai 👇

#thakahuadesi #salarymemes #desimemes #salaryday #middleclassmemes
"""),
    "resolution-30-din": ("2026-12-01_2100_resolution-30-din-reel", [
        dict(dur=2.3, tag="1 DECEMBER", head="'SAAL KHATAM HONE MEIN 30 DIN'", level=0.6, mood="tired", sfx="ding"),
        dict(dur=2.8, tag="2026 KE RESOLUTIONS:", box="Gym: 3 din gaya\nSaving: Rs 0\nBook: page 4\nJaldi sona: 2:30 AM",
             level=0.3, mood="tired", sfx="pop"),
        dict(dur=2.5, tag="MAIN, FULL JOSH MEIN:", head="'30 DIN MEIN SAB KAR LUNGA'", level=0.9, mood="happy", sfx="tick"),
        dict(dur=3.8, head="31 DEC, RAAT 11:58", box="Saare resolutions\n2027 mein shift.\nSame list,\nbas saal badla",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Resolution wahi purane, bas har saal calendar naya 🙂
adulting memes aur desi memes for every thaka hua desi jiska gym membership bhi usse zyada active hai

Send karo us dost ko jiska 'is saal pakka' wala resolution 2027 mein bhi chalega 👇

#thakahuadesi #desimemes #adultingmemes #newyearresolution #relatablememes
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
    img = template_meme("buff-doge-cheems", "Ek hi mahina, ek hi main:",
                        ["1 taareekh wala main:\n'Bill main dunga,\ntu rehne de'", "10 taareekh wala main:\n'UPI kar dena,\nRs 43 tera'"],
                        footer="9 din mein dildaar se CA ban gaya")
    out("2026-12-01_1730_rs-43-tera", "image", [img], """
1 taareekh ko dildaar, 10 taareekh ko chartered accountant 🙂
salary memes aur desi memes for every thaka hua desi jiska dil salary ke saath hi chhota hota jaata hai

Send karo us dost ko jo Rs 43 ka bhi UPI request bhejta hai 👇

#thakahuadesi #salarymemes #desimemes #dostimemes #relatablememes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-01_1000_mood-story", mood_story("1 taareekh: salary day", "chai: 2 (khud ki)\nenergy: 90%\nbalance: full (abhi)\nattitude: 100%\nexpiry: 7 taareekh", 0.9, "happy"))
    story("2026-12-01_1330_teaser-story", teaser_story("Salary aayi, sabko pata chal gaya", "naya reel feed pe. bhejo us dost ko jo sirf 1 taareekh ko yaad karta hai",
          Q / "2026-12-01_1300_salary-yaad-reel" / "cover.png"))
    story("2026-12-01_2130_question-story", question_story("Sach bolo",
          "2026 ka kaunsa\nresolution abhi\ntak pending hai?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

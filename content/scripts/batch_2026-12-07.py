"""Batch made 5 Dec 2026 (9 AM run).
Fill Mon 7 Dec (2 days out, evergreen): 1300 meme reel (Monday cab '4 min away'), 1730 image (Expanding Brain: Sunday ki dal ka safar),
2100 mascot reel (rajai mein ghus ke yaad aaya, light on hai), 1000 mood + 1330 teaser + 2130 question stories. No trend swap.
Run from repo root: python content/scripts/batch_2026-12-07.py [reels|images|stories]"""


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
    "cab-4-min": ("2026-12-07_1300_cab-4-min-reel", [
        dict(dur=2.4, tag="MONDAY 8:45, OFFICE 9:30:", head="CAB: 'DRIVER 4 MIN AWAY'", level=0.6, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="APP PE:", box="8:50: 4 min away\n9:00: 4 min away\n9:10: 6 min away??\nGaadi ulta ja rahi hai", level=0.35, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="MAIN, THAND MEIN GATE PE:", draw=reel_template("ab-tak-aa-jana-chahiye"), sfx="tick"),
        dict(dur=3.8, head="9:20 DRIVER NE CANCEL KIYA", box="Cancellation fee:\nRs 50, mere account se.\nManager: 'aaj bhi\nlate? sab theek?'",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
4 min away 30 minute se, aur fine mujhpe 🙂
office memes aur monday memes for every thaka hua desi jo har Monday gate pe cab ka wait karta hai

Send karo us colleague ko jiska driver hamesha '4 min away' hota hai 👇

#thakahuadesi #officememes #mondaymemes #desimemes #relatablememes
"""),
    "light-band": ("2026-12-07_2100_light-band-reel", [
        dict(dur=2.4, tag="RAAT 11 BAJE, SARDI:", head="RAJAI EKDUM PERFECT GARAM", level=0.6, mood="happy", sfx="ding"),
        dict(dur=2.6, tag="TABHI DIKHA:", head="LIGHT ON HAI", level=0.3, mood="tired", sfx="pop"),
        dict(dur=2.8, tag="OPTIONS:", box="Utho: nahi\nOn chhod do: neend nahi\nBhai ko bolo:\n'mujhe kya, tu bol'", level=0.15, mood="tired", sfx="tick"),
        dict(dur=3.8, head="PAPA: 'LIGHT KAUN BAND KAREGA?'", box="Utha, band ki, wapas.\nRajai: barf.\nNeend: gayab.\nBhai: so gaya",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Rajai garam hote hi light yaad aati hai, ye kudrat ka niyam hai 🙂
desi memes aur winter memes for every thaka hua desi jo light band karne ke liye 20 minute sochta hai

Send karo us bhai/behen ko jo hamesha bolta hai 'tu hi band kar de' 👇

#thakahuadesi #desimemes #wintermemes #relatablememes #indianfamily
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
    img = template_meme("expanding-brain", "Sunday ki bachi hui dal ka safar:",
                        labels=["Mon:\ndal", "Tue:\ndal\nparatha", "Wed:\ndal ke\npakode",
                                "Thu: 'naya\nitem hai,\nkha ke dekh'"],
                        footer="Dal khatam nahi hoti, bas naam badalti hai")
    out("2026-12-07_1730_dal-ka-safar", "image", [img], """
Mummy ki dal ka punarjanam har roz hota hai 🙂
desi memes aur indian mom memes for every thaka hua desi jisne ek hi dal 4 roop mein khayi hai

Send karo us dost ko jiske ghar ki dal bhi Thursday tak chalti hai 👇

#thakahuadesi #desimemes #indianmom #relatablememes #middleclassmemes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-07_1000_mood-story", mood_story("Somvaar: phir se", "alarm: 5 baar snooze\nchai: 1, jaldi mein\nrajai chhodi: majboori\nFriday: 4 din door", 0.2, "tired"))
    story("2026-12-07_1330_teaser-story", teaser_story("Driver 4 min away", "naya reel feed pe. bhejo us colleague ko jo roz gate pe cab ka wait karta hai",
          Q / "2026-12-07_1300_cab-4-min-reel" / "cover.png"))
    story("2026-12-07_2130_question-story", question_story("Sach bolo",
          "Rajai mein\nghusne ke baad\nlight kaun\nband karta hai?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

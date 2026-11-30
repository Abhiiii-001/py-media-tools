"""Batch made 30 Nov 2026 (9 AM run).
Fill Wed 2 Dec (2 days out, evergreen): 1300 meme reel (sarkari form + captcha, This Is Fine),
1730 image (Jethalal thinking: Mummy 'zara idhar aa' -> jar ka dhakkan), 2100 mascot reel (expense tracker app, 1 din),
1000 mood + 1330 teaser + 2130 question stories. No trend swap. Run from repo root: python content/scripts/batch_2026-12-02.py [reels|images|stories]"""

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
    "captcha": ("2026-12-02_1300_captcha-reel", [
        dict(dur=2.4, tag="ONLINE FORM, 25 MINUTE SE:", head="'BAS SUBMIT KARNA HAI'", level=0.7, mood="tired", sfx="ding"),
        dict(dur=2.8, tag="CAPTCHA:", box="Try 1: galat\nTry 2: galat\nTry 3: galat\n'Session expired'",
             level=0.3, mood="tired", sfx="pop"),
        dict(dur=2.6, tag="MAIN, SHURU SE BHARTE HUE:", draw=reel_template("this-is-fine"), sfx="tick"),
        dict(dur=3.8, head="TRY 4", box="'Prove you are\nnot a robot'\nBhai ab mujhe bhi\npakka nahi pata",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Robot nahi hu, bas 9 se 9 kaam karke robot jaisa ho gaya hu 🙂
desi memes aur relatable memes for every thaka hua desi jiska form har baar last step pe expire hota hai

Send karo us dost ko jo 'ek form bharna hai' bolke 2 ghante gayab rehta hai 👇

#thakahuadesi #desimemes #relatablememes #adultingmemes #indianmemes
"""),
    "expense-app": ("2026-12-02_2100_expense-app-reel", [
        dict(dur=2.3, tag="1 DECEMBER, SALARY KE BAAD", head="'IS MAHINE SE HISAAB RAKHUNGA'", level=0.9, mood="happy", sfx="ding"),
        dict(dur=2.8, tag="EXPENSE APP DOWNLOAD:", box="Chai: Rs 60\nKhana: Rs 240\nPetrol: Rs 500\nMisc: Rs 3,400 (??)",
             level=0.4, mood="tired", sfx="pop"),
        dict(dur=2.5, tag="MAIN, 'MISC' DEKH KE:", head="'YEH KAB HUA?'", level=0.2, mood="tired", sfx="tick"),
        dict(dur=3.8, head="2 DEC, RAAT 9 BAJE", box="App uninstall.\nJo dikhta nahi,\nwoh dukh bhi\nnahi deta",
             level=0.0, mood="dead", sfx="trombone", shake=True),
    ], """
Hisaab rakhne se paise nahi bachte, bas dukh ka proof mil jaata hai 🙂
salary memes aur desi memes for every thaka hua desi jiska sabse bada kharcha 'misc' hai

Send karo us dost ko jo har mahine 'is baar budget banaunga' bolta hai 👇

#thakahuadesi #salarymemes #desimemes #middleclassmemes #adultingmemes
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
    img = template_meme("jethalal-thinking", "'Beta, zara idhar aana'\nMera dimaag:",
                        ["'Kya toda maine?'", "'Result aa gaya kya?'", "'Rishta aaya hai?!'", "Mummy: 'jar ka\ndhakkan khol de'"],
                        footer="Ghar mein meri asli post: dhakkan opener")
    out("2026-12-02_1730_jar-ka-dhakkan", "image", [img], """
'Zara idhar aana' sunke poori zindagi aankhon ke saamne aa jaati hai 🙂
indian parents memes aur desi memes for every thaka hua desi jo ghar ka official dhakkan opener hai

Send karo us dost ko jiski mummy ka 'idhar aana' sunke darr lagta hai 👇

#thakahuadesi #desimemes #indianparents #momsbelike #relatablememes
""")


def story(folder, img):
    f = Q / folder
    f.mkdir(parents=True, exist_ok=True)
    img.save(f / "1.png", "PNG", optimize=True)
    (f / "caption.txt").write_text("\n", encoding="utf-8")
    (f / "meta.json").write_text(json.dumps({"type": "story", "media": ["1.png"]}, indent=2), encoding="utf-8")
    print("built", folder)


def stories():
    story("2026-12-02_1000_mood-story", mood_story("Budhvaar: hafte ka beech", "chai: 3\nenergy: 35%\nbalance: aadha gaya\nmotivation: Friday ko\nweekend: door hai", 0.35, "tired"))
    story("2026-12-02_1330_teaser-story", teaser_story("Captcha ne poocha main robot hu kya", "naya reel feed pe. bhejo us dost ko jiska form hamesha expire hota hai",
          Q / "2026-12-02_1300_captcha-reel" / "cover.png"))
    story("2026-12-02_2130_question-story", question_story("Sach bolo",
          "Salary ka kitna\npercent bacha\nhai abhi?"))


if __name__ == "__main__":
    what = sys.argv[1:] or ["reels", "images", "stories"]
    if "reels" in what:
        for folder, beats, cap in REELS.values():
            render_reel(beats, Q / folder, cap)
    if "images" in what:
        images()
    if "stories" in what:
        stories()

# Content log

## 2026-10-15 (manual session)
- 15 Oct 1300 carousel: 15 taareekh salary report (posts on the actual 15th)
- 15 Oct 2030 reel: Diwali gift = soan papdi
- 16 Oct 1300 reel: Friday 5:58 PM quick call
- 16 Oct 2030 carousel: Diwali safai 5 stages (23 days before Diwali, 8 Nov)
- 17 Oct 1300 image: Saturday plan (weakest, familiar joke)
- 17 Oct 2030 reel: India vs WI 5th T20I vs Mummy's almari (result-agnostic)

## 2026-10-15 00:22 IST (cloud run)
- Nothing missing: 15-17 Oct all 6 slots already queued (1 reel + 1 image/carousel per day). No new posts made.

## 2026-10-15 ~09:15 IST (cloud run, morning fill)
- New mix needs 2 reels/day; 15-17 Oct had only 1 reel each. Added a 1730 reel per day (3h+ from 1300/2030). Stories already full. No swaps.
- 15 Oct 1730 reel `sale-cart`: festive sale cart (14 items, Rs 38,499) vs balance Rs 1,240, Hera Pheri trio shock still, punch "1 phone cover, save for later". Trend: Flipkart BBD live since 9 Oct (verified), wording kept generic ("festive sale"). Shares: everyone has that cart, pairs with the 15 taareekh carousel.
- 16 Oct 1730 reel `papa-phone`: Papa's "phone mein kuch ho gaya" -> storage full, 3,000 good morning photos -> This Is Fine -> "kuch delete toh nahi kiya na?". Evergreen, tag-the-family-IT-guy share.
- 17 Oct 1730 reel `raat-2-baje`: 2:47 AM overthinking a 2014 "you too" to teacher, Jethalal thinking 4-panel, punch 5:10 AM / alarm 7. Evergreen.
- Risk: low. Analytics still too small (3 posts, 2 followers) to steer. Note: on-screen text can't render emoji (shows tofu), keep emoji in captions only.
- Script: content/scripts/reels1730_2026-10-15.py

## 2026-10-15 ~16:05 IST (cloud run, trend check)
- Nothing missing (15-17 Oct full, 18 Oct is beyond the 3-day cap). Trend check: X India led by #APJAbdulKalam (real person, skip), #Jailer2 (film/actor, off-niche), rest sensitive news. Sale/Diwali/IND vs WI 5th T20I (17 Oct, Bengaluru) already covered. No swap.

## 2026-10-15 22:15 IST (manual fix)
- Nothing published all day: Cloudinary secret had stray characters (fixed) + GitHub ran the schedule only 2x.
- Published from PC: 2030 diwali-gift reel, 2130 question story.
- Moved to backlog: 15-taareekh carousel (reuse on 15 Nov), sale-cart reel. Skipped (stale): 1000 mood story, 1330 teaser story.

## 2026-10-16 ~09:20 IST (cloud run, morning fill)
- 16-17 Oct already full. Filled Sun 18 Oct (2 days out, so evergreen only), new slot plan:
  - 1000 mood story: "Sunday hai" subah aaram / shaam Monday ka dar.
  - 1300 reel `sunday-dar`: Sunday 11 AM full aaram -> 6 PM pending mail yaad -> Hera Pheri dhak-dhak still -> Monday boss "weekend kaisa tha?". Shares: universal Sunday-scaries, tag-a-colleague.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `sunday-relatives`: Welcome sofa template, relatives' salary/shaadi/mota audit, punch "Diwali pe phir aayenge beta". Shares: Diwali-season relatives dread, family group sends.
  - 2100 reel `salary-plan`: Gru's plan (salary aayi, SIP shuru, 4 din baad, balance Rs 212), punch "next month se pakka" (14 mahine se). Shares: tag the friend who's "starting SIP" for 2 years.
  - 2130 question story: Monday ke liye kitne alarm?
- Trend check: IND vs WI 5th T20I confirmed Sat 17 Oct 7 PM Bengaluru (already covered by 17 Oct 2030 reel). Festive sales still on, no end dates published. Nothing fresh and stronger, so no swap.
- Risk: low. Analytics still tiny (2 followers, Diwali gift reel 74 views, 0 shares). Script: content/scripts/batch_2026-10-16.py

## 2026-10-16 ~16:05 IST (cloud run, trend check)
- Nothing missing (16-18 Oct full, 19 Oct beyond 3-day cap). Trend check: today's news is a Mumbai infant tragedy, an actor's legal notice, a firecracker-ban court ruling and Reliance vs Musk over Starlink (all hard-limit or off-niche). IND vs WI 5th T20I confirmed Sat 17 Oct 7 PM Bengaluru, already covered by the 17 Oct 2030 reel. No swap.

## 2026-10-17 ~09:10 IST (cloud run, morning fill)
- 17-18 Oct already full. Filled Mon 19 Oct (2 days out, evergreen only):
  - 1000 mood story: "Monday hai" alarm 6 / chai 2 / motivation loading.
  - 1300 reel `delivery-wait`: 8 AM "order aaj aayega" -> nahaya nahi, gate pe baitha -> Hera Pheri "ab tak aa jaana chahiye tha" still -> 9:02 PM "Delivery attempted, customer not available". Shares: sale-season universal pain, send-to-friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 carousel `monday-stages` (mascot, 7 slides): 5 min aur, 47 unread mail, meeting about a meeting, ghadi 3:34, "ab sirf 4 din aur", CTA. Shares: colleague sends on Monday itself.
  - 2100 reel `mummy-phone`: Mummy "phone rakh de" at 9 PM -> 11:40 PM light in her room -> Jethalal peeking still -> "bas ek recipe dekh rahi thi" (reel 147). Shares: siblings send to each other. Second phone/parents joke in 4 days (papa-phone 16 Oct), different angle.
  - 2130 question story: Monday 1-10 kitna bekaar.
- Trend check: X India led by Navratri/Garba (religious side, skip), World Food Day (stale). IND vs WI 5th T20I confirmed tonight 7 PM Bengaluru, already covered by 17 Oct 2030 reel. No swap.
- Analytics: 2 followers; reels get 57-106 views each, carousels near 0 reach. Kept 2 reels/day. Risk: low.
- Env note: `pip` points to a different Python here; use `python -m pip install -r requirements.txt`.
- Script: content/scripts/batch_2026-10-17.py

## 2026-10-17 ~16:05 IST (cloud run, trend check)
- Nothing missing (17-19 Oct full, 20 Oct beyond 3-day cap). Trend check: IND vs WI 5th T20I tonight 7 PM Bengaluru is a 2-2 series decider (verified), already covered by 2030 `match-vs-safai` reel. No other on-brand trend (web trending mostly music videos/news). No swap.

## 2026-10-18 ~09:05 IST (cloud run, morning fill)
- 18-19 Oct already full. Filled Tue 20 Oct (2 days out, evergreen only):
  - 1000 mood story: "Tuesday hai" Monday hangover 100% / Friday 3 din door / chai 3rd cup.
  - 1300 reel `camera-on`: boss "sab camera on karo" -> formal shirt + shorts, mummy pocha peeche -> Hera Pheri dhak-dhak still -> "Sir mera camera kharab hai" (2 saal se). Shares: WFH colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `goa-plan`: Waiting Skeleton, group chat "is baar Goa pakka", plan 2016 se. Shares: dropped straight into friend group chats.
  - 2100 reel `gym-membership`: 1 Jan resolution -> Rs 18,000 yearly -> trio shock still "gym gaya 4 baar" -> per visit Rs 4,500, gym wale ki Diwali ban gayi. Shares: tag the "kal se gym" friend.
  - 2130 question story: group ka "pakka plan" kitne saal se pending?
- Trend check: web search turned up nothing fresh/on-brand for today (IND vs WI result not findable, couldn't verify). Today/tomorrow already hold evergreen posts; no swap.
- Analytics: 3 followers; reels steady ~100 views, image/carousel ~1-2 reach, 0 shares anywhere. Kept reels-heavy. Risk: low.
- Script: content/scripts/batch_2026-10-18.py

## 2026-10-18 ~16:05 IST (cloud run, trend check)
- Nothing missing (18-20 Oct full, 21 Oct beyond 3-day cap). Trend check: headlines are SC on kids' internet access, Ramsar wetlands, defence deals, Bumrah recalled for NZ Tests (none on-brand). IND vs WI 5th T20I result still not verifiable, so skipped. No swap.

## 2026-10-19 ~09:10 IST (cloud run, morning fill)
- 19-20 Oct already full. Filled Wed 21 Oct (2 days out, evergreen only):
  - 1000 mood story: "Wednesday hai" hafta aadha gaya / energy poori gayi / 2nd chai 10 baje.
  - 1300 reel `sale-cart` (gap filler from content/backlog, oldest item): 70% off -> cart Rs 38,499 -> Hera Pheri still, balance Rs 1,240 -> remove remove remove, bacha 1 phone cover 'save for later'. Festive sales still running pre-Diwali. Shares: cart-only shopper friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `team-player`: Trade Offer template, boss Friday 6:58 PM: Saturday 'bas 1 ghanta' ka kaam vs 'Thanks for being a team player'. Shares: colleague sends to colleague.
  - 2100 reel `appraisal-hike`: "company ka saal accha gaya" -> mann mein 30% -> 150 rupiya dega still -> hike 3%, mehngai 6%, "is saal maine company ko pay kiya". Shares: appraisal season, office group sends.
  - 2130 question story: is saal ka hike kitna aaya, ya 'process mein hai'?
- Trend check: today is Durga Ashtami (religious side, skip). IND tour of NZ starts 22 Oct (1st T20I Christchurch, verified) which is beyond the cap; worth a trend post in the 20/21 Oct 4 PM runs. No swap.
- Analytics: 3 followers, reels ~40-115 views, images ~1 reach, 0 shares. Kept reels-heavy. Risk: low.
- Env note: repo was checked out on a detached HEAD; ran `git checkout main` first.
- Script: content/scripts/batch_2026-10-19.py

## 2026-10-19 ~16:05 IST (cloud run, trend check)
- Nothing missing (19-21 Oct full, 22 Oct beyond 3-day cap). Trend check: no fresh on-brand trend found (Navratri religious side skipped). Verified IND vs NZ 1st T20I is Thu 22 Oct, Hagley Oval Christchurch, ~12:30 PM IST, so it's in office hours ("match during office lunch" angle). Queue it in the 20/21 Oct runs. No swap.

## 2026-10-20 ~16:05 IST (cloud run, trend check + fill)
- No morning entry for 20 Oct, so Thu 22 Oct was empty. Filled it:
  - 1000 mood story: "Thursday hai" match 12:30 / meeting 12:30 / kismat same.
  - 1300 reel `match-office` (scheduled-fixture post, IND vs NZ 1st T20I Thu 22 Oct, Hagley Oval, 12:30 PM IST, re-verified today): match shuru, main office mein -> excel + score + 'very productive' face -> monkey-puppet "manager peeche khada tha" -> manager: "Score kya hua?" (he was watching on mute in the 1 PM meeting). Goes live 30 min into the match. Shares: office group sends while the match is on.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `ek-minute`: Jethalal 4 reactions, boss "ek minute aana zara" -> kal wala mail? / 2019 wali galti? / PIP? / resume update -> "charger hai kya?". Shares: overthinking colleague tag. (Swapped off `jethalal-thinking` template: it carries another creator's watermark, avoid it.)
  - 2100 reel `salary-mehmaan`: 10:02 salary credited -> party plans -> trio shock, 4 SMS -> EMI/rent/card/SIP, "salary 1 minute ki mehmaan thi". Shares: universal salary-day pain.
  - 2130 question story: salary account mein kitni der tikti hai?
- Trend check: today is Dussehra (religious side, skip). No other fresh on-brand trend. Backlog `for-15th-of-month` is date-specific, left in backlog. No swap.
- Analytics: 3 followers, reels ~105-123 views, carousel 1 reach, 0 shares. Kept reels-heavy. Risk: low.
- Env note: system PIL was broken; `python -m pip install --force-reinstall --ignore-installed pillow` fixed it.
- Script: content/scripts/batch_2026-10-20.py

## 2026-10-21 ~09:10 IST (cloud run, morning fill)
- 21-22 Oct already full. Filled Fri 23 Oct (2 days out, evergreen only):
  - 1000 mood story: "Friday hai" body: office mein / dil: weekend pe / kaam: Monday pe.
  - 1300 reel `doctor-stress`: doctor "stress kam lo" -> EMI kam hogi? boss badal doge? -> Hide the Pain Harold, "fees Rs 800" -> "ab stress double, dawai: 'aaram karo'". Shares: the "bas thoda stress hai" friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `papa-at-25`: Buff Doge vs Cheems, 25 ki umar mein: Papa (ghar, scooter, 2 bachche) vs Main (3 roommates, 0 savings), footer "ek salary mein Papa ka poora ghar, meri sirf Maggi". Shares: peer-group adulting pain, tagged in roommate chats.
  - 2100 reel `papa-kitne-ka`: Papa "kitne ka liya?" -> asli Rs 4,999, bola Rs 1,200 -> 3 Idiots old man "itna mehnga?!" -> "hamare zamaane mein 40 ka aata tha", asli price batata toh main ghar ke bahar hota. Shares: universal desi kid move, very taggable.
  - 2130 question story: Papa ko kabhi kisi cheez ka ASLI price bataya hai?
- Trend check: generic India trend search returned nothing usable. Verified IND vs NZ 2nd T20I is Sat 24 Oct, Hagley Oval, ~12:30 PM IST (beyond the cap today; usable as a 'tomorrow' trend post in the 22 Oct runs). No swap: today/tomorrow already hold on-brand posts, and tomorrow's 1300 is the 1st T20I post.
- Analytics: 3 followers, reels ~50-115 views, images ~1 reach, 0 shares. Kept 2 reels + 1 image. Risk: low (papa jokes punch at the situation, not at parents).
- Env note: system PIL broken again (force-reinstalled pillow), numpy + imageio-ffmpeg needed installing.
- Script: content/scripts/batch_2026-10-21.py

## 2026-10-21 ~16:00 IST (cloud run, trend check)
- Nothing missing (21-23 Oct full, 24 Oct beyond 3-day cap). Trend check: IND vs NZ 1st T20I re-verified (Wisden: Thu 22 Oct, Hagley Oval, 20:00 local = 12:30 PM IST), already covered by tomorrow's 1300 `match-office` reel. Generic India trend search returned only undated/unreliable results. No swap.

## 2026-10-22 ~09:10 IST (cloud run, morning fill)
- 22-23 Oct already full. Filled Sat 24 Oct (2 days out, evergreen only):
  - 1000 mood story: "Saturday hai" alarm: band / body: phir bhi 6 baje uth gaya / plans: bistar.
  - 1300 reel `saturday-alarm`: weekdays alarm 7:00 snooze x5 -> Saturday no alarm, body 6 AM fresh -> Hide the Pain Harold "6 baje chhat ghoorte hue" -> "Aur Monday ko? phir 5 snooze, body ko bhi office se nafrat hai". Shares: universal, snooze-friend tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `weekend-plan`: Gru's Plan, Sat gym/laundry -> Sun kitaab/meal prep -> "pehle bas 5 min reels" x2, footer "Sunday raat 11 baje: 'agle weekend pakka'". (First draft "uthte hi 3 baj gaye" contradicted the 1300 reel, reworked.) Shares: tag the doom-scroll friend, meta since they're watching reels.
  - 2100 reel `upi-hisaab`: "bas ek chai pe milte hai" -> 3 ghante, Rs 2,437 bill -> Jethalal evil smile -> UPI request Rs 812.50, "dosti 10 saal ki, hisaab 50 paise ka". Shares: every friend group has this guy.
  - 2130 question story: group mein 50 paise ka bhi hisaab rakhne wala dost kaun hai?
- Trend check: IND vs NZ 1st T20I today (Wisden: Hagley Oval, 20:00 local = 12:30 PM IST) already covered by today's 1300 reel. Generic trend search returned nothing usable. No swap. 2nd T20I Sat 24 Oct is a candidate to swap into the 24 Oct 1300/2100 in tomorrow's runs (24th becomes 'tomorrow').
- Analytics: 3 followers, reels ~60-120 views, images ~1 reach, 0 shares. Kept 2 reels + 1 image. Risk: low.
- Env note: detached HEAD again (checked out main); pillow/numpy/imageio-ffmpeg force-reinstalled.
- Script: content/scripts/batch_2026-10-22.py

## 2026-10-22 ~16:00 IST (cloud run, trend check)
- Nothing missing (22-24 Oct full, 25 Oct beyond 3-day cap). Trend check: IND vs NZ 1st T20I result not verifiable yet (search only gave old fixtures), generic India trend search returned nothing usable or dated. No swap. Tomorrow's runs: 2nd T20I Sat 24 Oct becomes 'tomorrow' on 23 Oct, consider swapping 24 Oct 1300/2100 evergreen reel then.

## 2026-10-23 ~09:05 IST (cloud run, morning fill + trend swap)
- Trend swap (24 Oct = tomorrow): verified IND beat NZ in the 1st T20I on 22 Oct by 4 wkts with 2 balls left, chasing 226 (Cricinfo match report), and the 2nd T20I is Sat 24 Oct, Hagley Oval, 12:30 PM IST. Moved evergreen `2026-10-24_1300_saturday-alarm-reel` + its 1330 teaser to `content/backlog/` (saturday-alarm-reel, saturday-alarm-teaser-story; reusable on any Saturday).
  - 1300 reel `salary-chase`: "India ne 226 chase kar liya" -> pressure mein bhi 2 ball pehle -> Hide the Pain Harold "aur mera chase?" -> "salary tak 7 din, Rs 1,100, required rate Rs 157/din, wicket sab gir chuke". Goes live 30 min into the 2nd T20I. Shares: month-end broke friends, cricket group chats. (Avoided match-vs-safai angle, already posted 17 Oct.)
  - 1330 teaser story of it.
- Filled Sun 25 Oct (2 days out, evergreen only):
  - 1000 mood story: "Sunday hai" mera plan: kuch nahi / mummy ka plan: sab kuch / chai: teesri.
  - 1300 reel `kya-banau`: Mummy "aaj kya banau?" -> "kuch bhi" (rajma nahi, paneer nahi, bhindi bilkul nahi) -> 3 Idiots old man "toh khud bana le" -> 1 ghante baad wahi dal chawal. Shares: universal Sunday ghar scene.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `sharma-ji-jogging`: Woman Yelling at Cat, Sunday 12 baje utha toh Mummy "Sharma ji ka beta 6 baje uthta hai!" vs Main "uski salary bhi 6 guna hai", footer "comparison karna hai toh poora karo". Shares: everyone has a Sharma ji ka beta. (First render labels too cramped, shortened.)
  - 2100 reel `dhaniya-pudina`: "bas 3 cheez le aa" -> phone pe 6 aur -> Gajab bezzati -> "ye pudina hai", 25 saal ka, salary leta hu, dhaniya nahi pehchanta. Shares: taggable, light self-roast.
  - 2130 question story: sabzi lene gaye aur galat cheez laaye ho?
- Analytics: 3 followers, reels ~60-120 views, images ~1 reach, 0 shares. Kept 2 reels + 1 image. Risk: low (cricket joke is about my salary, not players; mom jokes punch at the situation).
- Env note: detached HEAD again (checked out main); pillow/numpy/imageio-ffmpeg force-reinstalled.
- Script: content/scripts/batch_2026-10-23.py

## 2026-10-23 ~16:00 IST (cloud run, trend check)
- Nothing missing (23-25 Oct full, 26 Oct beyond 3-day cap). Trend check: today's India trending results were politics (exam-leak protests), a death case and festival accident clips, all HARD LIMITS. Cricket angle already covered by tomorrow's 1300 `salary-chase` reel (2nd T20I). No swap.

## 2026-10-24 ~09:05 IST (cloud run, morning fill)
- 24-25 Oct already full. Filled Mon 26 Oct (2 days out, evergreen only, Monday office theme):
  - 1000 mood story: "Monday hai" alarm: 4 baar snooze / chai: 2 glass / energy: 9%.
  - 1300 reel `weekend-kaisa`: manager "weekend kaisa raha?" -> asli weekend (Sat 6 baje neend khuli, Sun mummy ka 'bas ek kaam', aaram 0) -> Hide the Pain Harold -> "bahut badhiya sir, fresh hu", andar se Friday ka wait shuru. Shares: office colleague tag, ties into Sat/Sun posts.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `monday-buttons`: Two Buttons, Monday 7:45 AM: "Leave le lu" vs "Office jaake rou", sweating guy = Main, footer "dono mein salary same, dard alag". (First labels too small, shortened.) Shares: every Monday sick-leave drafter.
  - 2100 reel `maps-jhooth`: Maps "office 22 min" at 9:15 -> 9:40 same signal, "sabse fast route" -> waiting skeleton 10:30 -> manager "jaldi nikla karo", "sir jaldi hi nikla tha, Google Maps jhooth bolta hai". Shares: commuter group chats, no city named.
  - 2130 question story: Monday ko 'weekend kaisa raha' pe kabhi sach bola hai?
- Trend check: searches for today's trends/2nd T20I came back with stale results only. Today's 1300 `salary-chase` reel only cites the 1st T20I result, which was verified on Cricinfo yesterday, so it's safe. No swap.
- Analytics: 3 followers, reels ~105-122 views, images 1-2 reach, 0 shares. Kept 2 reels + 1 image. Risk: low.
- Env note: numpy missing again (force-reinstalled pillow/numpy/imageio-ffmpeg).
- Script: content/scripts/batch_2026-10-24.py

## 2026-10-24 ~16:00 IST (cloud run, trend check)
- Nothing missing (24-26 Oct full, 27 Oct beyond 3-day cap). Trend check: 2nd T20I (NZ 180/5, India chasing 181) still in progress with no confirmed result, and today's 1300 `salary-chase` reel already covered cricket. No swap. Env note: detached HEAD again (checked out main).

## 2026-10-25 ~09:00 IST (cloud run, morning fill)
- 25-26 Oct already full. Filled Tue 27 Oct (2 days out, evergreen only):
  - 1000 mood story: "Tuesday hai" Monday ka hangover: baaki / Friday: 3 din door / energy: 14%.
  - 1300 reel `food-fees`: app pe biryani Rs 249 -> checkout delivery/platform/packaging/small cart fee + GST -> Hera Pheri trio shock -> "Rs 412. kal se ghar ka khana", kal bhi order kiya, baaki sab meri izzat ka. No app named. Shares: everyone has stared at food-app fees.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `google-doctor`: Drake, halka sa sir dard: doctor ko dikhana (no) vs Google pe symptoms padh ke 4 bimaari confirm karna (yes), footer "raat 2 baje tak will bhi likh di". Shares: tag the hypochondriac friend.
  - 2100 reel `khana-khaya`: PG raat 10 baje, Mummy "khana khaya?" -> "haan mummy, dal sabzi roti" -> Monkey Puppet, asli plate teesre din ki Maggi -> Mummy "aawaz kamzor kyu hai?", 1000 km door se Maggi pakad li. Shares: every PG/hostel kid, sibling tags.
  - 2130 question story: Mummy ko 'khana kha liya' bolke kabhi Maggi khayi hai?
- Trend check: 2nd T20I (24 Oct) result not indexed yet; generic India trend search returned nothing dated or usable. No swap.
- Analytics: 3 followers, reels ~100-120 views (24 Oct 2100 reel not counted yet), images 1 reach, 0 shares. Kept 2 reels + 1 image. Risk: low ("will likh di" is self-roast hypochondria, no real death/tragedy).
- Env note: detached HEAD again (checked out main); pillow/numpy/imageio-ffmpeg force-reinstalled with --ignore-installed.
- Script: content/scripts/batch_2026-10-25.py

## 2026-10-25 ~16:00 IST (cloud run, trend check)
- Nothing missing (25-27 Oct full, 28 Oct beyond 3-day cap). Trend check: the 2nd T20I (24 Oct) result still isn't indexed, and the generic India trend search returned nothing dated or usable. No swap. Next: Diwali (bonus/safai/sale angles) can come into the slots once it falls within today/tomorrow. Env note: detached HEAD again (checked out main).

## 2026-10-26 ~09:00 IST (cloud run, morning fill)
- 26-27 Oct already full. Filled Wed 28 Oct (2 days out, evergreen only):
  - 1000 mood story: "Wednesday hai" hafta: aadha gaya / weekend: abhi bhi door / energy: 22%.
  - 1300 reel `koi-doubt`: Sir "koi doubt?" -> "nahi sir, sab clear hai" -> Hera Pheri 'dhak dhak horela hai' -> meeting ke baad colleague ko DM "bhai kaam kya bola?", usko bhi nahi pata. Shares: office colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `theek-hu` (mascot post, brand): "Desi Dictionary: 'theek hu' ka asli matlab": theek hu = 3 din se neend nahi, bas chal raha hai = kuch nahi chal raha, busy hu = reels dekh raha hu. Shares: send to the friend who always says 'theek hu'.
  - 2100 reel `bas-5-min`: dost "bas 5 min mein pahunch raha" -> 7:45 live location abhi bhi ghar pe -> Hera Pheri 'ab tak toh usko aa jaana chahiye tha' -> 9 baje "bhai traffic tha", nahane hi 8 baje gaya. Shares: every friend group's late guy.
  - 2130 question story: group mein 'bas 5 min' bolke 1 ghanta lagane wala kaun hai?
- Trend check: Diwali 2026 is 8 Nov (adhik maas year, Drik Panchang per search), so bonus/safai/sale angles are not today/tomorrow yet. IND vs NZ 3rd T20I is Tue 27 Oct (Wellington); start time and 2nd T20I result not verifiable in search, cricket already had 2 reels. No swap.
- Analytics: 3 followers, reels ~95-110 reach (24-25 Oct 2100 reels not counted yet), images 1 reach, 0 shares. Kept 2 reels + 1 image, made the image a mascot post. Risk: low.
- Env note: detached HEAD again (checked out main); pillow/numpy/imageio-ffmpeg force-reinstalled with --ignore-installed.
- Script: content/scripts/batch_2026-10-26.py

## 2026-10-26 ~16:00 IST (cloud run, trend check)
- Nothing missing (26-28 Oct full, 29 Oct beyond 3-day cap). Trend check: generic India trend search returned only undated/unreliable pages; IND vs NZ 2nd T20I result still not indexed, 3rd T20I is tomorrow but start time unverifiable. Diwali (8 Nov) still too far for today/tomorrow. No swap. Env note: detached HEAD again (checked out main).

## 2026-10-27 ~09:00 IST (cloud run, morning fill)
- 27-28 Oct already full. Filled Thu 29 Oct (2 days out, evergreen only):
  - 1000 mood story: "Thursday hai" Friday: bas kal / salary: 3 din door / energy: 31%.
  - 1300 reel `cab-cancel`: office cab 'driver 2 min away' -> 15 min baad ab bhi 2 min away -> ride cancel, Panchayat 'Dekh raha hai na Binod' -> cancel usne kiya, cancellation fee mujhse kati, late mark bhi mujhe. No app named. Shares: commute reels are our best (maps-jhooth 208 views), office colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `budget-clown`: Clown Applying Makeup, "Har mahine ka budget plan": paise bachaunga / Excel sheet bana di / bas ek chhota sa order / 29 tareekh: Rs 312 bache, footer "Excel mein savings, account mein clown". Posts on the 29th itself. Shares: the 'is mahine pakka bachaunga' friend. (Relabelled last line + mood story for cleaner wraps.)
  - 2100 reel `bas-ek-episode`: raat 11 'bas ek episode' -> 1:30 AM 'next episode in 5' -> 3 AM Roll Safe 'soya hi nahi toh late kaise uthunga' -> 9:30 standup 'kal kya kiya?' 'research'. No show named. Shares: binge-watcher friend tag.
  - 2130 question story: 'bas ek episode' bolke sabse late kitne baje soye ho?
- Trend check: IND vs NZ 3rd T20I / generic India trends for today not verifiable in search (only old results). No swap. Backlog (15-taareekh carousel, Saturday alarm reel) doesn't fit Thursday, left there.
- Analytics: 3 followers, reels ~100-200 views (26 Oct maps-jhooth 208, best so far), images 0-1 reach, 0 shares. Leaning into commute/office reels. Risk: low (cab joke punches at the situation, not drivers).
- Env note: `pip` points to py3.13 while `python` is 3.11; used `python -m pip install --ignore-installed pillow numpy imageio-ffmpeg`.
- Script: content/scripts/batch_2026-10-27.py

## 2026-10-27 ~16:00 IST (cloud run, trend check)
- Nothing missing (27-29 Oct full, 30 Oct beyond 3-day cap). Trend check: generic India trend search and IND vs NZ 3rd T20I search returned only old results (2019-2023), nothing verifiable for today. Today's 2100 `khana-khaya` reel stays. No swap. Env note: detached HEAD again (checked out main).

## 2026-10-28 ~09:00 IST (cloud run, morning fill)
- 28-29 Oct already full. Filled Fri 30 Oct (2 days out, evergreen only):
  - 1000 mood story: "Friday hai" weekend: 6 baje / kaam: Monday / energy: 9%.
  - 1300 reel `pahunch-ke-call`: Mummy 'pahunch ke call karna' -> phone silent, bhool gaya, 3 ghante -> 23 missed calls, Hera Pheri 'dhak dhak' -> call back: 'pahunch gaya?' 'haan', phir 40 min lecture 'call karna' pe. Shares: the friend who never calls after reaching (parents reels do ~120-170 views).
  - 1330 teaser story of the 1300 reel.
  - 1730 image `bank-trade-offer`: Trade Offer, "Month end pe bank ka trade offer": i receive Rs 590 'minimum balance' charge / you receive ek SMS 'Dear Customer', footer "Balance minimum, charge maximum". No bank named. Posts on the 30th (month end). Shares: the 3-digit-balance friend.
  - 2100 reel: gap filler from backlog, `saturday-alarm` (weekday 5 snoozes vs Saturday 6 AM wide awake). Fits Friday night. Its old teaser story stays in backlog (1330 teaser goes to the new 1300 reel).
  - 2130 question story: Saturday ko bina alarm ke kitne baje uth jaate ho? (ties to the 2100 reel)
- Trend check: generic India trend search returned only template/spam pages, nothing dated or verifiable. No swap.
- Analytics: 3 followers, reels ~100-200 views (biryani-fees 167, maps-jhooth 208), images still 0-1 reach and 0 shares across the board. Kept 1 image/day per routine, but images look close to zero distribution; worth the owner checking. Risk: low.
- Env note: `python -m pip install --ignore-installed pillow numpy imageio-ffmpeg` needed again.
- Script: content/scripts/batch_2026-10-28.py

## 2026-10-28 ~16:00 IST (cloud run, trend check)
- Nothing missing (28-30 Oct full, 31 Oct beyond 3-day cap). Trend check: headlines today = exam paper-leak protests/minister resignation (politics, hard limit), cyclone Arnab on Andhra coast (disaster, hard limit), Jio IPO listing (only one headline, not verifiable with a date, and centres on a real businessman: skipped), IND sealed T20I series vs NZ (cricket already done twice, 4th T20I 30 Oct per single source). Today's 2100 `bas-5-min` reel stays. No swap.

## 2026-10-29 ~09:00 IST (cloud run, morning fill)
- 29-30 Oct already full. Filled Sat 31 Oct (2 days out, evergreen only):
  - 1000 mood story: "Saturday hai" alarm: band / plan: kuch nahi / energy: 40%.
  - 1300 reel `udhaar-dost`: 6 mahine se gayab dost 'bhai kaisa hai, bahut yaad aayi' -> main: shayad mera Rs 2000 lautayega -> Phir Hera Pheri 'Paisa laya?' -> 'bhai 3000 de de', purane 2000 ka zikr bhi nahi. First use of paisa-laya. Shares: everyone has an udhaar friend to tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `alternate-saturday`: Two Guys on a Bus (first use), "Saturday subah 9 baje": main alternate Saturday working (rock side) / dost 'bhai brunch chalein?' (sunny side). Shares: colleague tag.
  - 2100 reel `saturday-raat`: dost 'aaj bahar chalte hai' -> Buff Doge vs Cheems 18 vs 26 -> 9:30 khichdi, lights band, 'bas 5 min' -> 2:47 AM still awake, bas bina mazze ke. Shares: the 'thak gaya hu bhai' friend.
  - 2130 question story: Saturday raat: bahar party ya ghar pe khichdi + reels? (ties to 2100 reel)
- Trend check: search returned only undated/template pages, nothing verifiable for today. Today's 2100 `bas-ek-episode` stays. No swap. Backlog untouched.
- Analytics (28 Oct night): 3 followers, 1300 reels steady ~110-210 views, but several 2100 reels show 0 reach (24, 25, 28 Oct) and images still 0-1 reach. 28 Oct 2100 may just be too fresh; 24/25 Oct zeros worth the owner checking (publish/insights issue vs real). Risk: low.
- Env note: detached HEAD again; `python -m pip install --ignore-installed pillow numpy imageio-ffmpeg` needed again.
- Script: content/scripts/batch_2026-10-29.py

## 2026-10-29 ~16:00 IST (cloud run, trend check)
- Nothing missing (29-31 Oct full, 1 Nov beyond 3-day cap). Trend check: generic India trend search gave only undated/spam pages. Verified IND vs NZ 4th T20I is Fri 30 Oct, Eden Park, 12:30 PM IST (Wisden/ESPN fixtures). Office-hours-match angle already used (22 Oct `match-office` reel), series already sealed, so it's not worth swapping out tomorrow's evergreen `pahunch-ke-call` reel. Today's 2100 `bas-ek-episode` stays. No swap, backlog untouched.

## 2026-10-30 ~09:00 IST (cloud run, morning fill)
- 30-31 Oct already full. Filled Sun 1 Nov (2 days out, evergreen only; also 1st of the month):
  - 1000 mood story: "1 tareekh + Sunday" naya mahina: shuru / naya main: kal se / energy: 30%.
  - 1300 reel `naya-mahina`: "Naya mahina, naya main" -> plan (6 baje uthna, gym, budget, ghar ka khana) -> Raju confident pose (first use of raju-waiting-pose) -> "Aaj toh Sunday hai. Naya main kal se. Waise 10 mahine se 'kal se' hi hai". Shares: the 'is baar serious hu' friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `sunday-presentation`: They Don't Know (first use), "Sunday shaam family ke saath hasta hua main. Inhe nahi pata kal 10 baje wali presentation ki ek slide bhi nahi bani", footer "Chehra Sunday, dimaag Monday". Label zone overlapped the figure's head, so the joke moved into the caption band. Shares: colleague tag.
  - 2100 reel `pakka-plan`: group chat 'is Sunday pakka milte hai' -> 'thoda late / shayad nahi / seen' -> Hera Pheri 'ab tak toh aa jaana chahiye tha' -> 'next Sunday pakka', group name 'Goa Plan 2019'. Shares: built to be dropped into friend groups.
  - 2130 question story: tumhare group ka 'pakka plan' last kab sach mein hua tha? (ties to 2100 reel)
- Trend check: search returned only undated/spam pages and January IND vs NZ results, nothing verifiable for today. Today's 2100 `saturday-alarm` stays. No swap, backlog untouched.
- Analytics (29 Oct night): still 3 followers. 1300 reels steady ~110-210 views, 2100 reels keep showing 0 reach (24, 25, 28, 29 Oct), images 0-1 reach, 0 shares on everything. The 2100 zeros look systematic, not random: owner should check whether evening reels actually go live/distribute (or move the second reel earlier, e.g. 1800). Risk: low.
- Script: content/scripts/batch_2026-10-30.py

## 2026-10-30 ~16:00 IST (cloud run, trend check)
- Nothing missing (30 Oct-1 Nov full, 2 Nov beyond 3-day cap). Trend check (Trends24/twitter-trending, 29 Oct snapshots): Karwa Chauth (festival whose jokes centre on the fast/ritual side: skipped), Jio IPO listing / Ambani family (real people: skipped), Bigg Boss 20 contestants (real people: skipped), plus political hashtags. IND vs NZ 4th T20I today already ruled out yesterday. Today's 2100 `saturday-alarm` stays. No swap, backlog untouched.

## 2026-10-31 ~09:00 IST (cloud run, morning fill)
- 31 Oct-1 Nov already full. Filled Mon 2 Nov (2 days out, evergreen only):
  - 1000 mood story: "Monday + 2 tareekh" salary: aa gayi / motivation: nahi aayi / energy: 15%.
  - 1300 reel `friday-kya-kiya`: Monday standup, manager 'Friday kya kiya tha?' -> dimaag: sirf 5:59 pe laptop band kiya yaad hai -> Monkey Puppet (first use) -> "'Sir, pending items pe tha'. Kaunse items? Wo bhi pending hai". Shares: colleague tag on a Monday.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `ek-minute-kaam`: Epic Handshake (first use), Mummy x Manager agreeing on "'Bas ek minute ka kaam hai'", footer "Ek minute = 2 ghante". Shares: mom + office crossover, very taggable.
  - 2100 reel `ghar-ka-it-support`: Papa 'office mein karte kya ho?' -> 'cloud migration, stakeholder alignment' -> Hera Pheri trio shock -> "Papa: 'accha, toh printer theek kar do'. 3 saal se ghar ka IT support bhi main hu". Shares: every desi techie's family story.
  - 2130 question story: ghar walo ko tumhari job kya lagti hai? (ties to 2100 reel)
- Trend check: search returned only undated/spam pages, nothing verifiable for today. Today's 2100 `saturday-raat` stays. No swap, backlog untouched.
- Analytics (30 Oct night): still 3 followers, 0 shares on everything. 1300 reels ~100-140 views; 30 Oct 2100 reel got 118 views, so the 2100 zero-reach pattern broke once. Images still 0 reach. Risk: low.
- Env note: `python -m pip install --ignore-installed pillow numpy imageio-ffmpeg` needed again.
- Script: content/scripts/batch_2026-10-31.py

## 2026-10-31 ~16:00 IST (cloud run, trend check)
- Nothing missing (31 Oct-2 Nov full, 3 Nov beyond 3-day cap). Trend check: generic India search gave only undated/spam pages. Verified IND vs NZ 5th T20I is Sun 1 Nov, Seddon Park, 12:30 PM IST (Wisden/ESPN fixtures), but the series is already sealed and cricket angles were used twice, so it's not worth swapping tomorrow's evergreen `naya-mahina` reel (1st of month fits better). Halloween skipped (weak desi fit). Today's 2100 `saturday-raat` stays. No swap, backlog untouched.

## 2026-11-01 ~09:00 IST (cloud run, morning fill)
- 1-2 Nov already full. Filled Tue 3 Nov (2 days out, evergreen only):
  - 1000 mood story: "Tuesday hai" Monday ka excuse: khatam / Friday: abhi bahut door / energy: 20%.
  - 1300 reel `6-baje-nikalna`: 5:55 'aaj 6 baje pakka nikal raha hu' -> plan 5:57/5:58/5:59 -> Phir Hera Pheri trio running (first use) -> lift mein manager: 'perfect timing, quick call walk karte hue', ghar 9:40. Shares: colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `naya-course`: Distracted Boyfriend (first use), "Mera har mahine ka self improvement": main eyeing naya course 'AI seekho 30 din mein' over pichhle 7 courses (12% done), footer "Cart full, completion 0%". No platform named. Shares: the 10-adhure-courses friend.
  - 2100 reel `shaadi-mein-fasa`: relative ki shaadi 'bas 10 min' -> aunty: package kitna / itna hi / Sharma ji ka beta -> Welcome Dr Ghunghroo sofa (first use) -> "'Aur shaadi kab kar rahe ho?'" khana laga nahi, 10 min = 2 ghante. Wedding season (Nov) but no festival/religious angle. Shares: relatives pain, tag the unmarried friend.
  - 2130 question story: shaadi mein relatives ka sabse irritating sawaal? (ties to 2100 reel)
- Trend check: search returned only undated/spam pages, nothing verifiable for today. Today's 2100 `pakka-plan` stays. No swap, backlog untouched.
- Analytics (31 Oct night): still 3 followers, 0 shares on everything. All three 31 Oct posts show 0 reach, including the 1300 reel (1300 reels had been steady ~100-170). Could be insights lag, but if 1 Nov's snapshot shows it again the owner should check the account (possible distribution drop). Risk: low.
- Env note: detached HEAD again; `python -m pip install --ignore-installed pillow numpy imageio-ffmpeg` needed again.
- Script: content/scripts/batch_2026-11-01.py

## 2026-11-01 ~16:00 IST (cloud run, trend check)
- Nothing missing (1-3 Nov full, 4 Nov beyond 3-day cap). Trend check: generic India search gave only calendar/undated pages; the IND vs NZ 5th T20I result couldn't be verified (only older series came up), so no cricket swap. Ahoi Ashtami today is religious, so skipped. Today's 2100 `pakka-plan` stays. No swap, backlog untouched.
- Heads-up for the next fills: search results say Diwali is Sun 8 Nov 2026 (re-check before using). Diwali gift/safai/bonus jokes already ran 15-17 Oct, so use fresh angles only (sale cart, last-day leave, relatives' visits, post-Diwali Monday) in the 6-8 Nov slots.
- Analytics: latest.json is still the 31 Oct snapshot (no newer nightly refresh). Still 3 followers and 0 reach on all of 31 Oct's posts, so the possible distribution drop is unconfirmed but still worth the owner checking.

## 2026-11-02 ~09:00 IST (cloud run, morning fill)
- 2-3 Nov already full. Filled Wed 4 Nov (2 days out, evergreen; Diwali-week leave is a fixed-date office angle, not a trend):
  - 1000 mood story: "Wednesday hai" Diwali chutti: pending / kaam: double / energy: 25%.
  - 1300 reel `diwali-leave`: 'Sir, 6 se 9 chutti chahiye' -> manager 'saari team ek saath chutti pe? deadline?' -> Panchayat Bhushan (first use) as manager ka dimaag -> "Chutti approve ho gayi. 'Bas laptop ghar le jaana, emergency ke liye.' Emergency roz 11 baje". Office/leave only, no religious side. Shares: every colleague waiting on Diwali leave approval this week.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `busy-dikhna`: Expanding Brain (first use), "Office mein busy dikhne ke tareeke": kaam karo -> Excel khula rakho -> mouse hilate raho, green dot on -> 'offline lete hai' bolo, footer "Promotion bhi offline hi hai". Shares: colleague tag.
  - 2100 reel `papa-forward`: Papa ka 7 AM family group forward ('3 glass garam paani, 100 saal, doctor bhi shocked') -> 'Papa ye fake hai' -> Abba nahi manenge (first use) -> "'Tumse zyada padha hua hu'. Forward 4 aur groups mein gaya, ab mujhe bhi 3 glass paani". Harmless made-up health forward, no politics/religion. Shares: siblings sharing family-group pain.
  - 2130 question story: family group ka sabse best forward? (ties to 2100 reel)
- Trend check: generic India search gave only undated/spam pages, nothing verifiable. Diwali re-verified as Sun 8 Nov 2026 (multiple panchang sources). Today's 2100 `ghar-ka-it-support` stays. No swap, backlog untouched.
- Analytics (1 Nov night): still 3 followers, 0 shares on everything. 1 Nov reels recovered (1300: 145 views, 2100: 108 views) so the 31 Oct zero looks like a one-off. Images stay at ~1 reach every day: the 1730 image slot is basically dead; owner may want to swap it for a third reel or carousel. Risk: low.
- Env note: detached HEAD again; pillow/numpy/imageio-ffmpeg reinstall needed again.
- Script: content/scripts/batch_2026-11-02.py

## 2026-11-02 ~16:00 IST (cloud run, trend check)
- Nothing missing (2-4 Nov full, 5 Nov beyond 3-day cap). Trend check: generic India search gave only undated/spam pages; one source lists an IND vs NZ ODI on Wed 4 Nov (Eden Park) but it's single-sourced and unverified, and Wed 4 Nov's slots already hold the Diwali-leave/office set, so no cricket swap. Today's 2100 `ghar-ka-it-support` stays. No swap, backlog untouched.

## 2026-11-03 ~09:00 IST (cloud run, morning fill)
- 3-4 Nov already full. Filled Thu 5 Nov (2 days out, evergreen only):
  - 1000 mood story: "Thursday hai" Friday: kal / kaam: aaj hi chahiye / energy: 30%.
  - 1300 reel `raat-ka-message`: Boss 10:47 PM 'are you there?' -> reply/nahi/seen dilemma -> Hera Pheri Babu Bhaiya 'Bilkul risk ne lene ka' (first use) -> "'Sorry sir, so gaya tha'. Sach: raat bhar phone ghoorta raha". Shares: colleague tag, every desi with a late-night-texting boss.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `salary-pigeon`: Is This A Pigeon (first use), "Har mahine 5 tareekh ko": Main / Salary ka SMS / "Kya ye savings hai?", footer "Nahi beta, ye EMI ka hai". Shares: salary/EMI pain, tag the 'is baar bachaunga' friend.
  - 2100 reel `5-saal-baad`: Interview 'where do you see yourself in 5 years?' -> 'leadership role, growth hi growth' -> Hide the Pain Harold as 5 saal baad -> "Same company, same chair. Title mein 'Senior' lag gaya, salary ne interview suna hi nahi". Shares: colleague tag.
  - 2130 question story: interview mein sabse bada jhooth kya bola tha?
- Trend check: generic India search gave only undated/spam pages, nothing verifiable. Today's 2100 `shaadi-mein-fasa` stays. No swap, backlog untouched.
- Analytics (2 Nov night): still 3 followers, 0 shares on everything. Reels steady ~110-130 views, 1730 images still reach 1. Kept the image slot per ROUTINE.md, but the owner should decide on replacing it with a third reel. Risk: low.
- Env note: detached HEAD again; background pip install hung, a foreground reinstall of pillow/numpy/imageio-ffmpeg worked.
- Script: content/scripts/batch_2026-11-03.py

## 2026-11-03 ~16:00 IST (cloud run, trend check)
- Nothing missing (3-5 Nov full, 6 Nov beyond 3-day cap). Trend check: generic India search gave only undated/spam pages. Verified IND vs NZ 1st ODI is Wed 4 Nov, Eden Park, ~7:30 AM IST (Outlook/Khel Now/ESPN agree). Not swapped: the match ends ~3:30 PM IST with an unknown result, so tomorrow's 2100 `papa-forward` would need a result-based joke we can't write yet; the 1300 slot is the fixed-date `diwali-leave` reel; cricket angles already used twice. Possible angle for a later ODI (7/10 Nov, morning IST start): "office meeting mein chupke se score check". Today's 2100 `shaadi-mein-fasa` stays. No swap, backlog untouched.

## 2026-11-04 ~09:00 IST (cloud run, morning fill)
- 4-5 Nov already full. Filled Fri 6 Nov (2 days out, evergreen; Diwali-week travel/leave are fixed-date angles, no religious side):
  - 1000 mood story: "Friday hai" weekend: aa raha / kaam: abhi bhi pending / energy: 40%.
  - 1300 reel `tatkal-ticket`: 10:00:00 AM tatkal khula, ghar jaana hai -> captcha galat/OTP late/payment loading -> Phir Hera Pheri Raju laughing (first use) as 'wo dost jisne 2 mahine pehle book kiya' -> "Status: WL 247. Bus wala 3 guna fare, is baar ghar sirf video call pe". AC tatkal 10 AM checked (multiple guides, not official IRCTC). Shares: everyone travelling home this week, tag the planner friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `aadhi-team-chutti`: Squidward Window (first use), "Diwali wala Friday: aadhi team gayab", footer "Mera leave request: abhi bhi 'pending'". Shares: colleague tag, the one already on leave.
  - 2100 reel `monday-quick-call`: Friday 5:58 PM manager 'Monday quick call, kuch discuss karna hai' -> weekend overthinking (galti? appraisal? layoff?) -> This Is Fine (as Sunday raat 2 baje) -> "Monday 10 baje: 'team lunch Wednesday ko rakh le?'". Shares: universal office anxiety, colleague tag.
  - 2130 question story: manager ka sabse darawna message kya hai? (ties to 2100 reel)
- Trend check: generic India search gave only undated/spam pages. IND vs NZ 1st ODI is on now (result after ~3:30 PM IST), left for the 4 PM run to judge a swap of today's 2100 `papa-forward`. No swap, backlog untouched.
- Analytics (3 Nov night): still 3 followers, 0 shares on everything. Reels steady ~105-135 views, 1730 images still reach 1. Image slot kept per ROUTINE.md; owner decision on a third reel still open. Risk: low.
- Env note: detached HEAD again; pillow/numpy/imageio-ffmpeg reinstall needed again.
- Script: content/scripts/batch_2026-11-04.py

## 2026-11-04 ~16:00 IST (cloud run, trend check)
- Nothing missing (4-6 Nov full, 7 Nov beyond 3-day cap). Trend check: IND vs NZ 1st ODI (Eden Park, today) result not indexed yet; the only "India win by 4 wickets" hits were the Jan 2026 Vadodara ODI, so no verified result to joke on. Generic India search gave only undated/spam pages. Today's 2100 `papa-forward` stays. No swap, backlog untouched.

## 2026-11-05 ~09:00 IST (cloud run, morning fill)
- 5-6 Nov already full. Filled Sat 7 Nov (2 days out, evergreen; day before Diwali but no festival angle used):
  - 1000 mood story: "Saturday hai" neend: abhi bhi kam / mummy ka khaana: full / energy: 60%.
  - 1300 reel `patla-mota`: Ghar pahunchte hi mummy 'kitna patla ho gaya' -> 4 paratha, 2 katori kheer, 'bas ek aur' -> Welcome Uday Shetty (first use) as Papa teesre din -> "'Itna mota kaise ho gaya?' Same beta, same hafta". Shares: everyone home for the holidays, tag the friend who comes back 3 kilo heavier.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `linkedin-thrilled`: 3 Idiots Chatur speech (first use), "LinkedIn pe main: 'Thrilled to share, new role started!'", footer "Asli mein: same kaam, naya Excel". Shares: colleague tag.
  - 2100 reel `mummy-free-ho`: Mummy 'free ho toh call karna, ek baat batani hai' -> panic -> Jethalal thinking 4-panel (koi bimaar? paise? rishta? result?) -> "Call pe mummy: 'Wo Netflix ka password kya tha? TV maang raha hai'". Shares: universal mummy-message anxiety, IT-support kid.
  - 2130 question story: mummy ka sabse darawna message kya hota hai? (ties to 2100 reel)
- Trend check: IND vs NZ 1st ODI (4 Nov) result still not indexed (search only returns Jan 2026 / older matches), nothing else verifiable. Today's 2100 `5-saal-baad` stays. No swap, backlog untouched.
- Analytics (4 Nov night): still 3 followers, 0 shares/saves on everything. Reels ~80-130 reach (2100 papa-forward dipped to 82), 1730 images still reach 1. Image slot kept per ROUTINE.md; owner decision on a third reel still open. Risk: low.
- Env note: detached HEAD again (checked out main from origin); pillow/numpy/imageio-ffmpeg reinstall needed again.
- Script: content/scripts/batch_2026-11-05.py

## 2026-11-05 ~16:00 IST (cloud run, trend check)
- Nothing missing (5-7 Nov full, 8 Nov beyond 3-day cap). Trend check: generic India search gave only undated/spam pages; IND vs NZ 1st ODI (4 Nov) result still not indexed (only Jan 2026 Vadodara hits). Nothing verified to joke on. Today's 2100 `5-saal-baad` and tomorrow's slots stay. No swap, backlog untouched.

## 2026-11-06 ~09:00 IST (cloud run, morning fill)
- ALERT: 5 Nov 1730 image `salary-pigeon` was published 3 TIMES on Instagram (12:00/12:01/12:02 UTC, 3 media ids in analytics) and the folder still ended up in `content/failed/`. Looks like the publisher retried after a false failure. Owner should delete 2 duplicates manually and check the publish logs; not touching publish code per ROUTINE.md.
- 6-7 Nov already full. Filled Sun 8 Nov (Diwali day, verified again; only soan papdi/relatives/chutti angles, no religious side):
  - 1000 mood story: "Diwali Sunday ko" extra chutti: 0 / relatives: aane wale / energy: 50%.
  - 1300 reel `soan-papdi`: Soan papdi ka ek dabba -> route map padosi aunty -> hum -> mama ji -> chachi -> Monkey Puppet "5 din baad, doorbell" -> "Wahi dabba wapas aaya, sticker pe humari handwriting, kisi ne khola tak nahi". Shares: every desi house with 4 dabbe pending.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `package-kitna`: 3 Idiots interview 'salary kitni' (first use), "Diwali pe chacha ji, mithai se bhi pehle:", footer "'Toh beta, package kitna hai ab?'". Shares: tag the friend whose package the whole khandaan learns today.
  - 2100 reel `diwali-sunday`: "Is saal Diwali kis din? Sunday." -> extra chutti 0 / bonus 'next quarter' / kal 9:30 standup -> Panchayat 'Gajab bezzati' as office group chat -> Monday manager "Hope everyone had a restful long weekend! Kaunsa long, sir?". Shares: colleague tag on Diwali night.
  - 2130 question story: aaj relatives ne sabse darawna sawaal kya pucha?
- Trend check: IND vs NZ 1st ODI (4 Nov) result still not indexed; 2nd ODI is Sat 7 Nov (Wellington). No swap, backlog untouched.
- Analytics (5 Nov night): still 3 followers, 0 shares/saves. Reels steady ~100-120 reach, images reach 1. Risk: low.
- Env note: detached HEAD; `python` (3.11) has a broken PIL, used `python3.13` which has pillow/numpy/imageio-ffmpeg.
- Script: content/scripts/batch_2026-11-07.py

## 2026-11-06 ~16:00 IST (cloud run, trend check)
- Nothing missing (6-8 Nov full, 9 Nov beyond 3-day cap). Trend check: IND vs NZ 1st ODI (4 Nov) result still not indexed (only Jan 2026 Vadodara hits); generic India search gave only undated/old pages. Nothing verified to joke on. Today's 2100 `monday-quick-call` and tomorrow's slots stay. No swap, backlog untouched. Duplicate `salary-pigeon` alert from the morning run still stands for the owner.

## 2026-11-07 ~09:00 IST (cloud run, morning fill)
- 7-8 Nov already full. Filled Mon 9 Nov (2 days out, evergreen; 8 Nov 2100 already does the Monday-after-Diwali manager joke, so no repeat):
  - 1000 mood story: "Chutti ke baad Monday" neend: ghar pe chhoot gayi / inbox: 214 unread / energy: 10%.
  - 1300 reel `mummy-ka-bag`: Mummy 'bas thoda sa pack kiya hai' -> 2 kilo laddoo, 3 dabbe achaar, 1 litre ghee -> Phir Hera Pheri 'Abhi maza ayega na bhidu' (first use) as airport counter wala -> "Bag 23 kg: 4 kg kapde, 19 kg mummy ka pyaar, extra baggage Rs 3,400". Shares: everyone heading back to the city after the holidays, tag the friend with the ghee bag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `meeting-ka-agenda`: Panchayat office meeting (first use), "Monday 10 baje ki meeting jo ek mail ho sakti thi:", footer "Agenda: agli meeting kab rakhein". Shares: colleague tag.
  - 2100 reel `3-baje-meeting`: post-lunch 3 PM meeting, aankhein band / camera on -> Welcome scene (first use) for 'any thoughts, team?' -> "Maine bola 'agreed sir', baad mein pata chala wo task ab mera hai". Shares: tag the camera-on sleeper.
  - 2130 question story: mummy ne is baar bag mein sabse ajeeb cheez kya pack ki? (ties to 1300 reel)
- Trend check: IND vs NZ 2nd ODI (7 Nov) not indexed, search only returns Jan 2026 / older series. Nothing verified. No swap, backlog untouched.
- Analytics (6 Nov night): still 3 followers, 0 shares/saves. Reels ~100-130 views, 1730 images reach 1. Duplicate `salary-pigeon` (3 posts) still live, owner action pending. Risk: low.
- Script: content/scripts/batch_2026-11-09.py

## 2026-11-07 ~16:00 IST (cloud run, trend check)
- Nothing missing (7-9 Nov full, 10 Nov beyond 3-day cap). Trend check: IND vs NZ 2nd ODI (Wellington, 7 Nov) result not indexed (search only returns Jan 2026 Rajkot / older series). Nothing verified to joke on. Today's 2100 `mummy-free-ho` and tomorrow's Diwali slots stay. No swap, backlog untouched. Duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-08 ~09:00 IST (cloud run, morning fill)
- 8-9 Nov already full. Filled Tue 10 Nov (2 days out, evergreen post-Diwali office/money; no festival religious angle, no soan papdi repeat):
  - 1000 mood story: "Diwali ke baad Tuesday" mithai: khatam / paisa: khatam / energy: 15%.
  - 1300 reel `office-mithai`: pantry mein kaju katli ka dabba -> 'meeting ke baad lunga' timeline -> 3 Idiots 'Hum dukhi the' (first use) as team reaching pantry -> "Dabbe mein sirf chandi wala kaagaz. Meeting skip karne wala intern: 'Sir bahut acchi thi'". Shares: colleague tag, every office this week.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `rent-uncle`: Babu Rao 'Tera toh game bajana padega' (first use), "Landlord uncle jab 10 tareekh ho gayi aur rent nahi aaya:", footer "Main: 'Uncle salary Diwali pe udd gayi'". Shares: roommate/flatmate tag. Template has a white gap above the still, acceptable.
  - 2100 reel `card-bill`: Diwali sale 'sirf 499 ka hi toh hai' -> cart (no cost EMI airfryer) -> Mocking Spongebob (first use) as dimaag mocking old me -> "Card statement: total due Rs 18,640, minimum due: mera sukoon, salary aane mein 20 din". Shares: everyone who did sale shopping.
  - 2130 question story: Diwali sale mein sabse bekaar cheez kya kharidi? (ties to 2100 reel)
- Trend check: IND vs NZ 1st ODI (4 Nov) reportedly India won (DLS, one source only); 2nd ODI (7 Nov) result not indexed; 3rd ODI 10 Nov Hamilton. Nothing verified enough, today's Diwali slots are already trend posts. No swap, backlog untouched.
- Analytics (7 Nov night): still 3 followers, 0 shares/saves. Reels 125-203 views (mummy-free-ho best at 203), 1730 images reach 1. Duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD again; python3.13 needed imageio-ffmpeg reinstall.
- Script: content/scripts/batch_2026-11-10.py

## 2026-11-08 ~16:00 IST (cloud run, trend check)
- Nothing missing (8-10 Nov full, 11 Nov beyond 3-day cap). Trend check: generic India search returned only undated/spam pages; IND vs NZ 2nd ODI (7 Nov) still not indexed (only Jan 2026 Rajkot hits). Today's 2100 `diwali-sunday` is already a trend post (not swappable); tomorrow's evergreen slots stay. No swap, backlog untouched. Duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-09 ~09:00 IST (cloud run, morning fill)
- 9-10 Nov already full. Filled Wed 11 Nov (2 days out, evergreen):
  - 1000 mood story: "Budhwar ki subah" hafta aadha gaya / baaki abhi bhi 2.5 din / energy 25%.
  - 1300 reel `bas-ek-episode`: 'Bas ek episode, phir so jaunga' -> 12:15/1:40/3:10/4:05 timeline -> Clown Makeup 4 steps of self-deception (bas ek episode / kal late uthunga / meeting 10 baje chalega / camera off) -> "Standup: 'Sir kal raat network issue tha'. Netflix: 'Are you still watching?'". Shares: every binge-watcher, tag the 4 AM friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 mascot carousel `friend-group-5-log` (7 slides): Har friend group mein ye 5 log: plan master, bill aate hi gaayab, photo inspector, 2 AM philosopher, seen zone king -> "Group mein bhejo aur dekho kaun sabse pehle chidhta hai (wahi no. 2 hai)". Shares: built for group-chat sends, mascot post (brand).
  - 2100 reel `shagun-season`: 6 shaadi ke card -> hisaab (6 x 1,100 shagun, kurta, cab, same salary) -> Hera Pheri trio shock -> "Lifafe mein 1,100, khana khaunga 1,800 ka, life ka ekmatra profitable investment". Money angle only, no religious side. Shares: wedding-season friend tag.
  - 2130 question story: is shaadi season kitne card aaye, shagun budget kitna?
- Trend check: generic India search only spam/undated; IND vs NZ 2nd ODI (7 Nov) still not indexed. Nothing verified. No swap, backlog untouched.
- Analytics (8 Nov night): still 3 followers, 0 shares/saves. Reels steady 112-204 views (mummy-free-ho 204 best), 1730 images reach 1. Trying a mascot carousel in the 1730 slot instead of a single template image to test if carousels beat images. Duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD; python3.13 needed imageio-ffmpeg reinstall.
- Script: content/scripts/batch_2026-11-11.py

## 2026-11-09 ~16:00 IST (cloud run, trend check)
- Nothing missing (9-11 Nov full, 12 Nov beyond 3-day cap). Trend check: generic India search returned only old/spam pages; IND vs NZ Nov 2026 ODIs still not indexed (only Jan 2026 Rajkot hits). Nothing verified to joke on. Today's 2100 `3-baje-meeting` and tomorrow's slots stay. No swap, backlog untouched. Duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-10 ~09:00 IST (cloud run, morning fill)
- 10-11 Nov already full. Filled Thu 12 Nov (2 days out, evergreen):
  - 1000 mood story: "Guruvaar ki subah" thand: full / razai: chhodne ko tayyar nahi / energy: 20%.
  - 1300 reel `thand-mein-nahana`: office 9:30, paani barf -> geyser timeline (8:41 on, 9:12 garam, time khatam) -> Two Buttons (first use) Nahana vs Office time pe -> "Nahaya nahi, deo maara. Manager: 'aaj fresh lag rahe ho'. Geyser abhi bhi on hai". Shares: November winter, tag the deo-only friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `thursday-energy`: Buff Doge vs Cheems (first use), "Same hafta, same main:" Monday 'is hafte sab khatam karunga' vs Thursday 'kal Friday hai, kal dekhenge'. Shares: colleague tag on Thursday.
  - 2100 reel `upi-pending`: chai wale bhaiya, Rs 20 scan -> Debited/pending/line of 7 -> Hera Pheri 'Ab tak toh usko aa jaana chahiye tha' (first use) -> "Dobara kata, refund 3-5 working days, chai Rs 20, nuksaan Rs 40". Shares: everyone has had a pending UPI.
  - 2130 question story: thand mein na nahane ka best bahana? (ties to 1300 reel)
- Trend check: IND vs NZ 3rd ODI is today (10 Nov, Hamilton, D/N), no result yet; 1st/2nd ODI results still not indexed. Generic India news only politics/blast-probe items (hard limits) or undated. No swap, backlog untouched.
- Analytics (9 Nov night): still 3 followers, 0 shares/saves. Reels 102-162 reach; every 1730 single image has reach 1 (7 days in a row), which looks like images get no distribution at all. Owner may want to check why images don't reach non-followers (reels do). Duplicate `salary-pigeon` alert still pending. Risk: low.
- Env note: detached HEAD; used python3.13.
- Script: content/scripts/batch_2026-11-12.py

## 2026-11-10 ~16:00 IST (cloud run, trend check)
- Nothing missing (10-12 Nov full, 13 Nov beyond 3-day cap). Trend check: IND vs NZ 3rd ODI (Hamilton, today, D/N) has no result yet, and the 1st/2nd ODI results are still not indexed. Generic India trend search returned only undated or spam pages. Today's 2100 `card-bill` is already a Diwali-sale trend post. Tomorrow's evergreen slots stay. No swap, backlog untouched. Duplicate `salary-pigeon` alert and the reach-1 problem on images are still pending for the owner.

## 2026-11-11 ~09:00 IST (cloud run, morning fill)
- 11-12 Nov already full. Filled Fri 13 Nov (2 days out, evergreen):
  - 1000 mood story: "Shukravaar ki subah" body: office mein / dimaag: weekend pe / energy 40% (Friday bonus).
  - 1300 reel `friday-hey`: Friday 5:58 laptop band karne wala -> manager 'Hey' + typing... till 6:14 -> Waiting Skeleton -> "6:19 'Nvm, Monday baat karte hai', weekend shuru, dimaag: 'kya baat karni hogi?'". Shares: colleague tag on Friday.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `exam-se-pehle`: Distracted Boyfriend, "Exam se ek raat pehle:" Main eyeing YouTube 'how pencils are made' over 14 chapter syllabus, footer "Padha kuch nahi, pencil expert ban gaya". First exam/student meme on the page; shares to college friends.
  - 2100 reel `haircut-thoda-sa`: "Bhaiya, bas thoda sa trim" -> phone call, machine on, silence -> Panchayat 'Gajab bezzati' (sheeshe mein) -> "Bhaiya: 'ekdum mast, 150 do'. Office: 'naya look?', Mummy: 'garmi kam lagegi', November, topi ab permanent". Fresh topic, tag-the-friend.
  - 2130 question story: 'bas thoda sa' bolke sabse bura haircut kab mila? (ties to 2100 reel)
- Backlog: `15-taareekh` carousel says "Aaj 15 taareekh hai" so it doesn't fit 13 Nov; 15 Nov is beyond the cap. Kept for later. Dropped ideas that repeated posted jokes (food fees, papa forward, Friday-night razai/party).
- Trend check: IND vs NZ 3rd ODI (10 Nov) result still not indexed; generic India news is politics/building collapse/pollution (hard limits) or stale. No swap.
- Analytics (10 Nov night): still 3 followers, 0 shares/saves. Reels 101-128 reach; 1730 images still reach 1 (8 days running). Owner should check why images get no distribution. Duplicate `salary-pigeon` alert still pending. Risk: low.
- Env note: detached HEAD; used python3.13.
- Script: content/scripts/batch_2026-11-13.py

## 2026-11-11 ~16:00 IST (cloud run, trend check)
- Nothing missing (11-13 Nov full, 14 Nov beyond 3-day cap). Trend check: IND vs NZ 5-match ODI series in NZ, India 2-0 after rain-hit 2nd ODI (7 Nov, DLS by 4 runs); 3rd ODI (10 Nov, Hamilton) result still not indexed, so nothing verified to joke on. Generic India trend search gave only undated/stale pages. Tonight's 2100 `shagun-season` is already a shaadi-season post; tomorrow's evergreen winter/UPI/Thursday slots stay. No swap, backlog untouched. Image reach-1 problem and duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-12 ~09:00 IST (cloud run, morning fill)
- 12-13 Nov already full. Filled Sat 14 Nov (2 days out). Children's Day falls on a fixed date, so it won't go stale; only the life/adulting angle is used, nothing about any person:
  - 1000 mood story: "Shanivaar ki subah" alarm band / plan kuch nahi / energy 65% (weekend mode).
  - 1300 reel `bachpan-wish`: 'Bas jaldi se bada hona hai' -> wish poori (rent 18k, 3 EMI, khud khana, 5 ghante neend) -> This Is Fine -> "Children's Day pe bas ek sawaal: 'Bade hoke kya banoge?' Aaj ka jawab: thaka hua". Brand-name punchline; school-friend tag on the day.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `bachpan-handshake`: Epic Handshake, Bachpan wala main + Aaj wala main on "Karela aur tinde se nafrat", footer "Salary badh gayi, taste wahi ka wahi". Shares: tiffin-friend tag.
  - 2100 reel `saturday-kapde`: 'Aaj sirf aaram karunga' -> kursi pe 2 hafte ke kapde -> Raju confident pose 'bas 10 minute ka kaam hai' -> "Raat 9: machine chalayi, sukhana bhool gaya, kapde phir geele, kursi phir full". Shares: roommate/bachelor tag. New topic (laundry), different from past Saturday posts.
  - 2130 question story: kursi pe kitne din ke kapde pade hai? (ties to 2100 reel)
- Trend check: IND vs NZ 3rd ODI (10 Nov) result still not indexed; generic India trend search gave only undated or stale pages. No swap, backlog untouched.
- Analytics (12 Nov night pull): still 3 followers, 0 shares/saves. Reels 104-111 reach; the 1730 image and the carousel still reach 1 (9 days running). Image distribution problem and duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: system python PIL broken, used python3.13.
- Script: content/scripts/batch_2026-11-14.py

## 2026-11-12 ~16:00 IST (cloud run, trend check)
- Nothing missing (12-14 Nov full, 15 Nov beyond 3-day cap). Trend check: generic India trend search and IND vs NZ ODI series search returned only old/undated pages (no 2026 results indexed), so nothing verified to joke on. Tonight's 2100 `upi-pending` and tomorrow's evergreen slots stay. No swap, backlog untouched. Image reach-1 problem and duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-13 ~09:00 IST (cloud run, morning fill)
- 13-14 Nov already full. Filled Sun 15 Nov (2 days out, evergreen):
  - 1000 mood story: "Ravivaar ki subah" uthe 11:40 / nashta lunch ke saath / energy 70% (Monday tak 0).
  - 1300 reel `screen-time`: Sunday 'Weekly screen time report' notification -> Insta 4h, YouTube 2h, kaam ki app 11 min, total 7h48m -> Monkey Puppet -> "5 second baad: report swipe, reels phir chalu, Sunday 9 ghante wala". First screen-time joke on the page; shares: 'main phone kam chalata hu' friend tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 carousel `15-taareekh`: gap filler from backlog (oldest item; written for the 15th, and 15 Nov is the 15th). Mid-month salary carousel, 6 slides, rechecked visually.
  - 2100 reel `meal-prep`: 'Is hafte sirf ghar ka khana' -> 7 dabbe plan, Swiggy uninstall -> Roll Safe -> "Agla Sunday: 6 dabbe abhi bhi fridge mein, Swiggy wapas install". Shares: roommate/bachelor tag. New topic.
  - 2130 question story: Sunday ko banaya khana kis din tak chalta hai? (ties to 2100 reel)
- Backlog: only `saturday-alarm-teaser-story` left (teaser of an already posted reel, doesn't fit Sunday).
- Trend check: generic India trend search for today returned only old/undated pages; nothing verified, no swap.
- Analytics (12 Nov night): still 3 followers, 0 shares. Reels 68-117 reach; 1730 images/carousels still reach 1 (10 days running). Image distribution problem and duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: used python3.13.
- Script: content/scripts/batch_2026-11-15.py

## 2026-11-13 ~16:00 IST (cloud run, trend check)
- Nothing missing (13-15 Nov full, 16 Nov beyond 3-day cap). Trend check: generic India search for today gave only old/undated pages plus politics/pollution items (hard limits); Shami Test retirement (10 Nov) is about a real person, not a fit. Tonight's 2100 `haircut-thoda-sa` and tomorrow's Children's Day slots stay. No swap, backlog untouched. Image reach-1 problem and duplicate `salary-pigeon` alert still pending for the owner.

## 2026-11-14 ~09:00 IST (cloud run, morning fill)
- 14-15 Nov already full. Filled Mon 16 Nov (2 days out, evergreen):
  - 1000 mood story: "Somvaar ki subah" 4 baar snooze / dimaag abhi bhi Sunday pe / energy 15%.
  - 1300 reel `password-expired`: Monday 9:30 'Your password has expired' -> rules (capital, number, symbol, pichhle 5 se alag) -> Hide the Pain Harold '7vi koshish pe' -> "10:15: account locked, IT ticket 3 days, manager 'kaam kahan tak?', main: login tak". First password/IT joke; shares: colleague tag ('Password@123' wala).
  - 1330 teaser story of the 1300 reel.
  - 1730 image `sardi-walk-plan`: Gru's Plan (first use), "Sardi ka fitness plan": kal se 6 baje walk / alarm laga diya / subah 6 baje bahar 12 degree (x2), footer "Razai ne plan approve nahi kiya". Shares: 'kal se walk' friend tag.
  - 2100 reel `office-ac`: November bahar 14 degree, office AC 18 -> sweater/teesri chai/ek ungli typing -> Bhushan on colleague 'thodi garmi hai na?' -> "Remote admin ke paas, 'policy hai', 9 ghante kulfi, ghar pe geyser kharab". Shares: AC-wala colleague tag.
  - 2130 question story: office ka AC November mein kitne pe chalta hai? (ties to 2100 reel)
- Trend check: generic India search for today returned only old/undated pages; nothing verified, no swap. Backlog untouched.
- Analytics (13 Nov night): still 3 followers, 0 shares. Reels 101-113 reach; 1730 images still reach 1 (11 days running). Image distribution problem and duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD; python3.13 has no imageio_ffmpeg, used system ffmpeg for frame checks.
- Script: content/scripts/batch_2026-11-16.py

## 2026-11-14 ~16:00 IST (cloud run, trend check + swap)
- Nothing missing (14-16 Nov full, 17 Nov beyond 3-day cap).
- Trend swap for Sun 15 Nov: IND vs NZ 5th ODI is tomorrow, Bay Oval, 7:30 AM IST start (mykhel, Wisden, TV9 schedule agree). An early Sunday match is a strong on-brand hook.
  - Moved evergreen 1300 `screen-time` reel + its 1330 teaser to `content/backlog/` (`sunday-screen-time-reel`, `sunday-screen-time-teaser-story`); Sunday-specific, reuse on a later Sunday.
  - New 1300 reel `sunday-match-alarm`: office din 5 snooze -> Sunday match 7:30, uth gaya 7:05 bina alarm -> 'Abhi maza ayega na bhidu' -> "Shaam 4 baje: match khatam, 'bas 10 min let raha hu', utha raat 9, Sunday gaya, kal Monday". Result-agnostic, no players named. Posts mid-match when people are on phones; shares: 'jo 7 baje se TV ke saamne hai' friend tag.
  - New 1330 teaser story of it. Frames and story checked visually.
- Risk: low. Small inconsistency with the 1000 mood story ("uthe 11:40"), acceptable since stories are a separate mood series.
- Env note: detached HEAD at start, reset to origin/main. Script: content/scripts/swap_2026-11-15.py

## 2026-11-15 ~09:00 IST (cloud run, morning fill)
- 15-16 Nov already full. Filled Tue 17 Nov (2 days out, evergreen):
  - 1000 mood story: "Mangalvaar ki subah" Monday khatam, kaam nahi / chai doosri / energy 25%.
  - 1300 reel `mummy-sweater`: 'Mummy: sweater kahan hai?' at 24 degree -> poora ghar (Papa, Dadi) piche pada -> Phir Hera Pheri run 'gali ka corner aate hi' -> "Shaam 7: sweater bag mein, naak band, Mummy 'maine bola tha na'". New topic (winter + Indian mom); shares: sibling tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `monday-vs-tuesday`: Buff Doge vs Cheems (first use), "Weekly motivation ki expiry date": Monday 'sab kaam time pe' vs Tuesday 'kal se pakka', footer "Planner mein sirf Monday bhara hai" (shortened after an orphan-word wrap).
  - 2100 reel `refund-wait`: 'Refund 5-7 working days' -> processing/initiated/bot -> Waiting Skeleton 'din 12' -> "Din 14: Rs 1,499 aaye, usi din sale live, refund phir gaya". New topic; shares: online-shopping friend tag. No brands named.
  - 2130 question story: refund ke liye sabse lamba kitne din wait kiya? (ties to 2100 reel)
- Trend check: India search for today gave only stale or hard-limit items (a death, politics); nothing verified, no swap. Today's 5th ODI swap reel (1300) stays; the 4 PM run can check the result. Backlog untouched.
- Analytics (14 Nov night): still 3 followers, 0 shares. Reels ~110-125 reach; 1730 image still reach 1 (12 days running). Image distribution problem and duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD at start, reset to origin/main; python3.13 + system ffmpeg.
- Script: content/scripts/batch_2026-11-17.py

## 2026-11-15 ~16:00 IST (cloud run, trend check)
- Nothing missing: 15-17 Nov all filled; 18 Nov would break the 3-day cap. No swap: searches only returned stale or hard-limit items, and no 5th ODI result could be verified. The 1st NZ Test starts 19 Nov, outside the today/tomorrow window, so the morning run can look at it. Backlog untouched. Env: detached HEAD, reset to origin/main.

## 2026-11-16 ~09:00 IST (cloud run, morning fill)
- 16-17 Nov already full. Filled Wed 18 Nov (2 days out, evergreen):
  - 1000 mood story: "Budhvaar ki subah" aadha hafta gaya, kaam wahi / chai teesri / energy 20%.
  - 1300 reel `on-mute`: 20 min pitch ke baad Manager: 'You're on mute' -> slides, joke, numbers, sab chup -> Panchayat 'Gajab bezzati' -> "Unmute kiya: aadha bhool gaya, 'mail kar do', mail 2 line ka". First you're-on-mute joke; shares: colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `raat-ka-phone`: Woman Yelling At Cat (2nd use, last 23 Oct), Mummy 'phone rakh de, aankhein kharab' vs Main 'aapka Good Night forward abhi aaya hai', footer "Family group ki night shift: Mummy". Shares: sibling tag. Footer shortened after an orphan-word wrap.
  - 2100 reel `wifi-gaya`: WiFi 'bas 10 min' -> router restart, hall mein baitha, family se baat, sofa naya hai -> Hera Pheri trio shock 'gharwale mujhe hall mein dekh ke' -> "10:40 WiFi wapas: sab apne kamre mein, Mummy ka WhatsApp 'so ja ab'". New topic; shares: sibling/family tag. Box line shortened after a wrap.
  - 2130 question story: WiFi jaaye toh ghar mein sabse pehle kaun hall mein aata hai?
- Trend check: 1st NZ Test is 19-23 Nov at Basin Reserve, ~3:30 AM IST start (mykhel, outlookindia, wionews). That's outside today/tomorrow, so no swap now; the 17 Nov runs can queue a Test-timing joke for 19 Nov. Generic India search gave nothing dated today. Backlog untouched.
- Analytics (15 Nov night): still 3 followers, 0 shares. Reels 97-125 reach; 15 Nov carousel reach 0, 14 Nov image reach 1 (image distribution problem, ~13 days). Duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD at start, reset to origin/main; python3.13 + system ffmpeg.
- Script: content/scripts/batch_2026-11-18.py

## 2026-11-16 ~16:00 IST (cloud run, trend check)
- Nothing missing: 16-18 Nov all filled; 19 Nov would break the 3-day cap. No swap: searches only gave stale items (newest ~9-11 Nov) and no verified 5th ODI result. Also skipped an EPFO PF-cap story because I couldn't verify its date and it's government policy (borderline). Tonight's 2100 `office-ac` stays. For tomorrow's runs: the 1st NZ Test starts 19 Nov at ~3:30 AM IST, so the 17 Nov 9 AM run can make a Test-timing joke for 19 Nov. Backlog untouched.

## 2026-11-17 ~09:00 IST (cloud run, morning fill + trend swap)
- Trend swap for Wed 18 Nov (tomorrow): IND vs NZ 1st Test starts Thu 19 Nov, 3:30 AM IST, Basin Reserve (mykhel, Khel Now, ESPN 11:00 local, Wisden UTC+13 all agree). Posting at 9 PM the night before is the right moment.
  - Moved evergreen 2100 `wifi-gaya` reel + its tied 2130 question story to `content/backlog/` (`wifi-gaya-reel`, `wifi-gaya-question-story`), reuse later as a pair.
  - New 2100 reel `test-3-30`: 'Kal 3:30 baje Test, main: poora dekhunga' -> 3:15 alarm, chai ready, 'bas reels dekh ke sota hu' -> Roll Safe 'raat 1 baje: soyunga hi nahi, simple' -> "3:40 AM: toss dekha, pehli ball pe 'bas 2 min', utha 10:20 office late, score WhatsApp se". Result-agnostic, no players named. Different angle from 15 Nov `sunday-match-alarm` (that was 'no alarm needed', this is 'plan fails'). Shares: 'main toh poora dekhunga' friend tag.
  - New 2130 question story: kal 3:30 baje Test ke liye alarm kisne lagaya hai? Aur uthega kaun?
- Filled Thu 19 Nov (2 days out, evergreen):
  - 1000 mood story: "Guruvaar ki subah" Friday abhi bhi 1 din door / chai chauthi / energy 15%.
  - 1300 reel `wahin-rakha-hai`: Mummy 'fridge mein dekh, wahin rakha hai' -> 5 min dhoondha, nahi hai -> 3 Idiots old man shouting 'Mummy, aate hue' -> "1 second mein nikal diya, 'aankhein hai ya button?', 'maine dhoondh liya na toh...'". New topic; shares: sibling tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `dinner-plan`: Expanding Brain (2nd use), "Mahine ke last week ka dinner plan": Swiggy -> dal chawal -> Maggi aadha packet -> 'aaj bhook nahi hai', footer "Salary 1 ko aayegi, bhook bhi tab". Shares: roommate tag.
  - 2100 reel `lunch-kahan`: office group 'aaj lunch kahan?' -> 40 min charcha, 'kuch bhi chalega' veto -> Panchayat office 'lunch committee ki meeting' -> "2:15 PM: wahi canteen, wahi rajma chawal, kal phir wahi sawaal". New topic; shares: send to lunch group.
  - 2130 question story: office mein 'lunch kahan?' decide hone mein kitna time lagta hai?
- Note for tomorrow's runs: 19 Nov 1300 is evergreen; a Test Day-1 swap is possible on 18 Nov if something non-player-specific fits, but don't swap the 18 Nov Test reel.
- Checks: all frames and stories viewed; Test reel beat-3 caption overflowed, shortened and re-rendered.
- Analytics (16 Nov night): still 3 followers, 0 shares total. Reels 97-125 reach; 1730 images/carousels reach 1 (~14 days). Image distribution problem and duplicate `salary-pigeon` alert still pending for the owner. Risk: low.
- Env note: detached HEAD at start (already at origin/main); python3.13 + system ffmpeg.
- Script: content/scripts/batch_2026-11-19.py

## 2026-11-17 ~16:00 IST (cloud run, trend check)
- Nothing missing: 17-19 Nov all filled; 20 Nov would break the 3-day cap. No swap: searches gave no on-brand India trend dated today (only a Bay of Bengal cyclone item, which the hard limits rule out). Tonight's 2100 `refund-wait` and tomorrow's Test-night reel stay. Backlog untouched. Env note: detached HEAD at start, reset to origin/main.

## 2026-11-18 ~09:00 IST (cloud run, morning fill)
- 18-19 Nov already full. Filled Fri 20 Nov (2 days out, evergreen):
  - 1000 mood story: "Shukravaar ki subah": Friday aa gaya, body abhi Wednesday pe / energy 40% sirf ummeed pe (wrap fixed).
  - 1300 reel `bank-kyc`: bank SMS 'KYC update karo, bas 10 min' -> half day, token 47, counter 3 -> 5 -> 'lunch ke baad' -> Panchayat 'Dekh raha hai Binod' -> "3:55 PM: server down, kal photocopy leke aana, kal phir half day". New topic, no bank named; shares: 'jiska KYC 3 baar update hua' friend tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `shagun-udhaar`: They Don't Know (2nd use, last 30 Oct): "Shaadi mein sab naach rahe hai. Inhe nahi pata shagun ka lifafa maine udhaar leke bhara hai", footer "Sab naach rahe hai, balance nahi". Shaadi season is on now; shares: 'jiske is mahine 4 shaadi hai'. The first render had the label on the guy's face and the setup didn't match the picture, so I moved the joke into the caption and re-rendered.
  - 2100 reel `movie-dhoondh`: Friday 10 PM 'aaj acchi movie' -> 3 apps, 12 trailers, rating 8 chahiye -> Raju pose 'bas ye final, pakka' -> "11:22 PM: khana thanda, aankh lag gayi, credits, phir wahi purana show". Different from the 11 Nov binge reel (this one is about choosing, not bingeing); shares: 'tu hi suggest kar' friend tag.
  - 2130 question story: movie choose karne mein zyada time ya dekhne mein? (ties to 2100)
- Trend check: no swap. India search gave nothing dated today (newest ~16 Nov, mostly off-limits/politics). Tonight's 2100 `test-3-30` reel for the 1st NZ Test (verified on 17 Nov) stays. Dropped a winter nahana idea (already posted 12 Nov). Backlog untouched.
- Analytics (17 Nov night): still 3 followers, 0 shares total. Reels 100-131 reach (refund-wait 131 views, best this week); 1730 images still reach 1 (~15 days). The image distribution problem and the duplicate `salary-pigeon` alert are still waiting on the owner. Risk: low.
- Env note: on main and up to date at start; python3.13 + system ffmpeg.
- Script: content/scripts/batch_2026-11-20.py

## 2026-11-18 ~16:00 IST (cloud run, trend check)
- Nothing missing: 18-20 Nov all filled; 21 Nov would break the 3-day cap. No swap: India search found nothing on-brand dated today (BGMI update, a royal visit and box office are all off-niche or about real people). The 1st NZ Test (19-23 Nov, Basin Reserve, confirmed again) is already covered by tonight's 2100 `test-3-30` reel, and a second Test joke tomorrow would be overkill, so 19 Nov stays evergreen. Backlog untouched. Analytics (17 Nov night): 3 followers, 0 shares, reels ~113-131 reach, images reach 1. Env: detached HEAD, reset to origin/main.

## 2026-11-19 ~09:00 IST (cloud run, morning fill)
- 19-20 Nov already full. Filled Sat 21 Nov (2 days out, evergreen):
  - 1000 mood story: "Shanivaar ki subah": chutti hai par mummy ki list pehle se ready / energy 70% (abhi tak). Leads into the 1300 reel.
  - 1300 reel `ghar-pe-hai-na`: 'aaj sirf aaram karunga' -> Mummy 'aaj ghar pe hai na?' cylinder, bijli bill, darzi, pankha -> Phir Hera Pheri trio run "'dost bula raha hai' bolke nikalte hue" -> "Shaam 7: dost ka phone band, list 2 kaam lambi, pankha abhi bhi ganda, Monday ka wait". New topic; shares: sibling tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `kal-milte-hai`: Drake (first use in a while), "Group pe Saturday night ka plan": no to 'bahar milte hai, pakka', yes to "10 baje: 'kal milte hai yaar, thak gaya'". Footer: "Plan har hafte, milna saal mein ek baar". Shares: send to the friend group. Footer shortened after it wrapped.
  - 2100 reel + 2130 question story: gap filler from the backlog, the `wifi-gaya` pair (moved out 17 Nov for the Test swap). Saturday night at home fits it.
- Trend check: no swap. The India search found nothing dated today (newest results ~13 Nov: Mumbai firework ban, SA tour squads, U19 Asia Cup, Ramayana box office), all stale, off-niche or about real people. Backlog now holds the `sunday-screen-time` reel + teaser (for a Sunday) and the orphan `saturday-alarm` teaser.
- Analytics (18 Nov night): 3 followers, 0 shares. Reels 105-129 reach; 1730 images still reach 0-1. The image-distribution problem is still waiting on the owner. Risk: low.
- Env: detached HEAD at start, reset to origin/main; python3.13 (system python's PIL is broken).
- Script: content/scripts/batch_2026-11-21.py

## 2026-11-19 ~16:00 IST (cloud run, trend check)
- Nothing missing: 19-21 Nov all filled; 22 Nov would break the 3-day cap. No swap: the India search found nothing on-brand dated today (newest ~9-13 Nov: U19 Asia Cup final vs Pakistan with no confirmed date and a rivalry angle that's too risky, SA tour squads, Ramayana box office, politics). The NZ Test was already done in the 18 Nov reel. Tonight's 2100 `lunch-kahan` stays. Backlog untouched. Env: detached HEAD at start, checked out main (up to date).

## 2026-11-20 ~09:00 IST (cloud run, morning fill)
- 20-21 Nov already full. Filled Sun 22 Nov (2 days out, evergreen):
  - 1000 mood story: "Ravivaar ki subah": chutti ka last din / 'aaj kuch productive karunga' (nahi karunga) / energy 60% (6 baje tak).
  - 1300 reel + 1330 teaser: gap filler from the backlog, the `sunday-screen-time` pair (made for a Sunday). Frames re-checked.
  - 1730 image `sunday-jhapki`: Jethalal 4 reactions (2nd use), "Sunday dopahar: 'bas 20 minute ki jhapki'": 3:00 PM bas 20 min -> 7:40 PM aankh khuli, andhera -> subah hai ya shaam?? -> yaad aaya kal Monday hai. Footer "Jhapki 20 min ki thi, Sunday poora le gayi". New topic (no nap post before). Shares: 'jo har Sunday bas 20 min bolke 4 ghante sota hai' friend tag.
  - 2100 reel `monday-shirt`: Sunday 11:40 PM 'kal office mein kya pehnu?' -> shirts dhulne mein, ek mili silwat wali, iron on, light chali gayi -> This Is Fine (first use) -> "Monday 9:30: upar se jacket, andar wahi shirt, AC band phir bhi jacket on, 'thand lag rahi hai yaar'". Different from 14 Nov `saturday-kapde` (that was laundry, this is Monday outfit panic). Shares: colleague tag.
  - 2130 question story: Monday ke kapde Sunday raat press karte ho ya Monday subah jugaad? (ties to 2100)
- Trend check: no swap. India search found nothing dated today; the NZ Test search only gave the Oct 2024 series and India A warm-ups, so nothing verified for Day 2. Backlog now holds only the orphan `saturday-alarm` teaser.
- Analytics (20 Nov 00:41): still 3 followers, 0 shares. Reels 105-121 reach, BUT the 18 Nov 2100 `test-3-30` cricket reel only got reach 2 / 3 views after a full day (maybe flagged or held back; worth checking in the app). 1730 images still reach 1. The image distribution problem is still waiting on the owner. Risk: low.
- Env: detached HEAD at start, checked out main; python3.13 (needed pip install -r requirements.txt).
- Script: content/scripts/batch_2026-11-22.py

## 2026-11-20 ~16:00 IST (cloud run, trend check)
- Nothing missing: 20-22 Nov all filled; 23 Nov would break the 3-day cap.
- TREND SWAP (today 2100 + 2130): GTA 6 launched in India 19 Nov (PS5/Xbox, Rs 5,999 standard, ~200GB+, PS5 bundle ~Rs 70k+, verified via 91mobiles / analyticsinsight; "GTA 6" also trending on X India today).
  - 2100 reel `gta-salary`: 'GTA 6 aa gaya, bachpan se wait tha' -> hisaab: game 5,999 + PS5, total 70 hazaar+, account mein Rs 4,312 -> Hera Pheri trio shock 'EMI calculator khola' -> "Final plan: 200 GB ka game, phone mein 3 GB, YouTube pe gameplay dekh liya, 'graphics mast hai yaar'". Salary angle, no real people. Shares: tag the friend with a PS5 ('bas ek mission').
  - 2130 question story: GTA 6 ka plan? PS5 kharidoge ya dost ke ghar 'bas ek mission'?
  - Moved evergreen `movie-dhoondh` reel + its question story to content/backlog/ (good for a future Friday/Saturday gap).
- Tomorrow (21 Nov) stays as is; a second GTA joke would be overkill. International Men's Day (19 Nov) is already past. Risk: low (brand name only, no mockery).
- Env: detached HEAD at start, checked out main; python3.13.
- Script: content/scripts/swap_2026-11-20.py

## 2026-11-21 ~09:00 IST (cloud run, morning fill)
- 21-22 Nov already full. Filled Mon 23 Nov (2 days out, evergreen):
  - 1000 mood story: "Somvaar ki subah": alarm 5 baar / chai 0 / weekend kab khatam hua?? / energy 15%.
  - 1300 reel `mummy-video-call`: 'Raat 9 baje, Mummy ka video call' -> 'Khaana khaya?' Maggi dikhayi, 'YE KHAANA HAI??', 'ghar kab aa raha hai?' -> Monkey Puppet "main, camera se nazar churate hue" -> "Call katne ke 2 min baad: Papa ka msg 'tu patla ho gaya', Masi ko bhi pata chal gaya, Maggi thandi". New angle (earlier mom reels were phone rules / 'ek baat batani hai' / bag / sweater). Shares: PG/hostel roommate tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `friday-ka-wait`: Waiting Skeleton, "Main, Monday 10:05 AM se Friday 6 baje ka wait karte hue", footer "Abhi sirf 4 din 7 ghante 55 minute baaki" (math checked). Shares: colleague tag.
  - 2100 mascot reel `147-unread`: Monday 10:02 laptop khola -> 147 unread, 23 gentle reminders, 'URGENT' Friday 6:58 PM ka -> plan: inbox zero -> "10:04 AM: select all, mark as read, chai pe, 'spam mein hoga'". New topic (no inbox joke before). Shares: colleague tag.
  - 2130 question story: Monday subah kitne unread mail the? Aur padhe kitne?
- Trend check: no swap. India search found nothing on-brand dated today (only a women's hockey Asian Champions Trophy result); no NZ Test 2026 coverage could be verified. Backlog untouched (`movie-dhoondh` pair still waiting for a Friday/Saturday gap).
- Analytics (21 Nov 00:02): still 3 followers, 0 shares. ALERT: all three 20 Nov posts show reach 1, the reels included (the 1300 KYC reel got reach 1 after ~16h; reels used to get 100-130). Together with the 18 Nov cricket reel (reach 2), this looks like reels are now being held back too, not only images. The owner needs to check Account Status / recommendation eligibility in the app. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13.
- Script: content/scripts/batch_2026-11-23.py

## 2026-11-21 ~16:00 IST (cloud run, trend check)
- Nothing missing: 21-23 Nov all filled; 24 Nov would break the 3-day cap. No swap: the India searches turned up nothing on-brand dated today or tomorrow (no India cricket match verified for 22 Nov, and the OTT listings are generic or devotional, so they're off-limits). Tonight's 2100 `wifi-gaya` stays. Backlog untouched. Analytics unchanged since the morning run (21 Nov 00:02), and the reach alert from that log still stands. Env: detached HEAD at start, fast-forwarded main.

## 2026-11-22 ~09:00 IST (cloud run, morning fill)
- 22-23 Nov already full. Filled Tue 24 Nov (2 days out, evergreen):
  - 1000 mood story: "Mangalvaar ki subah": Monday gaya par Monday wali feeling nahi gayi / chai 1 (aur chahiye) / energy 30%.
  - 1300 reel `guest-almirah`: Mummy 'guest aa rahe hai, room saaf karo' -> 10 min ki safai = sab almirah mein, darwaza dhakka maarke band -> Hide the Pain (first use in a while) "Aunty: 'kitna saaf room!' Main:" -> "Guest gaye, almirah kholi: sab gir gaya, 3 hafte purane kapde, khoya hua remote, peeche mummy ki chappal". New topic. Shares: sibling tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `tuesday-cafe`: Squidward Window (2nd use), "Main office se, Tuesday dopahar 3 baje cafe mein baithe logo ko dekhte hue", footer "Inki naukri kya hai?? Mujhe bhi chahiye" (shortened after wrapping). Shares: the cafe-story friend.
  - 2100 mascot reel `battery-9`: ghar se nikla, phone 9% -> cab, UPI, maps, mummy ko 'pahunch gaya' -> plan: brightness 0, saver, no reels -> "2 reel baad 1%: cab wala 'cash do', 3 km paidal, mummy ke 14 missed call, charger dost le gaya tha". New topic. Shares: the 'charger hai kya?' friend.
  - 2130 question story: Phone kitne % pe aate hi panic shuru hota hai? (ties to 2100)
- Trend check: no swap. India search found nothing on-brand dated today (newest ~13-15 Nov: politics, Ramayana box office, an accident: all off-limits/off-niche). The 1st NZ Test (19-23 Nov) was already done on 18 Nov; 2nd Test is 27 Nov-1 Dec (Christchurch, 3:30 AM IST), a candidate for the 26/27 Nov runs. Backlog untouched.
- Analytics (21 Nov 23:27): still 3 followers, 0 shares. Partial recovery: 21 Nov 2100 `wifi-gaya` reel got reach 100 / 115 views, and 19 Nov reels got 69-105. But 20 Nov all three posts and the 21 Nov 1300 reel are still at reach 1, and 1730 images are always reach 1. The distribution problem still needs the owner to check Account Status. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13; imageio_ffmpeg missing so frames came from system ffmpeg.
- Script: content/scripts/batch_2026-11-24.py

## 2026-11-22 ~16:00 IST (cloud run, trend check)
- Nothing missing: 22-24 Nov all filled; 25 Nov would break the 3-day cap. No swap: the India search found nothing on-brand dated today (newest ~12-15 Nov: politics, Ramayana box office, an accident, all off-limits/off-niche), and no Day 4 coverage of the 1st NZ Test could be verified. Tonight's 2100 `monday-shirt` stays. Backlog untouched. Analytics unchanged since the morning run (21 Nov 23:27). Env: detached HEAD at start, checked out main (up to date).

## 2026-11-23 ~09:00 IST (cloud run, morning fill)
- 23-24 Nov already full. Filled Wed 25 Nov (2 days out, evergreen):
  - 1000 mood story: "Budhvaar ki subah": hafta aadha gaya, main poora gaya / chai 2 / energy 25%.
  - 1300 reel `lift-boss`: 9:58 lift mein boss -> 'aur sab badiya?' 'haan sir aap?' 'haan' ... -> Welcome sofa (awkward, 2nd use) "baaki 9 floor, hum dono" -> "Agle din se seedhi: 12 floor paidal, upar boss khada tha, 'fitness pe kaam ho raha hai kya?'". Different from 3 Nov `6-baje-nikalna` (that was getting caught leaving; this is small talk). Shares: colleague tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `loan-sms`: Is This A Pigeon (2nd use), "25 taareekh, account mein Rs 640, SMS aaya": Main / 'Rs 2 lakh ka pre-approved loan' / "Kya main ameer ho gaya?". New topic (no loan SMS joke before). Shares: salary-end friend tag.
  - 2100 mascot reel `chaabi`: raat 11 baje, chaabi andar -> roommate switch off, makaan malik 'subah aana', chaabi wale Rs 800 -> 'tod do' -> "Lock tuta, 800 gaye, chaabi jacket ki doosri jeb mein thi poore time se". New topic. Shares: roommate tag.
  - 2130 question story: Chaabi bhool ke kabhi bahar atke ho? Kitni der? (ties to 2100)
- Trend check: no swap. India search found nothing on-brand dated today (newest ~13-15 Nov: politics, Ramayana box office, an accident, SA tour squads; Test vs SA starts 9 Dec). The 1st NZ Test result couldn't be verified. Backlog untouched.
- Analytics (22 Nov 23:39): still 3 followers, 0 shares. Reels recovering: 21-22 Nov reels got reach 73-102 / 80-117 views, but 1730 images are always reach 1. The image distribution problem still needs the owner. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13; frames came from system ffmpeg.
- Script: content/scripts/batch_2026-11-25.py

## 2026-11-23 ~16:00 IST (cloud run, trend check)
- Nothing missing: 23-25 Nov all filled; 26 Nov would break the 3-day cap. No swap: the India search found nothing on-brand dated today (newest ~18 Nov: Cyclone Akvan, NEET leak case, a political memoir, all off-limits), and the 1st NZ Test result (Wellington, 19-23 Nov) still couldn't be verified. Tonight's 2100 `147-unread` stays. Backlog untouched. Analytics unchanged since the morning run (22 Nov 23:39). Idea for the 25/26 Nov runs: Black Friday sale (27 Nov) + 2nd NZ Test (27 Nov, 3:30 AM IST) once dates are re-verified. Env: detached HEAD at start, checked out main (up to date).

## 2026-11-24 ~09:00 IST (cloud run, morning fill)
- 24-25 Nov already full. Filled Thu 26 Nov (2 days out, evergreen):
  - 1000 mood story: "Guruvaar ki subah": kal Friday hai par aaj khatam nahi ho raha / chai 2 / energy 20%.
  - 1300 meme reel `birthday-contribution`: office group 'birthday hai, sab 200 bhejo' -> is saal 11 birthday, 3 farewell, 2 shaadi, 1 promotion = Rs 3,400 -> Raju confident pose "phir mera birthday aaya" -> "4 'HBD', 1 thumbs up, cake? 'bro next week saath mein kar lenge'". New topic. Shares: the colleague who collects the money.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `bas-ek-chai`: Gru's Plan (2nd use after budget-clown era): month end Rs 400 -> plan ghar pe Maggi -> dost 'neeche aa, bas 1 chai' -> bill Rs 1,150. New angle. Shares: the 'bas ek chai' friend.
  - 2100 mascot reel `atm-receipt`: 26 taareekh ATM, balance Rs 312, uncle jhaank rahe the, 'card ka chip kharab hai' -> receipt wahin chhod di, uncle ne padhi: 'Beta, 100 chahiye?'. New topic. Shares: month-end salary friend.
  - 2130 question story: month end pe account mein kitna bacha hai? 3 digit wale haath upar (ties to 2100).
- Trend check: no swap. India search found nothing on-brand dated today (newest ~18 Nov: cyclone, NEET case, politics, all off-limits). 2nd NZ Test confirmed for 27 Nov (Christchurch, 3:30 AM IST); 1st Test result still unverified. Candidate for the 25 Nov runs (27 Nov slots): 3:30 AM Test alarm (fresh angle needed, 18 Nov `test-3-30` already did the sleep joke) or Black Friday sale (re-verify). Backlog untouched.
- Analytics unchanged (22 Nov 23:39; nightly refresh hasn't landed since): 3 followers, 0 shares, reels reach 73-102, 1730 images reach 1. Image distribution issue still needs the owner. Risk of content: low.
- Env: python3.13 (system python3 PIL broken); frames from system ffmpeg.
- Script: content/scripts/batch_2026-11-26.py

## 2026-11-24 ~16:00 IST (cloud run, trend check)
- Nothing missing: 24-26 Nov all filled; 27 Nov would break the 3-day cap. No swap: the India search found nothing on-brand dated today (newest ~18 Nov: cyclone, NEET case, politics, all off-limits), and the 1st NZ Test result still couldn't be verified. Tonight's 2100 `battery-9` stays. Backlog untouched. For the 25 Nov runs (27 Nov slots): re-verify 2nd NZ Test (27 Nov, 3:30 AM IST) + Black Friday sale. Env: detached HEAD at start, checked out main.

## 2026-11-25 ~09:00 IST (cloud run, morning fill)
- 25-26 Nov already full. Filled Fri 27 Nov (2 days out, evergreen):
  - 1000 mood story: "Shukravaar ki subah": body office mein, dimaag weekend pe / chai 3 / energy 15% (6 baje 100%).
  - 1300 meme reel `shifting-help`: Friday raat dost 'bhai kal free hai?' -> 'shift kar raha hu, bas thoda sa saaman hai' -> Hera Pheri trio shock "Saturday subah, 'thoda sa'" -> "4th floor, lift nahi, 1 almirah, 1 fridge, 28 carton. Payment: 1 Pepsi aur 'tu hi asli dost hai'". New topic. Shares: the friend who only calls on shifting day.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `light-on`: Woman Yelling At Cat, "5 second ke liye paani peene nikla aur light on reh gayi" / Papa: 'Bijli muft ki hai kya??' / Main, glass haath mein. New topic. Shares: sibling tag.
  - 2100 reel: backlog `movie-dhoondh` (Friday-night OTT selection, mascot + template) finally got its Friday slot. Frames re-checked.
  - 2130 question story: backlog movie-dhoondh question (movie choose karne mein zyada time ya dekhne mein?), ties to 2100.
- Trend check: no swap. India search found nothing on-brand dated today. 2nd NZ Test confirmed 27 Nov (Christchurch, 3:30 AM IST), but 18 Nov `test-3-30` already used the alarm joke. Black Friday is 27 Nov but no Amazon/Flipkart India dates announced; a generic Black Friday post could go into a 26/27 Nov slot via swap on the 4 PM or tomorrow's run if a sale is confirmed. Backlog left: `saturday-alarm-teaser-story` only.
- Analytics (25 Nov 02:35): 3 followers, 0 shares. Reels steady at reach 97-111 / 113-142 views (24 Nov `battery-9` best at 142 views); 1730 images still reach 1 every day. The image distribution issue still needs the owner to check Account Status. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13; frames from system ffmpeg.
- Script: content/scripts/batch_2026-11-27.py

## 2026-11-25 ~16:00 IST (cloud run, trend check)
- Nothing missing: 25-27 Nov all filled; 28 Nov would break the 3-day cap. No swap: India search found nothing on-brand dated today (newest ~18 Nov: cyclone, NEET case, off-limits). Black Friday (27 Nov) still has no Amazon/Flipkart India dates announced, so tomorrow's evergreen slots stay; the 1st NZ Test result still couldn't be verified. Tonight's 2100 `chaabi` stays. Backlog untouched (`saturday-alarm-teaser-story`). For the 26 Nov 9 AM run (28 Nov slots, Saturday): evergreen weekend jokes; re-check Black Friday sale dates for a possible 27 Nov swap. Env: detached HEAD at start, checked out main.

## 2026-11-26 ~09:00 IST (cloud run, morning fill)
- 26-27 Nov already full. Filled Sat 28 Nov (2 days out, evergreen):
  - 1000 mood story: "Shanivaar ki subah": aaj ka plan kuch nahi, progress 100% / chai 2 / energy 50% (Monday tak bachake).
  - 1300 meme reel `storage-full`: 'Storage almost full' -> 6,212 photos, 3,400 screenshots, 2 GB family-group 'Good Morning' -> Hide the Pain Harold "har photo pe 'ye toh zaroori hai'" -> "Delete kiya: 1 blurry photo, kharid liya 100 GB Rs 130/month, EMI list mein ek aur". New topic. Shares: friend whose phone is always full.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `din-bhar-kya-kiya`: Monkey Puppet, Saturday shaam Mummy 'aaj din bhar kya kiya?' / Main, jo 2 baje utha aur 4 baje phir so gaya. New angle (monkey puppet last used in a 23 Nov reel, first image use in a while). Shares: lazy-weekend friend/sibling tag.
  - 2100 mascot reel `free-delivery`: cart Rs 149 -> 'Rs 50 aur, free delivery!' -> coke + brownie 'bachat ho gayi' -> "Delivery bachayi Rs 35, extra uda diye Rs 159, aur proud bhi hu". New topic (earlier delivery/refund/card-bill reels were different jokes). Shares: the 'bas 50 aur' friend.
  - 2130 question story: free delivery ke chakkar mein kitna extra uda diya? (ties to 2100).
- Trend check: no swap. India search found nothing on-brand dated today. Black Friday is 27 Nov but still no Amazon/Flipkart India 2026 dates confirmed (only projections), so the 27 Nov evergreen slots stay. Backlog untouched (`saturday-alarm-teaser-story`, a teaser for an already-posted reel, so it's not usable as a 1330 teaser).
- Analytics (26 Nov 01:49): 3 followers, 0 shares. 24 Nov reels 105/101 reach (battery-9 145 views best); 25 Nov reels only 16-32 reach so far (early numbers, possibly a dip). 1730 images still reach 1 every day: the image distribution issue still needs the owner to check Account Status. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13; frames from system ffmpeg. 1730 monkey-puppet template has built-in white space above the still (template asset, readable as is).
- Script: content/scripts/batch_2026-11-28.py

## 2026-11-26 ~16:00 IST (cloud run, trend check)
- Nothing missing: 26-28 Nov all filled; 29 Nov would break the 3-day cap. No swap: India trend search returned nothing dated today, and Amazon/Flipkart India Black Friday 2026 dates are still unannounced (only "expected" listings), so tonight's 2100 `atm-receipt` and tomorrow's evergreen slots stay. Backlog untouched (`saturday-alarm-teaser-story`). For the 27 Nov 9 AM run (29 Nov slots, Sunday): evergreen Sunday/Monday-dread jokes; re-check whether a Black Friday sale went live for a possible 28 Nov swap. Env: detached HEAD at start, checked out main.

## 2026-11-27 ~09:00 IST (cloud run, morning fill)
- 27-28 Nov already full. Filled Sun 29 Nov (2 days out, evergreen):
  - 1000 mood story: "Ravivaar ki subah": uthne ka time jab mann kare / chai 1 / energy 40% / Monday ka dar 60% (shaam tak 100%).
  - 1300 meme reel `papa-10-minute`: Sunday 11 baje Papa 'chal, bas 10 minute ka kaam' -> hardware dukaan, passbook, 'Gupta ji se mil lete' -> Waiting Skeleton "Papa: 'bas 2 minute, andar se aaya'" -> "4 ghante baad: Sunday khatam, kaam hua 1 nut-bolt Rs 12 ka, Papa: 'dekha, jaldi ho gaya'". New topic. Shares: sibling tag.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `shaam-6-baje`: Two Guys on a Bus (2nd use), "Shaam 6 baje, same chai, same balcony": sad = Sunday wala main 'kal Monday hai', happy = Saturday wala main 'kal Sunday hai'. Footer: 24 ghante mein personality badal gayi. Shares: colleague tag on Sunday evening.
  - 2100 mascot reel `neend-hisaab`: Sunday raat 10 baje '9 ghante neend, perfect' -> 12:30 '6.5 bhi kaafi' -> 2:10 'log 4 mein bhi jeete hai' -> "3:40 AM: 'ab sone ka kya fayda, seedha nahake office' / 6:55 AM: so gaya". New angle (raat-2-baje was overthinking, monday-quick-call was anxiety). Shares: the 'bas 1 reel aur' friend.
  - 2130 question story: Sunday raat kitne baje sote ho actually? (ties to 2100).
- Trend check: no swap. India trend search returned nothing dated today; Black Friday (today) still has no confirmed Amazon/Flipkart/Myntra India 2026 sale (only mid-Nov "not announced" reports), so the 27/28 Nov evergreen slots stay. Backlog untouched (`saturday-alarm-teaser-story`, unusable as a teaser).
- Analytics (27 Nov 01:47): 3 followers, 0 shares. Reels steady ~100-113 reach / 116-145 views (26 Nov atm-receipt 139 views); 25 Nov lift-boss stayed low at 38. 1730 images still reach 1 every day: the image distribution issue still needs the owner to check Account Status. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13; frames from system ffmpeg.
- Script: content/scripts/batch_2026-11-29.py

## 2026-11-27 ~16:00 IST (cloud run, trend check)
- Nothing missing: 27-29 Nov all filled; 30 Nov would break the 3-day cap. No swap: India trend search had nothing on-brand that could be confirmed for today (Google Trends showed an undated "zimbabwe vs india", not verified, so not used). Black Friday is today, but Amazon/Flipkart/Myntra India 2026 sales are still unconfirmed, so tonight's 2100 `movie-dhoondh` (Friday fit) and tomorrow's evergreen slots stay. Backlog untouched (`saturday-alarm-teaser-story`). For the 28 Nov 9 AM run (30 Nov slots, Monday): evergreen Monday/salary-end-of-month jokes (30 Nov = month end, salary day eve). Env: detached HEAD at start, checked out main.

## 2026-11-28 ~09:00 IST (cloud run, morning fill)
- 28-29 Nov already full. Filled Mon 30 Nov (2 days out, evergreen, month end / salary eve):
  - 1000 mood story: "Somvaar + 30 taareekh": chai 3 (udhaar pe) / energy 5% / balance mat poocho / salary kal (shayad) / himmat 0.
  - 1300 meme reel `bank-refresh`: 30 ki raat 11:58 'bas 2 minute, phir salary' -> 31 refreshes, balance Rs 87 -> Raju 'Paisa laya?' "main, apne bank app se" -> "12:21 AM: 'Server under maintenance, try after 6 AM'. Neend bhi gayi, salary bhi nahi aayi". New angle (paisa-laya only used once before, for a friend-udhaar joke). Shares: the salary-eve refresher friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `party-87`: Two Buttons (3rd use, new joke): 30 taareekh, Rs 87, dost 'aaj party hai' -> 'Sirf paani piyunga' vs 'Tabiyat kharab hai' / Main, Rs 87 ke saath. Footer: Party 30 ko hi kyu hoti hai bhai. Shares: the friend who always plans party on the 30th.
  - 2100 mascot reel `chai-chhod-di`: Monday + 30 taareekh, colleague 'chal chai pe' -> account Rs 87 -> 'nahi yaar, maine chai chhod di' -> "Kab tak? 1 taareekh subah 9:02 (salary credit hone tak)". New topic, mascot-chai brand fit. Shares: office colleague tag.
  - 2130 question story: Salary aate hi sabse pehle kya karte ho? (ties to the salary-eve theme, sets up 1 Dec).
- Trend check: no swap. India trend search found nothing dated today; 2nd NZ Test (27 Nov-1 Dec, 3:30 AM IST) is ongoing but the alarm joke was already used 18 Nov and no result/moment could be verified. Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics (28 Nov 01:29): 3 followers, 0 shares. WARNING: all 27 Nov posts, reels included, show reach 1 / views 2-3 at ~12h age, while 24-26 Nov reels had 100-145 views at the same age. Reel distribution looks like it collapsed overnight on top of the long-running image reach-1 issue. Owner notified to check Account Status / restrictions. Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13 (+ imageio-ffmpeg installed); frames from system ffmpeg. Fixed cramped Two Buttons labels and two story line-wraps before shipping.
- Script: content/scripts/batch_2026-11-30.py

## 2026-11-28 ~16:00 IST (cloud run, trend check)
- Nothing missing: 28-30 Nov all filled; 1 Dec would break the 3-day cap. No swap: India trend search had nothing on-brand that could be confirmed for today (only undated Google Trends snapshots; no verifiable IND-NZ Test moment). Tonight's 2100 `free-delivery` (Saturday fit) and tomorrow's Sunday/Monday-dread slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics not refreshed since 28 Nov 01:29 (reach-collapse warning already sent this morning). For the 29 Nov 9 AM run (1 Dec slots, Tuesday): salary day (1 taareekh) evergreen jokes, which pay off the 30 Nov salary-eve posts. Env: detached HEAD at start, checked out main.

## 2026-11-29 ~09:00 IST (cloud run, morning fill)
- 29-30 Nov already full. Filled Tue 1 Dec (2 days out, evergreen, salary day / 1 December; pays off the 30 Nov salary-eve posts):
  - 1000 mood story: "1 taareekh: salary day": chai 2 (khud ki) / energy 90% / balance full (abhi) / attitude 100% / expiry 7 taareekh.
  - 1300 meme reel `salary-yaad`: 9:02 'Salary credited' -> 9:03-9:20 dost 'woh 500?', roommate bijli bill, Mummy cylinder, gym renewal -> Hide the Pain "Sabko pata chal gaya. Main:" -> "9:21 AM: Rs 1,140 bachi. Jisko 2000 diye the: 'bro next month pakka'". New angle vs salary-mehmaan (bills) and udhaar-dost: everyone remembers you on salary day but your own lender doesn't. Shares: the friend who only says 'bhai kaisa hai' on the 1st.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `rs-43-tera`: Buff Doge vs Cheems (3rd use, new joke): 1 taareekh wala main 'Bill main dunga, tu rehne de' vs 10 taareekh wala main 'UPI kar dena, Rs 43 tera'. Footer: 9 din mein dildaar se CA ban gaya. Shares: the friend who sends Rs 43 UPI requests.
  - 2100 mascot reel `resolution-30-din`: 1 December '30 din bache' -> 2026 resolutions (gym 3 din, saving Rs 0, book page 4, jaldi sona 2:30 AM) -> '30 din mein sab kar lunga' -> "31 Dec 11:58: sab 2027 mein shift, same list bas saal badla". New topic. Shares: the 'is saal pakka' friend.
  - 2130 question story: 2026 ka kaunsa resolution abhi tak pending hai? (ties to 2100).
- Trend check: no swap. India trend search found nothing dated today; IND-NZ 2nd Test (27 Nov-1 Dec) has no verifiable moment yet. Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics (28 Nov 23:45): 3 followers, 0 shares. Reels recovered: 28 Nov reels 97/105 reach (122-125 views) after the 27 Nov reach-1 collapse. 1730 images still reach 1 every day (image distribution issue persists, owner already told). Risk of content: low.
- Env: detached HEAD at start, checked out main; python3.13 (system python's PIL broken); frames via system ffmpeg. Fixed an orphan wrap in the salary-yaad punchline and a line wrap in the mood story before shipping.
- Script: content/scripts/batch_2026-12-01.py

## 2026-11-29 ~16:00 IST (cloud run, trend check)
- Nothing missing: 29 Nov-1 Dec all filled; 2 Dec would break the 3-day cap. No swap: the India trend search had nothing on-brand dated today (only undated Google Trends snapshots), and no 2026 IND-NZ Test moment could be verified. Tonight's 2100 `neend-hisaab` (Sunday-night fit) and tomorrow's month-end/salary-eve slots stay. Backlog untouched (`saturday-alarm-teaser-story`). For the 30 Nov 9 AM run (2 Dec slots, Wednesday): evergreen post-salary/early-December jokes, but avoid repeating the 1 Dec salary-yaad / rs-43 angles. Env: detached HEAD at start, checked out main.

## 2026-11-30 ~09:00 IST (cloud run, morning fill)
- 30 Nov-1 Dec already full. Filled Wed 2 Dec (2 days out, evergreen, post-salary midweek; avoided the 1 Dec salary-yaad / rs-43 angles):
  - 1000 mood story: "Budhvaar: hafte ka beech": chai 3 / energy 35% / balance aadha gaya / motivation Friday ko / weekend door hai.
  - 1300 meme reel `captcha`: online form 25 min 'bas submit karna hai' -> captcha galat x3, session expired -> This Is Fine "main, shuru se bharte hue" -> "Try 4: 'Prove you are not a robot'. Bhai ab mujhe bhi pakka nahi pata". New topic. Shares: the friend whose form always expires.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `jar-ka-dhakkan`: Jethalal thinking (2nd use, new joke): 'Beta, zara idhar aana' -> kya toda / result aa gaya / rishta aaya?! -> Mummy: 'jar ka dhakkan khol de'. Footer: ghar mein meri asli post: dhakkan opener. Shares: universal Indian-parents moment.
  - 2100 mascot reel `expense-app`: 1 Dec 'is mahine se hisaab rakhunga' -> app: chai/khana/petrol/Misc Rs 3,400 (??) -> 'yeh kab hua?' -> "2 Dec raat 9 baje: app uninstall. Jo dikhta nahi, woh dukh bhi nahi deta". New topic, follows salary day. Shares: the 'is baar budget banaunga' friend.
  - 2130 question story: Salary ka kitna percent bacha hai abhi?
- Trend check: no swap. India trend search had nothing dated today (only undated Google Trends snapshots, unverified cricket items). Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics (30 Nov 00:26): 3 followers, 0 shares. Reels steady 98-117 reach / 123-153 views (29 Nov neend-hisaab best at 153 views). 1730 images still reach 1 (known issue, owner already told). Risk of content: low. Note: the jethalal-thinking library template carries a faint third-party watermark in panel 1 (template as curated).
- Fixed before shipping: panel-4 text overflowing in the Jethalal image, line wraps in mood + question stories.
- Env: detached HEAD at start, checked out main; python3.13; frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-02.py

## 2026-11-30 ~16:00 IST (cloud run, trend check)
- Nothing missing: 30 Nov-2 Dec all filled; 3 Dec would break the 3-day cap. No swap: the India trend search had nothing on-brand dated today (only stale or undated results; no IND-NZ moment could be verified for 2026). Tonight's 2100 `chai-chhod-di` (month-end fit) and tomorrow's salary-day slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics not refreshed since 30 Nov 00:26. For the 1 Dec 9 AM run (3 Dec slots, Thursday): evergreen early-December/midweek jokes; avoid repeating the 2 Dec captcha / expense-app / jar-ka-dhakkan angles. Env: detached HEAD at start, checked out main.

## 2026-12-01 ~09:00 IST (cloud run, morning fill)
- 1-2 Dec already full. Filled Thu 3 Dec (2 days out, evergreen; avoided the 2 Dec captcha / expense-app / jar-ka-dhakkan angles and past goa / nahana / alarm / trade-offer jokes):
  - 1000 mood story: "Guruvaar: thand + kaam": chai 4 (garam) / energy 30% / rajai abhi bhi yaad / motivation Friday ko.
  - 1300 meme reel `phone-bechna`: old phone online at Rs 8,000 -> 14x 'Is it available?' + 'last kitna?' -> '150 rupiya dega' still -> "Final deal: Rs 5,500 + charger + cover free + 'bhai ghar tak de jao'". New topic. Shares: the 'last kitna?' friend.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `free-trial`: Is This A Pigeon (new template for us): Main / '7 din ka FREE trial' / 'Yeh toh free hai na?'. Footer: 8th din Rs 1,499 auto-debit, cancel gayab. Shares: the friend who never cancels trials.
  - 2100 mascot reel `heater-bill`: December room heater -> bijli bill Rs 4,800 -> Papa 'heater kisne chalaya?' -> "Ab mera heater: 3 sweater, 2 rajai, 1 garam chai aur Papa ka gussa". Winter + parents, new angle. Shares: the 'bas aaj raat heater' friend.
  - 2130 question story: Kitne free trial cancel karna bhool gaye ho?
- Trend check: no swap. India trend search returned nothing dated today. Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics not refreshed since 30 Nov 00:26 (3 followers, reels ~100-150 views, 1730 images reach 1: known issue). Risk of content: low.
- Fixed before shipping: orphan word in the free-trial footer.
- Env: detached HEAD at start, checked out main; python3.13; frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-03.py

## 2026-12-01 ~16:00 IST (cloud run, trend check)
- Nothing missing: 1-3 Dec all filled; 4 Dec would break the 3-day cap. No swap: the India trend search had nothing dated today (only 2025/older results), and no 2026 IND-NZ Test result could be verified. Tonight's 2100 `resolution-30-din` (1 December fit) and tomorrow's slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics (1 Dec 08:35): 3 followers, 0 shares; reels steady 91-118 reach / 123-154 views, 1730 images still reach 1 (known issue). For the 2 Dec 9 AM run (4 Dec slots, Friday): evergreen Friday/weekend-eve jokes; avoid repeating the 3 Dec phone-bechna / free-trial / heater-bill angles. Env: on main, clean pull.

## 2026-12-02 ~09:00 IST (cloud run, morning fill)
- 2-3 Dec already full. Filled Fri 4 Dec (2 days out, evergreen, Friday + winter; avoided the 3 Dec phone-bechna / free-trial / heater-bill angles and the past friday-hey / alternate-saturday / shagun / papa-10-minute jokes):
  - 1000 mood story: "Shukravaar: bas aaj ka din": chai 3 / energy 40% / kaam 'kar raha hu' / dimaag weekend pe / rajai wait kar rahi.
  - 1300 meme reel `jacket-500`: sardi ki pehli subah purani jacket -> jeb mein Rs 500 -> Raju posing still "Main, us waqt" -> "Agle 20 minute: saari jackets, jeans, bag check. Mila: 2 Eclairs wrapper aur 2019 ka bill". New topic. Shares: the friend who checks every jacket pocket.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `rajai-vs-list`: Distracted Boyfriend (3rd use, new joke): Saturday 7 AM alarm, Main looking at 'Rajai, 10 baje tak' over 'Saturday ki to-do list (14 kaam)'. Footer: List ko bhi pata hai, woh kabhi nahi jeetegi. Shares: the 'kal bahut kaam karunga' friend.
  - 2100 mascot reel `kab-aayega`: Friday raat 'Mummy, 10 baje tak aa jaunga' -> 9:00/9:15/9:30 Mummy calls -> 9:31 Papa calling -> "9:58 PM ghar pe. Mummy: 'Itni jaldi? Sab theek hai na? Ladai hui kya?'". Indian parents, Friday night. Shares: the friend whose Mummy calls every 15 min.
  - 2130 question story: Mummy ka 'kab aayega?' roz kitni baar?
- Trend check: no swap. India trend search had nothing dated today; next on-brand cricket is IND vs SL ODIs from 13 Dec (venue of the 1st ODI conflicting in sources, recheck before using). Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics not refreshed since 1 Dec 08:35 (3 followers, reels ~90-120 reach, 1730 images reach 1: known issue). Risk of content: low.
- Fixed before shipping: orphan 'PE' in the kab-aayega punchline head, line wraps in mood + question stories.
- Env: detached HEAD at start, checked out main; python3.13; frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-04.py

## 2026-12-02 ~16:00 IST (cloud run, trend check)
- Nothing missing: 2-4 Dec all filled; 5 Dec would break the 3-day cap. No swap: the India trend search had nothing dated today (only older results; the July 'Cockroach' protest meme wave is political, hard limit). Tonight's 2100 `expense-app` (post-salary fit) and tomorrow's slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics not refreshed since 1 Dec 08:35. For the 3 Dec 9 AM run (5 Dec slots, Saturday): evergreen weekend/winter jokes; avoid repeating the 4 Dec jacket-500 / rajai-vs-list / kab-aayega angles; the backlog saturday-alarm story could fill the 5 Dec 1000 slot. Env: detached HEAD at start, checked out main.

## 2026-12-03 ~09:00 IST (cloud run, morning fill)
- 3-4 Dec already full. Filled Sat 5 Dec (2 days out, evergreen, Saturday + winter; avoided the 4 Dec jacket-500 / rajai-vs-list / kab-aayega angles and past haircut / delivery / udhaar / storage / plan-cancel / shaadi jokes):
  - 1000 mood story: "Shanivaar: no alarm": alarm band / uthe 11 baje / chai 2 (bed pe) / plan kuch nahi / guilt thoda sa.
  - 1300 meme reel `mehmaan-cup`: Mummy 'shaam ko Sharma aunty aa rahi hai' -> 3 ghante: cushion cover, sofa plastic hata, showcase wale cup BAHAR -> Hera Pheri trio shocked still "Hum, pehli baar woh cup dekhte hue" -> "6 baje aunty ka call: 'aaj nahi aa paayenge'. Cup wapas showcase, agle 6 saal ke liye". New topic. Shares: every Indian home has guest-only cups.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `mall-window`: Gru's Plan (first use): Mall jaunga / sirf dekhne jaunga, lunga kuch nahi / parking 100 popcorn 450 coffee 350 (x2). Footer: Kuch nahi khareeda, phir bhi Rs 900 gaye. Shares: the 'bas ghoomne chalte hain' friend.
  - 2100 mascot reel `scooty-kick`: sardi ki subah scooty start karni hai -> self start fail, kick 1/7/15/choke/22 -> kick 30: poora mohalla balcony mein -> "Kick 37: START! Pasina aa gaya, sardi chali gayi. Bas ab yaad nahi jaana kahan tha". New topic. Shares: the friend whose scooty needs 40 kicks.
  - 2130 question story: Tumhari scooty sardi mein kitni kick mein uthti hai? (ties to 2100).
- Backlog `saturday-alarm-teaser-story` NOT used: it's a teaser for an old reel ('naya reel feed pe'), so it would mislead in the mood slot. Kept in backlog; consider deleting it.
- Trend check: no swap. India trend search had nothing dated today. Next on-brand cricket: IND vs SL ODIs from 13 Dec (recheck venue/date before use).
- Analytics (2 Dec 15:10): 3 followers; per-post metrics not in latest.json this time. Risk of content: low (aunty is a generic name, no real person).
- Fixed before shipping: 'SELF START' beat contradicted the kicks (now 'SELF START FAIL. AB KICK:'), orphan 'mein,' in the mehmaan punchline, Gru panels didn't add up to Rs 900 (now 100+450+350).
- Env: detached HEAD at start, checked out main; python3.13 (system PIL broken); frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-05.py

## 2026-12-03 ~16:00 IST (cloud run, trend check)
- Nothing missing: 3-5 Dec all filled; 6 Dec would break the 3-day cap. No swap: the India trend search had nothing usable for today (only a real-person controversy, which is off-limits), and India has no match this week (IND vs SL ODIs start 13 Dec, venue still conflicting in sources). Tonight's 2100 `heater-bill` and tomorrow's slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics not refreshed since 2 Dec 15:10 (3 followers). For the 4 Dec 9 AM run (6 Dec slots, Sunday): evergreen Sunday/Monday-eve + winter jokes; avoid the 5 Dec mehmaan-cup / mall-window / scooty-kick angles. Env: detached HEAD at start, checked out main.

## 2026-12-04 ~09:00 IST (cloud run, morning fill)
- 4-5 Dec already full. Filled Sun 6 Dec (2 days out, evergreen, Sunday + winter; avoided the 5 Dec mehmaan-cup / mall-window / scooty-kick angles, past dhaniya, Mummy-forward (woman-yelling-cat x2) and battery-9 jokes):
  - 1000 mood story: "Ravivaar: chhutti": uthe 10 baje / chai 3, dhoop mein / nahana: dekhte hai / Monday dar: 6 se.
  - 1300 meme reel `chhat-dhoop`: Mummy 'sab chhat pe, dhoop aayi!' -> achaar martaban, rajai, papad, mungfali aur main chair leke -> Squidward window still "3 baje, dhoop sirf padosi ki chhat pe" -> "Pura Sunday chhat pe. Har 20 min chair khiskayi. Kaam zero. Bas aadha chehra kaala". New topic. Shares: every north-Indian winter Sunday.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `december-bachpan`: Buff Doge vs Cheems (6th use, new joke): bachpan subah 7 baje cricket half pant mein vs ab rajai se haath nikalna bhi adventure. Footer: Thand wahi hai, bas hum purane ho gaye. Shares: the childhood cricket friend.
  - 2100 mascot reel `ek-charger`: 4 log, 1 charger -> Papa 96% / Mummy 81% / Bhai 64% / Main 3% -> sofa, bed, kitchen: gayab -> "Mila Papa ke takiye ke neeche. Phone 100% pe, phir bhi laga hai: 'raat bhar lagao, battery strong hoti hai'". Parents, new angle. Shares: every house with a charger fight.
  - 2130 question story: Tumhare ghar mein charger pe pehla haq kiska hai? (ties to 2100).
- Trend check: no swap. India trend search had nothing dated today. Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics (3 Dec 19:38): 3 followers, 0 shares; reels steady 107-116 reach / 135-145 views, 1730 images reach 1 (known issue). Risk of content: low.
- Fixed before shipping: orphan "HAI'" in chhat-dhoop hook, label wraps in Buff Doge, line wraps in mood story.
- Env: on main, clean pull; python3.13; frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-06.py

## 2026-12-04 ~16:00 IST (cloud run, trend check)
- Nothing missing: 4-6 Dec all filled; 7 Dec would break the 3-day cap. No swap: the India trend search had nothing usable for today (World Chess Championship is about a real player, other hits were politics/real-person controversy or undated). Tonight's 2100 `kab-aayega` (Friday night fit) and tomorrow's slots stay. Backlog untouched (`saturday-alarm-teaser-story`). Analytics not refreshed since 3 Dec 19:38 (3 followers). For the 5 Dec 9 AM run (7 Dec slots, Monday): evergreen Monday + winter jokes; avoid the 6 Dec chhat-dhoop / december-bachpan / ek-charger angles. Env: detached HEAD at start, checked out main.

## 2026-12-05 ~09:00 IST (cloud run, morning fill)
- 5-6 Dec already full. Filled Mon 7 Dec (2 days out, evergreen, Monday + winter; avoided the 6 Dec chhat-dhoop / december-bachpan / ek-charger angles and past geyser, office-AC, mummy-sweater, rajma-canteen, neend-hisaab jokes):
  - 1000 mood story: "Somvaar: phir se": alarm 5 baar snooze / chai 1, jaldi mein / rajai chhodi: majboori / Friday 4 din door.
  - 1300 meme reel `cab-4-min`: Monday 8:45, office 9:30, 'driver 4 min away' -> 8:50/9:00 4 min, 9:10 6 min away, gaadi ulta -> Hera Pheri 'ab tak toh usko aa jaana chahiye tha' still -> "9:20 driver ne cancel kiya. Cancellation fee Rs 50 mere account se. Manager: 'aaj bhi late?'". New topic, no app/company named. Shares: every office-goer's cab wait.
  - 1330 teaser story of the 1300 reel.
  - 1730 image `dal-ka-safar`: Expanding Brain (3rd use, new joke): Sunday ki bachi dal -> Mon dal / Tue dal paratha / Wed dal ke pakode / Thu 'naya item hai, kha ke dekh'. Footer: Dal khatam nahi hoti, bas naam badalti hai. Shares: every desi home recycles leftovers.
  - 2100 mascot reel `light-band`: raat 11, rajai perfect garam -> light on hai -> options (utho nahi / bhai: 'mujhe kya') -> "Papa: 'Light kaun band karega?' Utha, band ki, wapas. Rajai barf, neend gayab, bhai so gaya". New topic. Shares: the sibling who never switches off the light.
  - 2130 question story: Rajai mein ghusne ke baad light kaun band karta hai? (ties to 2100).
- Trend check: no swap. India trend search had nothing usable dated today (chess = real player, politics). Backlog untouched (`saturday-alarm-teaser-story`).
- Analytics (5 Dec 01:04): 3 followers, 0 shares; reels steady 101-117 reach / 135-152 views, 1730 images reach 1 (known issue). Risk of content: low.
- Fixed before shipping: Expanding Brain labels touching the image edge (shortened to Mon/Tue/Wed/Thu).
- Env: on main, clean pull; python3.13; frames via system ffmpeg.
- Script: content/scripts/batch_2026-12-07.py

# vidIQ research log (reuse before spending credits)

**Owner, 15 Dec:** vidIQ = research only (keywords, outliers, trends, title scores, peers). Don't connect Gulp Lab; channel analytics and edits go through the direct YouTube API.

## 15 Dec 2026 — first audit (45 credits used; balance 150 → ~105, renews 14 Jan)
**Access:** first connect (15 Dec) linked the WRONG channel: Arcigma @arcigma (UCc0KaNaUr0S55gjbP1f-jkw). Gulp Lab = UCvRQ6GBOWTSjiq2ee9qYvbA (@gulplab); always pass this channelId and check vidiq_user_channels lists it before any private-analytics or audit call. Edits done with `yt_api.py` meanwhile.

**Keyword research (monthly YouTube searches, competition 0–100):**
| Topic | Best phrase | Searches | Comp | Note |
|---|---|---|---|---|
| frog (EP07) | weird animal facts | 95k | 48 | rising +46% |
| flytrap (EP08) | venus flytrap | 93k | 51 | daily searches +101% on 13 Dec; "venus flytrap eating" long tail |
| starfish (EP09) | starfish eating | 13k | 39 | also "sea star" 114k, "starfish moving" 14k/18 |
| seawater (EP10) | salt water | 305k | 58 | falling −31%; "drinking salt water" <750 |
| water journey (EP11) | what happens when you drink water | 77k | 36 | rising +46%: best opportunity found |
| anteater (EP12) | giant anteater | 157k | 64 | VN 50% of searches |
| black swallower (EP14) | black swallower | 32k | 53 | "black swallower fish" 12k/46 |
| python heart (EP16) | — | <750 | — | "python" = programming (13M); avoid #python |

**Shorts outliers ("how animals eat and swallow prey"):** "Strange Things Found Inside Animals" 7M (8.2× channel avg); eel bursting through a heron 13.8M (31 s); cat-tongue drinking 27× breakout on a 4.5k-sub channel. Lesson: inside-the-animal / X-ray reveals (our GULP-CAM) are the breakout angle; 25–35 s works.

**Applied on YouTube (snippet only, publishAt verified unchanged):**
- EP11 `1p1pxueeqqQ`: description line 1 → "What happens when you drink water? 💧 Where does it go?"
- EP07 `2YAOB459Be4`: hashtag #science → #weirdanimalfacts
- EP16 `VL2Bi-QUjKc`: hashtag #python → #weirdanimalfacts
- EP08 `In-X0W7H3aM`: tag + "venus flytrap eating"
- EP09 `5e0JzanfWTg`: tag + "starfish eating"
- No change: EP10, EP12, EP14 (already on the best phrases), titles (no scoring data yet).

## 15 Dec 2026 — channel audit (public half, 10 cr) + 1 keyword (5 cr); ~90 credits left
vidIQ still lists only Arcigma after two reconnects; Gulp Lab is probably on another Google login. Audit run on UCvRQ6GBOWTSjiq2ee9qYvbA with public data; private numbers from yt_report.py.
- **Our winners vs losers (public views):** EP06 pelican 8K in 3 days (v2 kit, "This [animal]…"); whale 3.4K, gum 3.2K, snake egg 2.7K, mint 1.3K. AI-style/medical/off-promise flopped: pineapple 7, spicy 12, watermelon 11, 3 AM brain 31, cardiac long 15, cardiac Shorts 140–202.
- **EP06 private (day 3):** 4,252 views, 2,284 engaged, stayed 0.54, avg viewed 76.1%, Shorts feed 4,104 / search 110.
- **Niche breakouts (Shorts):** "What Happens When You Swallow?" 1.1M (384×, 9.4K-sub channel); kidney stone 132K (557×); woodpecker concussion 720K (73×); "What's inside your ear" 21×. Body-inside + swallow topics are breaking out for tiny channels.
- **Keyword:** "what happens when you swallow" 66K/mo, comp 48; "human body facts" 265K/44; "epiglottis" 10K. Sent to EP13 session for its package.
- **Peers:** Learning with Ayat (185 subs, +136% views), ZABOOM, NAZAR 3D science, Curiosity Explained.
- **Lesson:** stick to the promise (something gets swallowed, shown inside). Body "what happens when you swallow X" + big-gulp animals; never health/medical explainers or AI-looking art.

## 15 Dec 2026 — Gulp Lab connected; topic picks (40 cr) + EP11 title (10 cr); 45 credits left (renews 14 Jan)
- Blueprint: none yet for Gulp Lab.
- Topic keywords: chameleon tongue 14K/55 (slow motion +106%); why doesn't your stomach digest itself 16.6K/37; pitcher plant 33K/42 (+142%); gulper eel 26K/57; mouthbrooding fish <750; swallow upside down <750; swallows per day <750.
- Body outliers (3 months): swallowed tooth 155K and 31K (7.8×); food digestion journey 1.2M (386×, AI-labelled); stomach growls 6.1M (Zack D.). → EP25 swapped to "What happens if you swallow a tooth".
- EP11 `1p1pxueeqqQ` title: "What Happens When You Drink Water? 💧" scored 96 vs 88 for the old title → applied; line 1 reverted to "Where does water go after you drink it? 💧" to avoid repeating the title. publishAt 24 Dec unchanged.

## 15 Dec 2026 — title scores EP08–EP10 (30 cr; 15 left until 14 Jan)
| Ep | Current | Score | Alternative | Score | Decision |
|---|---|---|---|---|---|
| EP08 | This Plant Can Count to Five! 🪰 | 87 | This Venus Flytrap Can Count! 🪰 | 81 | keep |
| EP09 | This Starfish Puts Its Stomach Inside Its Food! 😨 | 85 | How a Starfish Eats a Clam With Its Stomach 😨 | 87 | keep (+2 = noise) |
| EP10 | This Water Makes You Even Thirstier! 🌊 | 88 | What Happens If You Drink Seawater? 🌊 | 91 | keep (+3, keyword <750/mo, line 1 already asks it) |
**Rule:** change a scheduled title only for a gain of ≥5 points or a real search phrase (EP11: +8 and 77K/mo). Lesson: the "This [thing]…" hook already scores 85–88; searchable "What happens…" questions score highest (91–96).

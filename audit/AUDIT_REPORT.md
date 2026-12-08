# Gulp Lab — Growth, Production & Compliance Audit

Date: 8 Dec 2026 · Channel: Gulp Lab (@gulplab, `UCvRQ6GBOWTSjiq2ee9qYvbA`) · 22 subscribers · 12 public videos + 2 scheduled
Data: YouTube Analytics API + Data API (owner OAuth), analytics complete up to 5 Dec 2026. Raw numbers: `audit/data/snapshot.json`.

**Labels used in this report**
- **[DATA]**: measured from our own analytics or from YouTube API data on competitors.
- **[OFFICIAL]**: YouTube Help Center text, read 8 Dec 2026.
- **[HYPOTHESIS]**: a judgement call. Test it, don't treat it as fact.

---

## 0. Executive summary

1. **YouTube *is* showing our Shorts to people, but they swipe away.** [DATA]
   - 91% of all views came from the Shorts feed. The first five Shorts each got a test batch of 1.3k–3.4k views. None of them "graduated" to wider distribution.
   - Stayed-to-watch proxy (engaged views ÷ views) was 50–58% on our best videos. It fell to about 30% on the December AI-image videos.
   - Tags and hashtags can't fix this. Among 348 niche videos with 1M+ views, 42% use **no hashtag**, 50% have **no tags** and 36% have an **empty description**.
2. **Viewers leave in the middle.** [DATA] On snake, mint and black hole, the watch ratio goes from about 0.85 at 20% of the video to about 0.48 at 50%. YouTube's own comparison with similar Shorts ("relative retention") is 0.17–0.26 in that zone: the bottom quarter. Gum (91.6% average viewed) and whale (81.5%) are the exceptions.
3. **The channel changed identity three times in 25 days.** [DATA] It went from 2D code cartoons, to AI-image "Pixar-like" scenes, to a medical-emergency series plus a long video. Every December upload got 8–140 views. [HYPOTHESIS] The feed no longer knows which viewers to test the channel on.
4. **The production kit described in CLAUDE.md is not in GitHub.** [DATA]
   - `gulp-lab` contains only the OAuth website. The owner's other repo (`wobble`) contains only another channel's audit files.
   - Every new session would rebuild the engine from zero. That is the biggest usage leak.
5. **Compliance gaps.** [DATA]
   - 7 published videos and both scheduled ones use generative-AI imagery. That is against the channel's own rule (§13) and against the owner's goal of "no AI slop".
   - None of them has YouTube's altered/synthetic-content setting switched on.
   - Two live descriptions (whale, black hole) are template placeholder text: *"two sentences, 5 source links, and #shorts …"*.
6. **What the winners do.** [DATA]
   - Niche leaders publish **25–35 s** Shorts. Frame 0 is a mid-action extreme close-up. Most tell a mini-story (a person or animal with a problem), and most have captions.
   - Volume is not what wins:
     - **Facts Dastan** (9.7M subs) posts about 2 per week: median length 26 s, median **1.14M views**.
     - Small channels posting 7–11 per week (Terraon, Polybrained, BeHealthy) have medians of **4k–10k**.

### Top actions, in priority order

| # | Action | Who | When |
|---|---|---|---|
| P0-1 | **Hold the 2 scheduled AI-image Shorts** (set them private, don't delete). Remake both topics later in the new style. | production session (API) | before Wed 9 Dec 14:15 UTC |
| P0-2 | Replace the 2 placeholder descriptions (whale, black hole) | production session (API) | today |
| P0-3 | Switch on **Altered or synthetic content = Yes** for every published video that used AI-generated realistic imagery (list in §6) | production session (API); owner confirms the list | today |
| P0-4 | Rebuild the kit as **v2**, **commit and push it after every milestone**, and add an environment setup script | production session | first |
| P1-1 | New story engine: no fixed Step 1/2/3 template; 8 rotating formats; 25–35 s; a re-hook every 5–7 s; twist at about 60% | production | every episode |
| P1-2 | Captions back on: 1–3-word "punch captions", synced to the voice | production | every episode |
| P1-3 | Natural voice: Gemini TTS with directed delivery (Kokoro stays as fallback). Owner picks from 3 samples. | production + owner (one listen) | before EP06 |
| P1-4 | Better sound: original music rendered through a real-instrument SoundFont, upgraded synthesised SFX, an automatic Gemini "listen check" on every mix | production | before EP06 |
| P1-5 | Premium 2D look: lighting, rim light, soft shadows, depth blur, motion blur, parallax, particles, one signature device ("GULP-CAM" X-ray) | production | engine v2 |
| P2-1 | 3 Shorts per week (Tue/Thu/Sat 14:00 UTC); 1 long-form at the end of the month, its derived Short after it | production + owner | calendar |
| P2-2 | Metadata standard: searchable title + 1 emoji, keyword first line, **6–8 researched hashtags**, 8–12 tags, category **Entertainment** for all | production | every upload |
| P2-3 | Analytics loop: pull stats at 48 h and 7 days after each upload, log them, adjust the next episode | production | ongoing |
| P3 | Channel hygiene: remove "science for kids" and other spammy channel keywords, add 2 playlists, move the Google OAuth app to "In production" | production + owner | this week |

---

## 1. Channel audit

### 1.1 All uploads

| Published | Title | Length | Views | Stayed proxy\* | Avg viewed | Style |
|---|---|---|---|---|---|---|
| 14 Nov | What Happens If You Swallow Gum? 😳 | 45 s | 3,236 | 0.54 | **91.6%** | 2D code, captions |
| 17 Nov | What Happens If You Swallow a Watermelon Seed? 🍉 | 47 s | 11 | 0.18 | — | 2D code, captions |
| 19 Nov | What Happens When a Black Hole Eats a Star? 🕳️ | 41 s | 345 | 0.50 | 55.8% | 2D code, captions |
| 23 Nov | The Biggest Gulp on Earth 🐋 | 41 s | **3,437** | 0.55 | 81.5% | 2D code, no captions |
| 25 Nov | How a Snake Swallows an Egg Bigger Than Its Head 😳 | 38 s | 2,615 | 0.53 | 56.9% | 2D code, no captions |
| 30 Nov | Why Mint Tricks Your Brain Into Feeling Cold 🥶 | 41 s | 1,333 | **0.58** | 55.5% | AI background + cartoon character |
| 1 Dec | Can Popcorn Pop Inside Your Stomach 🍿😱 | 41 s | 140 | 0.31 | 63.1% | AI photoreal |
| 2 Dec | What Happens to Your Brain at 3 AM | 41 s | 30 | 0.30 | 82.0% | AI photoreal (lab mice) |
| 3 Dec | Vinegar Turned This Egg Into Rubber! 🥚✨ | 11 s | 45 | 0.30 | (loops) | AI 3D |
| 6 Dec | What Happens When Your Heart Stops? (long) | 4:40 | 8 | — | — | AI 3D |
| 6 Dec | Why You Black Out During Cardiac Arrest | 35 s | 112 | n/a yet | n/a | AI 3D |
| 7 Dec | He Collapsed. Could Bystander CPR and an AED Save Him? | 34 s | 117 | n/a yet | n/a | AI 3D |
| 9 Dec (sched.) | Stop Drinking Water After Spicy Food! | 41 s | — | — | — | AI 3D |
| 10 Dec (sched.) | This Fruit Literally Eats You Back! | 41 s | — | — | — | AI background + cartoon character |

\* Stayed proxy = engagedViews ÷ views. Since March 2025, a Shorts "view" counts every start. An engaged view needs the viewer to stay past the first seconds. This is the closest API equivalent of Studio's "viewed vs swiped away".

**Retention curves** (watch ratio at 10 / 30 / 50 / 90 / 100% of the video) [DATA]:

| Video | 10% | 30% | 50% | 90% | end | Relative retention in the middle\*\* |
|---|---|---|---|---|---|---|
| Gum | 1.19 | 0.98 | 0.93 | 0.68 | 0.54 | 0.66–0.75 (good) |
| Whale | 1.20 | 0.88 | 0.78 | 0.60 | 0.55 | 0.54–0.61 |
| Snake | 1.04 | 0.61 | 0.48 | 0.38 | 0.30 | **0.17–0.23** |
| Mint | 1.06 | 0.61 | 0.49 | 0.32 | 0.18 | **0.17–0.19** |
| Black hole | 1.05 | 0.63 | 0.48 | 0.30 | 0.28 | 0.28–0.34 |
| Popcorn | 1.16 | 0.84 | 0.60 | 0.30 | 0.23 | 0.35 |

\*\* YouTube's `relativeRetentionPerformance`: 0 = worst and 1 = best compared with videos of similar length.

**Audience** [DATA]
- **Age:** 35–44 (37%), 25–34 (28%), 45–54 (12%), 18–24 (11%), 13–17 (11%). **77% are adults aged 25–54.**
- **Countries:** US 2,325 views, Pakistan 1,119, Philippines 1,054, India 884, UK 541, South Africa 328, Kenya 231. Mostly English-capable audiences.
- **Devices:** mobile 64%, tablet 16%, TV 16%, desktop 4%.
- **Traffic:** Shorts feed 91%, YouTube search 6.8%, subscribers 1.5%.
- **Search matters for some videos:** snake 311 search views, gum 197, whale 125.
- Every video's views peak on days 1–2 and die by day 4.

### 1.2 Why the videos underperformed (ranked)

1. **The first 1–2 seconds don't stop the swipe.** [DATA] About 45–50% of viewers left immediately on the best videos, and about 70% on the December videos.
   - [HYPOTHESIS] Frame 0 is a static title card: big 2-line text over the subject. Leaders' frame 0 is a moving, mid-action close-up with little or no text. Viewers read our title card as an ad or thumbnail and swipe.
2. **A mid-video sag caused by a lecture structure.** [DATA] Retention drops between 20% and 50% of the video, exactly where "Step 1 / Step 2" starts.
   - [HYPOTHESIS] Numbered steps tell the viewer "this is a lesson". There is no character goal, no stakes and no new question to hold them.
3. **Identity whiplash.** [DATA]
   - Three visual styles in 25 days.
   - The topics drifted from "things getting gulped" to brain at 3 AM, vinegar eggs, cardiac arrest and CPR.
   - A 4:40 long video went to a 22-subscriber channel and got 8 views.
   - [HYPOTHESIS] Each upload's test batch got smaller (1.3–3.4k → 30–140) because the system had no consistent viewer group to test on.
4. **AI-image look.** [DATA] The December AI-image videos have the worst stayed proxy (0.30–0.31). [HYPOTHESIS] Generic AI imagery looks like the thousands of other AI Shorts and gets swiped.
5. **Length.** [DATA] We run 38–47 s. Niche leaders' medians are 26–35 s (§3).
6. **Captions removed for auto-dubbing that may not apply to Shorts.** [OFFICIAL] YouTube's auto-dubbing help page does not mention Shorts. [DATA] Our best-retaining video (gum, 91.6%) had captions. Most leaders show captions.
7. **Metadata errors.** [DATA] Two placeholder descriptions are live, and categories are mixed (15, 24, 28). These are minor for the Shorts feed but cost search traffic.

### 1.3 "YouTube isn't showing our videos to the right people"

Partly true, but not for the reason of tags or hashtags. [DATA]
- **It is showing them:** about 1.3k–3.4k test views per Short in November, to an adult, English-capable audience.
- **The feed doesn't widen** because too many viewers swipe in the first seconds and the middle sags.
- **Metadata is not what lifts the top videos:** the million-view niche videos often have no tags or hashtags at all.
- Metadata **does** matter for **search** (7% of our views, 12% on snake) and for the first guess about who to test on. So we fix it properly (§7 and `METADATA_FIXES.md`), but the big lever is the first 2 seconds and the middle of the video.

---

## 2. Production audit (the CLAUDE.md workflow and the videos)

### 2.1 Workflow and repository
- **[DATA] The kit is lost.** `engine/`, `episodes/`, `out/`, `build.py`, `TOPICS.md` and `LICENSES.md` are in no repo. `gulp-lab` main has only `index.html`, `privacy.html`, `terms.html`, `contact.html`, `data-deletion.html`, `style.css` and the Google verification file.
- **The CLAUDE.md is stale.** It stops at ep005 and doesn't describe how the 7 AI-image videos were made.
- **The environment has no setup script.** Every session reinstalls skia, kokoro, fonts and whisper, which wastes usage.
- **The `gulp-lab` repo is public.** Fine for code, but never commit keys or analytics exports with personal data.
- **Good practices to keep:** a pure-function-of-time scene engine, word-synced timing via whisper alignment, two-source fact-checking, numeric loop verification, −14 LUFS, safe zones, and studying competitor frames.

### 2.2 Visuals (from frames of our 12 videos)
- **The 2D code cartoons (ep1–5) are clean and readable, but flat:**
  - one light source, no shadows, no depth, no texture, no motion blur;
  - a big title card on frame 0;
  - the permanent header pill and step badges add clutter.
- The red ring and red arrow device is good: keep it.
- **The AI-image videos look like generic AI Shorts.** Pixar-like teen, photoreal popcorn, lab mice. That is the "AI slop" look the owner wants to eliminate. They also mix two worlds: a 2D white-ball character pasted onto photoreal kitchens.

### 2.3 Storytelling
- The show bible (Hook → Tease → Step 1–3 → Payoff → Loop) is the **same template every episode**.
  - That is a retention risk (the mid-video sag above).
  - It is also a policy risk: [OFFICIAL] YouTube's monetization policy lists *"templated storylines"* and content that *"looks like it's made with a template, or that may feel repetitive to viewers after watching several videos in a row"* as ineligible.
- 110–130 words in 33–38 s is dense. Leaders use about 70–95 words in 25–33 s and let the visuals carry the rest.
- **What works:** the loop line back to line 1, myth busting, numbers on screen, and the sound words (GULP!, CRACK!).

### 2.4 Voice
- Kokoro `af_heart` at a flat 1.0 speed is clear, but its delivery is uniform. That is the "robotic" feel: no surprise, no whisper, no laugh, no emphasis.
- [DATA] The environment's Gemini key offers TTS models (`gemini-2.5-pro-preview-tts`, `gemini-2.5-flash-preview-tts`, `gemini-3.1-flash-tts-preview`, `gemini-3.8-flash-tts`). These take **style direction** per line ("whisper", "excited", "deadpan"). CLAUDE.md §13 already allows Gemini TTS.

### 2.5 Sound
- Code-synthesised music and SFX are copyright-safe but usually sound thin and "chiptune".
- Upgrade path that stays inside the rules:
  - **Music:** compose original MIDI and render it with FluidSynth (LGPL) and the **FluidR3_GM SoundFont (MIT licence)**. That gives real-sounding instruments, and the music is still our own composition.
  - **SFX:** layered synthesis (transient + body + tail, filtered noise, pitch envelopes) plus convolution reverb with synthesised room impulses.
  - **Optional:** the owner records 20–30 phone Foley sounds once (bite, crunch, slurp, splash, pop, gulp). That is 100% original and realistic.
- Claude can't hear. Use a Gemini audio-understanding model as an **automatic "listen check"** on every mix (balance, clipping, voice clarity, SFX timing, naturalness score), then the owner listens once. This is analysis only; Gemini creates nothing.

### 2.6 Editing and pacing
- **Good:** a new visual event every ≤1.5 s, and something moving every frame.
- **Missing:**
  - a re-hook (new question or reveal) every 5–7 s;
  - camera language (push-ins, whip-pans, match cuts);
  - a twist at about 60%;
  - an emotional beat (the character wins, fails or gets surprised).

---

## 3. Competitor research

### 3.1 Channels (last 50 uploads each, YouTube Data API) [DATA]

| Channel | Subs | Uploads/week | Median length | Median views | Look |
|---|---|---|---|---|---|
| Zack D. Films | 30.0M | **35** | 35 s (p25–p75: 31–40) | 4.68M | realistic 3D CGI, mini-stories of a person or animal, small captions; **empty descriptions, no tags** |
| FactoHolic | 23.7M | 2.1 | 72 s | 25.3M | host + cutaways |
| Facts Dastan | 9.72M | **1.9** | **26 s** | **1.14M** | realistic 3D renders, minimal text |
| Natural Habitat Shorts | 6.29M | 1.1 | 39 s | 3.25M | real wildlife footage |
| Odd Animal Specimens | 5.08M | 0.4 | 65 s | 7.70M | host with real specimens |
| Hoodie Guy | 2.39M | 1.8 | 65 s | 13.9M | animal stories |
| Creative Learning | 1.26M | 3.0 | 24 s | 49k | realistic 3D body interior |
| BeHealthy | 184k | 7.1 | 31 s | 10k | health tips |
| Terraon | 195k | 9.0 | 10 s | 4.4k | short clips |
| USAIQ | 91.5k | 5.5 | 34 s | 9k | facts |
| Polybrained | 4.9k | 10.9 | 38 s | 6.6k | science explainers |

Health Manager (2D cartoon organs with faces) had 32.8M and 25.0M views on two 38–42 s Shorts. **2D works in this niche.**

**Takeaways** [DATA]
- **Length:** 25–35 s is the sweet spot for animated explainers.
- **Volume:** high frequency without quality gives tiny medians. Studio-scale Zack is the exception, not a model we can match.
- **Every top title** has 1–2 emoji and a plain searchable phrase ("How Frogs Swallow With Their Eyes 👀" 40.5M, "How Pelicans Really Eat Fish 😳" 13.8M, "How An Anteater's Tongue Works 🤔" 58.8M).

### 3.2 What their frames show (thumbnails + auto-frames, 30+ top videos)
- **Frame 0 is mid-action and extremely close.** For example: inside a whale's mouth, a tooth falling into stomach acid, a frog mid-gulp. The subject fills 70–90% of the frame.
- **There is almost never a big title card.** At most a 1–3-word label ("NOT", "IT'S", "YOU": Health Manager's 1-word punch captions).
- **Captions are on** at the lower-middle (about y 1100–1400), small-to-medium size, 1–3 words at a time.
- **Every scene is inside or close-up:** X-ray, cross-section, inside the body or mouth. This matches our "gulp" idea perfectly.
- **There's usually a character with a problem.** Someone swallowed something, a dog can't walk, a frog must swallow.
- **Bright, clean single backgrounds** (Facts Dastan) or dramatic dark ones (Zack). Either way, one subject and no clutter.

### 3.3 Metadata of 348 niche videos with ≥1M views [DATA]
- **Category:** Entertainment 35%, Travel 21% (all Zack D. Films), Science & Tech 15%, Education 11%, People & Blogs 8%, Film & Animation 5%.
  - Each big channel uses **one category for everything**.
  - Category is a weak lever. Consistency is what they share.
- **Hashtags:** median **1** per video; 146 of 348 have none.
  - Most frequent: #shorts (136), #facts (92), #animals, #nature, #wildlife, #humanbody, #science, #animation, #3danimation, #animalfacts, #didyouknow, #sciencefacts.
- **Tags:** 174 of 348 have none. Descriptions: 126 of 348 are empty.
- **Conclusion:** metadata is hygiene, not the engine. Do it well (search is 7–12% of our views), but don't expect it to fix reach.

### 3.4 Us vs them

| | Gulp Lab now | Leaders | Change |
|---|---|---|---|
| Length | 38–47 s | 25–35 s | **25–35 s** (script 65–95 words) |
| Frame 0 | static title card + subject | mid-action close-up, little text | **motion from frame 0; ≤5 words of hook text** |
| Structure | fixed Step 1/2/3 | mini-story: character + problem + twist | **8 rotating story formats** |
| Captions | removed | on | **punch captions on** |
| Voice | uniform TTS | expressive VO | **directed Gemini TTS** |
| Look | flat 2D, then AI images | realistic 3D or rich 2D | **premium 2D (lighting, depth, texture), never AI images** |
| Identity | 3 styles in 25 days | one look, one promise | **one look + one signature device (GULP-CAM)** |
| Cadence | ~4/week, mixed quality | 1–2/week high quality (non-studio) | **3/week, quality bar first** |

### 3.5 Style verdict: why premium 2D and not AI or 3D
- **AI images:** our own data shows the worst stayed proxy. They're against the channel rules, carry disclosure and "inauthentic content" risk, and offer zero differentiation.
- **Realistic 3D (Zack, Facts Dastan):** not feasible here with good quality. No GPU, 4 CPUs, and no sculpted asset library. It would also be a copy of their look.
- **Premium 2D, code-drawn:**
  - Health Manager proves 2D at 25–33M views in our exact niche (stomach/body cartoons).
  - It is 100% original, safe to monetize, and cheap per frame.
  - Our advantage is the **GULP-CAM**: an X-ray/cut-away camera that follows the swallowed thing. No leader owns that device.
- **Optional experiment** after 4 weeks, only if 2D plateaus: one Blender-scripted "clay-toy 3D" episode rendered on Kaggle's free GPU.

---

## 4. Content quality standards (summary; full rules in `audit/CLAUDE_v2.md`)
1. **Originality:** every pixel drawn by our code, every sound composed or synthesised by our code (or owner-recorded), narration by TTS. No AI images or video, no stock, no downloads.
2. **Every episode meaningfully different:**
   - Pick one of 8 formats, never the same one twice in a row, and use each at most twice in 10 episodes.
   - Each episode gets at least one **new** character or prop and one **new** signature sound.
3. **Natural voice:** Gemini TTS with per-line delivery notes. 160–185 words per minute. Pause before reveals. No "Did you know", "Let's find out" or "In this video".
4. **Real-sounding audio:** SoundFont-rendered original score, layered SFX, signature 3-note "GULP" sting at the payoff, the Gemini listen check, and the owner listens once.
5. **Smooth animation:**
   - easing on everything, squash and stretch, secondary motion, eye saccades and blinks;
   - motion blur on fast moves, depth-of-field blur on backgrounds, 3 parallax layers;
   - camera push-ins and whip-pans.
6. **Accuracy:** two reputable sources per claim (keep the old rule). Cut anything uncertain.

## 5. Retention playbook
- **0.0 s:** frame 0 is the most "impossible" moment, already moving. The subject fills 60–80% of the frame. At most 5 words of hook text in the top third, gone by 2.5 s.
- **0.0–1.5 s:** the first spoken line is ≤9 words and states the impossible thing plus an open question ("This frog is about to swallow… with its eyeballs.").
- **Every 5–7 s:** a re-hook: a new question, a reveal, a number slam or a camera cut into a new space (GULP-CAM).
- **About 60%:** a twist ("But here's the weird part…", used no more than once every 3 episodes; vary the wording).
- **Payoff:** the satisfying moment. The gulp lands with the signature sting, then a quick payoff number or label.
- **Loop:** the last line flows into line 1 and the last frame equals frame 0 (keep the numeric check).
- **Decision rule after 48 h:**
  - stayed proxy < 0.50 → the hook failed; change the frame-0 approach next time;
  - relative retention < 0.35 in the middle → pacing failed; add re-hooks.

---

## 6. Compliance (YouTube policy, read 8 Dec 2026)

**Altered or synthetic content** [OFFICIAL, support.google.com/youtube/answer/14328491]
- **Disclosure is required** when content:
  - makes a real person appear to say or do something they didn't;
  - alters footage of a real event or place;
  - *"generates a realistic scene that didn't actually occur"*;
  - creates music that is the main focus of the video.
- **Not required for:**
  - clearly unrealistic content or animation (e.g. *"AI-generated or altered animation … in a fully animated video"*);
  - AI used for script, outline, thumbnail, title or infographic, and caption creation;
  - cloning your own voice.
  - Generic TTS narration that imitates no real person is **not listed** in either list.
- YouTube **may auto-apply the label** (C2PA metadata, its own tools, or its internal detection).
- *"Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money."*
- Creators who consistently don't disclose may get a manual label, content removal or YPP suspension.

**Settings per video** (owner: confirm which ones used AI image tools)

| Video | Recommended "Altered content" |
|---|---|
| Gum, Watermelon, Black hole, Whale, Snake (code-drawn 2D) | **No** |
| Mint (photoreal AI kitchen background) | **Yes** |
| Popcorn (photoreal AI) | **Yes** |
| Brain at 3 AM (photoreal lab mice) | **Yes** |
| Vinegar egg (AI 3D) | **Yes** |
| Cardiac arrest long video + both cardiac Shorts (realistic-looking person collapsing on a platform) | **Yes** |
| Scheduled spicy + pineapple (if ever published) | **Yes** |
| All future v2 episodes (code-drawn animation + TTS) | **No** |

Rationale: disclosing has no reach or monetization cost according to YouTube, and not disclosing risks penalties.

**Monetization: "inauthentic content"** [OFFICIAL, answer/1311392]
- The policy was renamed from "repetitious content" on 15 Jul 2025. The page heading reads "Generic or Repetitive Content".
- **Not allowed:**
  - *"AI-generated content made with generic or unoriginal templates giving the impression of mass production"*;
  - *"image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"*.
- **Allowed:** the *"same intro and outro … but the bulk of your content is different"*.
- **Our mitigation:**
  - 8 rotating formats;
  - new characters each episode;
  - real narrative and educational value;
  - two-source facts;
  - no AI visuals;
  - avoid on-screen "series template" clutter.

**YPP thresholds** [OFFICIAL, answer/72851]
- 1,000 subscribers **and** either 4,000 public watch hours in 12 months **or** 10M qualified public Shorts views in 90 days.
- Every channel is reviewed.
- New YPP terms take effect 1 Feb 2027 (accept by 31 Jan 2027 once in YPP).
- We're at 22 subscribers. Monetization is a 2027 goal; originality now protects that review.

**Auto-dubbing** [OFFICIAL, answer/15569972]
- Requires speech; speech that is "too fast" or copyrighted content makes a video ineligible.
- The page **doesn't mention Shorts**.
- **Owner:** check YouTube Studio > Languages on a Short to see whether any dub was published. Until that is proven, captions stay on.

**Made for kids:** keep **No**. The real audience is 77% adults.
- Avoid kid-targeting signals: the channel keyword "science for kids", hashtags like #kids or #learnforkids, nursery-style music, a baby-talk voice. These could push YouTube to classify the channel as made for kids, which would switch off comments and notifications.

**Other policies**
- Health topics must match public-health consensus and give no individual advice.
- [HYPOTHESIS] Avoid more medical-emergency topics: off-brand and higher-scrutiny.
- No brands or logos. No known characters.

---

## 7. Growth strategy

| Lever | Recommendation | Basis |
|---|---|---|
| **Frequency** | **3 Shorts/week** (Tue/Thu/Sat). Never publish below the quality bar; slip a date instead. | [DATA] low-volume high-quality leaders beat high-volume small channels; Claude usage limits; inauthentic-content risk |
| **Time** | **14:00 UTC** (9:00 ET, 14:00 UK, 19:00 PKT, 19:30 IST, 22:00 PHT) | [DATA] our audience countries; leaders cluster 12–16 UTC; current slots are 14:15/14:30. [HYPOTHESIS] For Shorts, time is a minor lever: the test runs over 1–3 days. |
| **Length** | 25–35 s, hard maximum 40 s | [DATA] leader medians 26–35 s |
| **Formats** | 8 rotating: slow-mo replay · GULP-CAM POV journey · heist/mission · countdown/counter · versus · transformation · mystery reveal · myth trial | originality + retention |
| **Topics** | "Something gets gulped and we show how": animals 60%, your body 30%, plants/nature 10%. No more space or medical-emergency topics for now. | [DATA] animal topics are 3 of our top 4 and dominate niche demand |
| **Titles** | ≤50 characters, 1 emoji, the plain phrase people search ("How a Pelican Swallows a Whole Fish 😳"). Curiosity words allowed, but keep the searchable noun. | [DATA] search 7–12%; every top title has an emoji |
| **Description** | Line 1 = the keyword question. 2 sentences. Sources. **6–8 researched hashtags** (#shorts + topic + niche). Never more than 15 hashtags. | [OFFICIAL] >60 hashtags = all ignored; owner request ≥6 |
| **Tags** | 8–12: main keyword, 2–3 variants, 1 misspelling, topic and niche | [DATA] half of the 1M+ videos have none: low effort, low weight |
| **Category** | **Entertainment (24)** on every video | [DATA] most common among 1M+ niche videos; Facts Dastan uses it; consistency |
| **Thumbnail** | Still make one (used in search and the channel page): huge subject, red ring, 2–4 words | Shorts feed shows frame 0, not the thumbnail |
| **Playlists** | "Animals That Gulp 🐾" and "Inside Your Body 🫁"; link each Short's related video to the long video once it exists | binge path |
| **Engagement** | Pinned question comment. The owner replies to comments in the first hours. | [HYPOTHESIS] early engagement helps the test batch |
| **Long-form** | Only 1 in these 30 days: a ~5-min "Deep Dive" with chapters from the month's animal episodes plus new segments (Sun 3 Jan). Its derived Short goes public **after** it (Tue 5 Jan). | [DATA] the long video got 8 views; Shorts are 99% of views. The owner's rule (long first, then its Shorts) is respected. |
| **Scheduled videos** | Hold both AI videos (set private); remake spicy and pineapple in v2 next month | they conflict with the new identity; [DATA] the AI style had the worst stayed proxy |

Full 30-day schedule: `audit/CALENDAR_30_DAYS.md`. Exact metadata fixes: `audit/METADATA_FIXES.md`.

---

## 8. Topic review (the planned list), with YouTube demand data
Demand = views of the top Shorts for that topic since June 2024 [DATA].

| Planned topic | Top-video demand | Verdict |
|---|---|---|
| 1. How a Pelican Swallows a Whole Fish 😳 | 13.8M · 6.0M | **Keep** (high demand, perfect gulp fit) |
| 2. Why Owls Cough Up Their Food 🦉 | 0.7M · 0.7M | Keep, low ceiling. Retitle "This Bird Throws Up Its Bones 🦉" |
| 3. How a Frog Uses Its Eyes to Swallow 🐸 | **40.5M** · 2.3M | **Keep**, but with our own angle and title (a 40.5M Facts Dastan video uses the near-identical title) |
| 4. How a Starfish Eats With Its Stomach Outside 😨 | 9.9M · 7.0M | **Keep** (heist format) |
| 5. Why Flamingos Eat Upside Down 🦩 | 63k | **Change the angle:** "Flamingos Aren't Born Pink 🦩" (pink-from-food: 4.7M; hot-spring drinking: 28M) |
| 6. What Happens If You Swallow Seawater? 🌊 | 57M · 28M · 15M | **Keep**; use the search word "drink" |
| 7. How a Venus Flytrap Eats a Fly 🪰 | 66M · 44M · 38M | **Keep**: "This Plant Can Count to Five 🪰" |
| 8. Why Your Stomach Doesn't Digest Itself 🤯 | 0.29M (but 2D stomach Shorts get 25–33M) | Reserve for next month with a stronger angle |
| 9. What Happens to a Sip of Water Inside You? 💧 | **158M** · 17M | **Keep**: "Where Does Water Go After You Drink It? 💧" |
| 10. How a Sinkhole Swallows a Road 🕳️ | 0.19M (the top result is a copyrighted cartoon clip) | **Drop**: low demand, off-niche |

**New topics** (demand-tested today)

| Topic | Top-video demand |
|---|---|
| How an Anteater Eats 30,000 Ants a Day 🐜 | 58.8M · 24.1M |
| Why Food Goes Down the Wrong Pipe 😵 | 23.0M · 6.0M |
| This Fish Swallows Fish Bigger Than Itself 😱 (black swallower) | 3.0M · 1.7M; a perfect channel-name fit |
| This Snake's Heart Grows After a Big Meal 🐍 | python topics 23M · 14M · 9M |
| How a Pitcher Plant Drowns Bugs 🪲 (reserve) | carnivorous plants 137M · 60M |
| Why Cows Chew Their Food Twice 🐄 (reserve) | 2.0M |
| Remakes next month | spicy food (3.1M), pineapple (4.0M) |

---

## 9. Environment and Claude Code: what we have and how to use it

**Machine** [DATA]
- Cloud container: 4 CPU, 15 GB RAM, **no GPU**, Python 3.13, ffmpeg, about 60 GB free disk.
- Unrestricted network. No setup script (dependencies are reinstalled every session).

**Credentials available** (names only)

| Credential | Use |
|---|---|
| `YT_CLIENT_ID/SECRET/REFRESH_TOKEN_Gulp` | Scopes: youtube.readonly, yt-analytics.readonly, yt-analytics-monetary.readonly, youtube.force-ssl. Enough for analytics, editing metadata, privacy/schedule, `containsSyntheticMedia`, playlists and captions download. **Uploads via API** from an unverified Google Cloud project are locked to private. |
| `GEMINI_API_KEY_2` | TTS (allowed) and audio understanding for listen checks. **Do not use** its image, video or music (Lyria) models: AI music needs disclosure, and AI visuals break our rules. |
| `HF_TOKEN` | open models (whisper) |
| `KAGGLE_API_TOKEN(_2)` | Free GPU notebooks: the optional 3D experiment, heavy jobs |
| `PIXABAY_API_KEY` | Stock media. **Don't use** (rules + Content ID risk). |
| `ZHIPU_API_KEY`, `AWS_*` | Not needed |
| `modal_token_id` | Unusable: no `modal_token_secret` |

**Claude Code features to use**
- **Root `CLAUDE.md` in the repo:** auto-loaded every session, no re-uploads. Keep it ≤200 lines; details live in `studio/docs/`.
- **A project skill** `.claude/skills/new-episode/SKILL.md`: the episode pipeline as a checklist, so every session follows identical steps with fewer tokens.
- **Environment setup script** (`update_environment`): apt `libegl1 libgl1 fluidsynth` + `pip install -r requirements.txt` + model download. Saves roughly 5–10 tool calls per session.
- **Background renders** (`run_in_background`): wait for one completion notice, never poll.
- **SendUserFile:** deliver the MP4, thumbnail and upload package straight to the owner's phone.
- **A weekly scheduled task** (optional): a fresh session runs `tools/yt_report.py` and appends to `studio/ANALYTICS.md`.
- **One session per episode:** a fresh context is cheaper than a long one, because every turn re-sends the whole conversation. State lives in git.

**Owner actions outside Claude**
1. Google Cloud Console → OAuth consent screen → publishing status **"In production"**. In "Testing", refresh tokens expire after 7 days.
2. YouTube Studio → Languages: check whether Shorts receive auto-dubs.
3. Listen once to each final MP4.

## 10. Saving usage without losing quality (for every production session)
1. **Never lose the kit again:** commit and push after every milestone (engine, each character, each episode).
2. **One episode per session.** Start each session with "make the next episode in CALENDAR_30_DAYS.md".
3. **Setup script in the environment** instead of manual installs.
4. **A one-command build:** `python build.py <ep> all` runs tts → align → timeline → audio → render → mux → sheet and prints a ≤15-line summary.
5. **Small images for checks:** contact sheets of 6–8 frames at 270×480 in one PNG, never single full-size stills. Images cost tokens by pixel count.
6. **Read code with `grep` and `sed -n`**, not whole files. Keep tool output short (`| tail -5`).
7. **Reuse:** characters and backgrounds go in a library (`engine/chars.py`, `engine/props.py`), and episode scene code stays thin.
8. **Gemini for listening, web search for facts:** never guess about audio.
9. **No subagents for routine work.** Batch independent tool calls in one message.
10. **Short replies to the owner:** paths, what to check, nothing else.

---

## Sources
**Official YouTube pages** (read 8 Dec 2026)
- [Disclosing altered or synthetic content](https://support.google.com/youtube/answer/14328491)
- [Channel monetization policies](https://support.google.com/youtube/answer/1311392)
- [YPP overview and eligibility](https://support.google.com/youtube/answer/72851)
- [Automatic dubbing](https://support.google.com/youtube/answer/15569972)
- [Hashtags](https://support.google.com/youtube/answer/6390658)
- [YouTube auto-dubbing, explained](https://blog.youtube/creator-and-artist-stories/youtube-auto-dubbing-explained/)

**Third-party summaries** (used only for context; official text takes priority)
- [minimatters.com](https://minimatters.com/youtube-altered-or-synthetic-content-disclosure/)
- [kompozy.io](https://kompozy.io/guides/youtube-ai-content-policy)

**Competitor data:** YouTube Data API v3 (`search.list` by view count since 1 Jun 2024, `channels.list`, `playlistItems.list`, `videos.list`), pulled 8 Dec 2026.

# YouTube compliance checklist (owner, 21 Dec 2026: strictly follow)
Adapted from **YT-Channel-Saver** by generalizingai (MIT licence): https://github.com/generalizingai/YT-Channel-Saver. It is not affiliated with YouTube. YouTube's own policy pages win: re-read the inauthentic-content, altered/synthetic-content and copyright pages monthly.

## Pre-upload (every video, before QA sign-off)
1. **Original:** our own research, angle and wording. Never a pasted or reworded summary. Transcripts of other channels are for study only.
2. **Different from the last 3 videos in topic AND structure:** the §6b uniqueness card, never the same template with new nouns.
3. **Adds something a search can't:** our own explanation, comparison or example (GULP-CAM, twist).
4. **All visuals and audio are ours** (code-drawn, MIDI, synthesised SFX). No stock, no reused clips, no long static or looping visual under narration.
5. **Would still be worth watching with a human narrator** instead of the TTS voice.
6. **Every number and claim** is in SOURCES.md with 2 sources. Sources go in the description. Uncertain claims are worded as such ("maybe", "scientists think"). No invented quotes, experts or stories.
7. **Altered/synthetic content:** set it to Yes if anything could be mistaken for real (photoreal scenes or voices, real people). Code-drawn cartoons + a non-human-impersonating TTS narrator = No. Never try to make AI content undetectable or hide how a video was made.
8. **Description states how the video was made:** "All animation and music are drawn and composed by code; narration is a synthetic voice."
9. **One consistent narrator voice:** Kokoro `af_heart` from 16 Dec (an open-source model we hold, so it can't be deleted). Keep it unless the owner says otherwise.
10. **Listen to the whole mix once.** Every on-screen word is spelled right. −14 LUFS.
11. **Title and thumbnail deliver exactly what the video shows.** No clickbait the video doesn't pay off. No copyrighted characters, logos or real people.
12. **Health/body topics** are framed as information. The description says "General science only, not medical advice."
13. **Description written for this video** (no copy-paste block). Made for kids = No, set truthfully.
14. **Keep the project files in git** (script, sources, voice log, code), so we can show how each video was made.

## Monthly channel hygiene (manager, 1st of the month)
- The owner checks Studio > Content for copyright claims, notices or limited-ads labels. The API can't read these, so ask the owner.
- Look at the 5 newest videos side by side: they must feel distinct.
- Re-read YouTube's current policies (inauthentic content, altered/synthetic content, copyright) and update this file.

## If a video is removed or struck
Read the notice and fix the stated reason. There is one appeal: keep it short, factual and truthful. Never re-upload the removed video or open new accounts.

## Audit 21 Dec 2026 (YouTube API, all 30 uploads)
- **Made for kids:** No on all 30. ✔
- **Sources in the description:** all v2 videos (EP06–EP20, LONG) ✔.
- **Altered content:** set to **Yes** on the 3 photoreal AI-image videos found in the 9 Dec review: 3 AM brain `73OkpM3HUfo`, popcorn `i1Fr4-XM-Og`, vinegar egg `GRbyz_GU0RQ`. They had no disclosure. Snapshots: research/snapshots/2026-12-21_*.json.
- **Transparency line** added to 14 v2 descriptions (EP07–EP20; LONG already had it). EP06 is left alone (owner rule).
- **"Not medical advice"** added to the body episodes that lacked it: EP10 seawater, EP11 water, EP13 wrong pipe. EP19 already had it.
- **Voice consistency:** EP06–EP16 and EP18 use Gemini Laomedeia; EP17, LONG, EP19 and EP20 use Kokoro af_heart. Kokoro only from now on.

### Open items: owner's call
- **Owner's 2 AI videos** (spicy/water `SckyD6d9Y8U`, pineapple `6e2CrzrDnb4`): altered content = No by owner decision. If any scene looks photoreal, YouTube requires Yes.
- **3 cardiac AI videos** (`IJK6iFOkOn0`, `J1Dr8hPKiVE`, `BPCb3Zw9MpM`) and 4 old AI/kit videos (watermelon, gum, mint, vinegar egg) have no sources in their descriptions. For health topics this is the biggest remaining risk: add 2 verified sources + "not medical advice", or make them private.

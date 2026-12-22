## 00000. Manager change, 21 Dec 2026 06:15 UTC (READ FIRST)
**Manager: `session_01BQj2DfKXBm6L9qE1mGMmYF`** (env `env_01VJYzgU2cUfUDjb9YXstYJZ`: no YT/Gemini credentials; child sessions that touch YouTube must run in `env_01JMrLmzfU5y4NA1eNyv1XwU`).
- Sources job `session_01BQj2DfWaSgG2waV1mFzWyN` **failed 2 min in on the 5-hour usage limit** (01:10 UTC) at 161k tokens. It only read the 7 descriptions and fetched source pages: no YouTube writes, no commits, no branch pushed. **Archived** 06:12; job NOT done.
- Plan: one wake-up 11:10 UTC (after EconFable's 11:03 check). If fewer than 2 production sessions are busy across all channels, start a FRESH Sonnet session in env_01JMr… to redo the sources job (snapshot first, snippet-only edits, report file research/compliance/2026-12-21_old_video_sources.md). Then the lighting test (step 2 below) if capacity allows.
- **11:10 UTC check:** cap full (EconFable EF002 + SA02 sessions started 11:03, both working). Nothing started for Gulp Lab; sources job + lighting test still pending. Next chance: a later block once a slot is free (owner decides, or tomorrow 11:00).
- **22 Dec 11:00 UTC:** owner said "start when free". Sources job v2 started: `session_01BQj2De1wUxukq3ubE58V5S` (Sonnet, env_01JMr…, branch claude/old-sources). It reports to the manager; then review the report + spot-check, archive, pass NOT-SUPPORTED claims to the owner.

## 0000. HANDOVER, 21 Dec 2026 ~06:15 UTC (READ FIRST; manager session_01BQj2DbzYagR8e8vk51wdep stopped near its context limit)
- **Branches:** work on `main` (owner-approved). The old manager branch is `claude/focused-ritchie-akppkh`. Rules are in CLAUDE.md (§0b, §15 usage rules, §4 lighting), plus docs/YT_COMPLIANCE.md and docs/STATUS.md.
- **Calendar (all scheduled + API-verified, private + publishAt 14:00 UTC):**

| Slot | Ep | Id |
|---|---|---|
| 22 Dec | EP10 | MMgH1kxG658 |
| 24 Dec | EP11 | 1p1pxueeqqQ |
| 26 Dec | EP12 | wgwKbDh4QrE |
| 29 Dec | EP13 | TvZb4hiG62I |
| 31 Dec | EP14 | XxKCRUPqBK4 |
| 2 Jan | EP15 | 2j9etGkyZTI |
| 3 Jan | LONG | 8tOt1IdaEuQ |
| 5 Jan | EP16 | VL2Bi-QUjKc |
| 7 Jan | EP17 | vZUxPt0HEKw |
| 9 Jan | EP18 | fHwbKxr7fQ0 |
| 12 Jan | EP19 | IA63RwiDJ0E |
| 14 Jan | EP20 | er2T9uTUtb0 |

  EP06–EP09 are public.
- **Open job:** `session_01BQj2DfWaSgG2waV1mFzWyN` (Sonnet) is adding 2 reputable sources (+ "not medical advice"; on the 3 cardiac videos also "call your local emergency number") to 7 old public videos: IJK6iFOkOn0, J1Dr8hPKiVE, BPCb3Zw9MpM, V8LbLF0wikY, nn8fi_5P-1A, jHs-0TClrZg, GRbyz_GU0RQ. It reports to the old manager id. **Check:** research/compliance/2026-12-21_old_video_sources.md and the descriptions via the API. Spot-check that the sources really support the claims, pass any "claim not supported" items to the owner, then archive the session.
- **Done 17–21 Dec:**
  - EP19/EP20 voiced (Kokoro af_heart) + scheduled.
  - Thumbnail/title experiment on all 14 scheduled videos (research/thumbnails/EXPERIMENT.md).
  - CLAUDE.md shrunk.
  - YouTube compliance audit (docs/YT_COMPLIANCE.md): altered content = Yes on 3 photoreal AI videos; transparency line + not-medical-advice added.
  - Tool evaluation (docs/TOOLS_EVAL_2026-12-21.md).
- **Owner's open calls:** whether the owner's 2 AI videos (SckyD6d9Y8U, 6e2CrzrDnb4) need altered content = Yes (only if any scene looks photoreal).
- **Next steps:**
  1. Finish the sources job above.
  2. In the 11:00–16:00 UTC block only: test the explainer-video lighting recipe on ONE GULP-CAM shot + one character sheet (before/after contact sheet). Don't touch scheduled videos. Characters need a visible upgrade (owner unhappy).
  3. Then look at cinetic (MIT, skia-python) motion/type code for labels/transitions.
  4. Hold on EP21+ until the owner says resume.
  5. Analytics: compare thumbnail formats at each video's 7-day mark (§12) and write the winners into CLAUDE.md §10.11.
  6. Monthly hygiene per docs/YT_COMPLIANCE.md.

## 000. Manager change, 17 Dec 2026 05:40 UTC (READ FIRST)
**New manager: `session_01BQj2DbzYagR8e8vk51wdep`** (this account; the `session_01Ws…` sessions and their wake-ups are on another account and not visible here, so the 07:20/07:25 EP19/EP20 wake-ups may still fire: child sessions check the channel before uploading).
- 17 Dec 07:30: **Thumbnail/title experiment applied to all 14 scheduled videos** (owner request; each a different format from research/thumbnails/100_formats_reference.webp; manager reviewed every sheet, fixes on EP08/09/11/13/14/15/18). Log: research/thumbnails/EXPERIMENT.md, TITLE_RESEARCH.md. **Next:** at each video's 7-day stats, compare views / CTR / stayed by format and write the winners into CLAUDE.md §10 step 11. vidIQ + TubeLab balances are 0.
- 17 Dec 06:12: **EP19 scheduled `IA63RwiDJ0E`** (12 Jan, listen 8/9/9/9/10, 25.8 s, Kokoro @0.85; manager reviewed sheet + strips; session archived). Follow-ups: comment 12 Jan, stats 14/19 Jan. **All started episodes are now scheduled; hold on EP21+ until the owner says resume.** Old-account wake-ups for EP19/EP20 (07:20/07:25) may still fire: check uploads for duplicates.
- 17 Dec 05:58: **EP20 scheduled `er2T9uTUtb0`** (14 Jan, listen 8/10/9/10/10, 25.8 s; manager reviewed sheet + sources; session archived). Follow-ups: comment 14 Jan, stats 16/21 Jan. EP19 → `session_01BQj2DcWk3CvsT9T91uL3ej` (re-taking slower: first build ran 23.6 s). Earlier: EP19 → `session_01BQj2DcWk3CvsT9T91uL3ej`, EP20 → `session_01BQj2DdSbXnMd4gmiSefUP8` (Sonnet, small checklist prompts, Kokoro af_heart takes via `GULP_VOICE=kokoro:af_heart`, listen judge keys _3/_4). They report to the manager; the manager reviews the contact sheet and scores, then archives.
- Owner 17 Dec: save usage but never compromise quality or accuracy. Plan: research/2026-12-17_growth-and-usage-plan.md.

## 00. Manager change, 15 Dec 2026 10:05 UTC (READ FIRST)

The old manager `session_01Ws6tBp33QZczDKgap5LGzH` is archived; the owner asked for a new production-control session. **New manager: `session_01Ws6tBpMp17Ji3sQoJKMPuq`.** Old daily task `trig_01BmB4FRp4jrd5pvXBqQYGyH` disabled. The new manager owns the daily task (14:12 UTC) and all coordination.

**Manager tasks (created 15 Dec 10:03 UTC, bound to the new manager unless noted):** daily run `trig_01JiYEEUiz5SwcsohzMDFQXt` (cron 12 14 * * *: comments, 48 h/7 d stats, session checks, archive, §0/HANDOVER, push, 3-line report). One-shot voice resumes: LONG `trig_01KA3un9gERrtcQUukuhiSAZ` 15 Dec 15:10 (_4), EP17 `trig_012fDJmb9mxH2o7WrEwCje6K` 15:12 (_3), EP18 `trig_01XQDDCehxc55vZx4oTYRY6E` 20:15 (_2), EP19 `trig_01WAQkS7vkeuinx5NTnuxCSN` 20:17 (_3), each cap 5. EP13 (_2) and EP15 (_4) resumed by message at 10:03. EP20 moved its voice wake-up to 16 Dec 13:30 UTC (`trig_01KwrXhWh1RAGsbnixq7frph`, _4, cap 5); everything else built and linted.

**16 Dec 07:20, OWNER: voice naturalness ≥8 passes (all scores ≥8, aim higher); Kokoro/commercial-licence open-source TTS allowed. All 6 open sessions told; EP15 SCHEDULED `2j9etGkyZTI` 2 Jan (listen 8/9/8/9/9, no new TTS), verified, session ARCHIVED 07:30. Key _4 freed today, so EP20 voice moved to 16 Dec 08:30 (_4, cap 5; LONG 13:20 takes the other 5). EP18: v2 take re-listened at nat 6 then 7 (judge flags line-1 pitch); L1 reworded, retake 08:20 (_2, cap 5).**

**17 Dec 02:06:** LONG, EP18, EP19, EP20 all hit the Claude 5-h limit at 18:43 on 16 Dec (nothing new uploaded). Resumed LONG + EP18 by message now (Kokoro af_heart); EP19 07:20 UTC (`trig_011AyAZWpGgftGfJxqFm6nUe`) and EP20 07:25 UTC (`trig_01RejEm8oKHvSsy3SqM5Cmhh`). No session complete to archive.

**16 Dec 18:50:** OWNER: Kokoro af_heart is the default voice now (Gemini Laomedeia alternative), CLAUDE.md updated, EP18/EP19/EP20/LONG told. EP17 scheduled `vZUxPt0HEKw` 7 Jan 14:00 (verified: private, 27 s, 5 hashtags; Kokoro af_heart), session ARCHIVED. Follow-ups (daily task): comment 7 Jan "Would you dissect an owl pellet? 🔍🦉", stats 9 Jan / 14 Jan.

**15 Dec 20:20:** EP17 got 429 on key _3 at 20:17 (quota already spent today); retry 16 Dec 18:30 (_3, cap 5, its own send_later); EP19 moved to 16 Dec 18:35 (_3, cap 5). EP15 not passed: final mix naturalness 8 then 7; spoken "Gulp!" removed, pace eased (75 words); retake 16 Dec 08:15 (_4, cap 5; EP20 takes the other 5 at 13:30). If 16 Dec fails: slip past 2 Jan or owner narration (studio/assets/voice/owner/ep015.wav). LONG running since 20:15 (_4). EP18: 16 Dec 01:20 takes reached naturalness 8 (<9), not uploaded; retake 16 Dec 08:20 (_2, cap 5), slot 9 Jan holds. LONG: ch2,3,5 passed 15 Dec; ch4, ch6 retakes + ch7 on 16 Dec 13:20 (_4, cap 5); 3 Jan holds. EP20 moved to 17 Dec 13:30 (_4) because _4 is full on 16 Dec (EP15 + LONG). Gemini free quotas reset 08:00 UTC.

**15 Dec 15:10, OWNER: no new Gulp Lab video until the owner says resume; only finish EP15, LONG, EP17–EP20; archive each when scheduled + verified.** EP13 scheduled `TvZb4hiG62I` 29 Dec (verified, hashtags 5), session ARCHIVED 15:05. Follow-ups (daily task): comment 29 Dec from out/ep013_wrongpipe_upload.md, stats 31 Dec / 5 Jan. Old APflDNeAza8 still sits as a private item in the Inside Your Body playlist (owner: leave it).

**15 Dec 15:05 update:** EP13/EP15 hit the Claude 5-h limit at 10:24 (EP13 voice take 2 PASSED, naturalness 9; render/QA pending); both resumed 15:01. LONG/EP17 moved to 20:15/20:17, EP18/EP19 to 16 Dec 01:20/01:22, EP20 16 Dec 13:30. Research rule is CLAUDE.md §16 (research/ folder); vidIQ 5 credits left until 14 Jan, TubeLab 0 (free tools only).

**Status at 15 Dec 10:05 UTC:**
- **Scheduled and verified:** EP06–EP12, EP14 (see CLAUDE.md §0), **EP16 `VL2Bi-QUjKc` (5 Jan)**. EP06 had 7,538 views on day 2, the channel record.
- **The weekly Claude usage limit stopped everything from 14 Dec ~13:20 UTC until 15 Dec 10:00 UTC (reset).** Every wake-up in that window failed before doing any work: LONG and EP19 (14 Dec 13:20/13:25), EP17 and EP18 (14 Dec 18:30/18:35), EP13 and EP15 (15 Dec 08:15/08:16). **No Gemini TTS was used on 15 Dec, so every key has 10 free today.**
- Waiting for voice (all built; only the voice is missing):

| Ep | Session | Key | Slot | Notes |
|---|---|---|---|---|
| EP13 | `session_01Ws6tBod8iky5qekHnbGncL` | _2 | Tue 29 Dec | script 77 words; owner: re-record and schedule; old `APflDNeAza8` stays private, never delete |
| EP15 | `session_01Ws6tBpuz2GSe2p1PVPvgNY` | _4 | Sat 2 Jan | script 76 words, calm stylist; takes ran 35–38 s |
| LONG | `session_01Ws6tBpXEHpPRK2Ahnu9wB5` | _4 | Sun 3 Jan | ch0–1 voiced (naturalness 9); ch2–7 to go (5 per day) |
| EP17 | `session_01Ws6tBoMth6SrjcbYxfpPFn` | _3 | Thu 7 Jan | owl pellet |
| EP18 | `session_01Ws6tBqhMn9ePM3xPgWGE33` | _2 | Sat 9 Jan | eel escape |
| EP19 | `session_01Ws6tBpmNMjWSxFbocoNxNj` | _3 | Tue 12 Jan | pill journey |
| EP20 | `session_01Ws6tBnjvyGVboWQ2z72juN` | _4 | Thu 14 Jan | whale myth; its own voice wake-up 15 Dec 13:30 |

**Key budget per day:** each key ≤10 TTS requests in total (_2: EP13 + EP18; _3: EP17 + EP19; _4: EP15 + LONG, EP20 later). A dead session's task does not run by itself: send it "resume" with its key and cap.

**Rules for the new manager (lessons):**
1. **The weekly Claude limit is now the hard bottleneck.** Wake no more than 2 sessions per 5-hour window, prioritised by slot date (EP13 → EP15 → LONG → EP17 → EP18 → EP19 → EP20). Don't start new episodes (EP21+) until the built ones are voiced and scheduled. Keep your own turns tiny.
2. Episode sessions message the manager by ID: tell each session the new manager ID in its "resume" message.
3. Owner rules: upload directly on QA pass (naturalness ≥9) without asking; archive a session once its video is scheduled and verified on YouTube; no word-by-word narration captions; copyright-free code-made art and sound only; never the vidIQ/AI video, image or music tools.
4. Daily task (comments at publish +10 min, 48 h / 7 d stats): EP07 comment today 15 Dec; EP06 7-day stats 19 Dec.

---

# Gulp Lab: production manager handover

Written 12 Dec 2026, about 09:30 UTC, by the production manager session (`session_01DDSHnTvCiAxYkxQfCRaZrc`).
A new Claude Code session that takes over coordination should **read this file first**, then `CLAUDE.md` (the full production manual).

---

## 0. Update 12 Dec 2026, 13:15 UTC (new manager `session_01Ws6tBp33QZczDKgap5LGzH`, environment `env_01AuCoL8GRMkXKJPsSv5CPwA`)

The old manager, its episode sessions and its scheduled tasks (§4, §5) are **not visible** from the current account, so they were replaced:
- **EP13** `session_01Ws6tBod8iky5qekHnbGncL`: wakes 13 Dec 08:15 UTC (`trig_01CSDeDHVQTFapS7Ehwi9qCP`), key `_2`, cap 4.
- **EP15** `session_01Ws6tBpuz2GSe2p1PVPvgNY`: wakes 13 Dec 08:15 UTC (`trig_01SCTB8i4gWZWW1Kc2NuFAuC`), key `_4`, cap 5.
- **EP16** `session_01Ws6tBsD6iLrnR3FKpCo7Ca`: moved up to **12 Dec 13:25 UTC** on the unused key `_3`, cap 5 per day (`trig_01Q5ZW7m2bz8G5z74ifT1KPq`); the old 13 Dec task `trig_01Po1ciuNLTXY2An8exZWLSp` is disabled. Key `_4` is now EP15 only.
- **One daily manager task** at 14:12 UTC (`trig_01BmB4FRp4jrd5pvXBqQYGyH`) replaces the 3-hourly check-in and every comment and stats task in §5. It posts the comments and runs the 48 h / 7 d stats that are due that day, and checks the episode sessions.
- 12 Dec 14:12: EP06 is public; its question comment is posted (owner pins it in Studio). The EP16 voice did not pass today: takes ran 41–45 s; script v3 (75 words) retakes 13 Dec 08:20 on key `_3`. EP16 is held until after LONG.
- **Hold lifted 12 Dec 14:35 UTC** (owner: "start the next video when a slot frees"). LONG `session_01Ws6tBpXEHpPRK2Ahnu9wB5` started (key `_4`, 5 per day from 13 Dec 08:30). **EP17 next:** create its session when EP13 or EP15 finishes; key `_2` (after EP13's use, total ≤10 per day).
- 14 Dec 01:22: **EP13 back on (owner: "re-record the voice, then schedule it").** Session unarchived; retake `trig_01F6zwefoLVS23WnWp8YPoNG` 14 Dec 08:16 on key `_2` re-enabled; on pass, new upload for 29 Dec. Old `APflDNeAza8` stays private and is never deleted.
- 13 Dec 16:54: **EP20** `session_01Ws6tBnjvyGVboWQ2z72juN` started (key `_4`, voice 15 Dec 13:30 UTC; every key is full on 14 Dec). EP19 is built; voice 14 Dec 13:25.
- 13 Dec 16:41: **EP19** `session_01Ws6tBpmNMjWSxFbocoNxNj` started (key `_3`, voice 14 Dec 13:25 UTC). EP18 is built and waits for its voice at 18:35.
- 13 Dec 16:45: **EP16 scheduled** `VL2Bi-QUjKc` (Tue 5 Jan 14:00 UTC; naturalness 9; verified); session archived. Follow-ups: comment 5 Jan, stats 7 and 12 Jan. **If LONG slips past 5 Jan, move EP16's publishAt after it.**
- 13 Dec 16:27: **EP18** `session_01Ws6tBqhMn9ePM3xPgWGE33` started (key `_2`, voice 14 Dec 18:35 UTC). EP17 is fully built and waits for its voice at 18:30.
- 13 Dec 16:13: **EP17** `session_01Ws6tBoMth6SrjcbYxfpPFn` started (key `_3`, voice from 14 Dec 18:30 UTC). LONG ch0–1 voice passes (naturalness 9); its 14 Dec voice moved to 13:20 UTC. EP13 and EP15 failed the ≥9 naturalness gate (showy personas); calm-persona retakes on 14 Dec at 08:15/08:16. **Wake-up plan, 14 Dec (UTC):** 08:15 EP13 + EP15; 13:20 LONG (+ EP16 if needed); 18:30 EP17.
- 13 Dec 11:03: all 4 sessions hit the Claude 5-hour limit at their 08:15–08:30 wake-ups; no voice was recorded. EP13 and EP15 resumed at 11:03; EP16 and LONG wake at 16:05 (`trig_014Y6XMktSeU6zSFdqukTDDi`, `trig_012jEZNjaPBGtYMrvxUrq3Us`) in the next 5-hour window. **Lesson:** never wake more than 2 sessions in the same 5-hour window.
- **13 Dec: plan through 31 Jan written:** `audit/CALENDAR_JAN_2027.md` (EP18–EP27, built from channel stats and million-view research). Queue order after EP17: EP18 → EP27, one new session each, no more than 2 busy at once.
- 12 Dec 18:05: LONG hit the 5-hour Claude limit at 14:59 and was resumed after the 18:00 reset. No episode has passed QA yet, so nothing new is scheduled.

---

## 1. What this project is

- **Gulp Lab** (`@gulplab`) is a YouTube Shorts channel built on one idea: *something gets gulped, and we show you how*.
- Every video is made by code in `studio/`, with no stock footage, AI images or downloaded audio:
  - **Picture:** drawn with Skia.
  - **Music:** MIDI rendered through FluidSynth.
  - **Sound effects:** synthesised.
  - **Voice:** Gemini TTS voice `Laomedeia`.
- `CLAUDE.md` is the production manual. It holds the specs, story engine, visual and sound standard, QA checklist (§11), upload package (§13) and every owner decision.
- `audit/CALENDAR_30_DAYS.md` is the 30-day plan, one block per episode.
- `.claude/skills/new-episode/SKILL.md` is the step-by-step checklist an episode session follows.

## 2. How a video is made (summary; details in CLAUDE.md §9–§11)

Each episode gets **its own Claude Code session** (one episode per session), which works in `studio/episodes/epNNN_slug/`:

1. Fact-check and write `SOURCES.md`, with two reputable sources per claim.
2. Write `script.py`:
   - 65–95 words; around 80 is safer for length.
   - A persona, scene and director's notes, plus a `UNIQUE` card that differs from the previous episode in every field.
3. Build new characters and props in `engine/chars.py` and `engine/props.py`, look at a test sheet (`tools/charsheet_epNNN.py`), then write the scenes, music, sound effects and cues.
4. Record the voice:
   - Run `GULP_KEY=<assigned key> python studio/build.py <ep> takes 4`, or `tools/takes_capped.py <ep> 4 --cap 5` to hard-cap the number of requests.
   - Each take is checked by Whisper and scored by a Gemini judge, and the best take wins.
5. Run the remaining steps in order:
   - `timeline`
   - contact sheet
   - `audio --report` (voice 12–14 dB over the music)
   - `listen` (every score ≥8)
   - `render`, then `mux`
   - loop check, `thumb`, `lint`
   - `tools/qa.py`
6. **On QA PASS**, upload with `tools/yt_upload.py`:
   - private + `publishAt` at the calendar slot (14:00 UTC), with the right playlist;
   - read it back to verify;
   - write `studio/out/<ep>_youtube.json`.
7. Update CLAUDE.md §0 and `studio/TOPICS.md`, push to `main`, and message the manager with the video ID and QA result.
8. The **manager** then moves the episode's follow-up tasks into its own session and archives the episode session. The follow-ups are the comment post at publish time +10 min, and stats at 48 h and 7 days via `tools/yt_report.py`.

### Hard owner rules (also in CLAUDE.md "Owner decisions")
- **No word-by-word narration captions on screen**, ever. YouTube auto-dubbing is on in 21 languages. Only a few English labels, numbers or a hook of 5 words or fewer.
- **Owner pre-approves anything that passes §11 QA:** schedule it directly; the owner does not need to listen.
- Never publish below the quality bar. Slip the date instead.
- Gemini keys `GEMINI_API_KEY_2/_3/_4` (owner-instructed):
  - **one key per session**, assigned by the manager;
  - **at most 10 TTS requests per model per day per key**, shared by at most 2 sessions at 5 each;
  - never switch keys after a 429.
- The Gemini quota day resets at **08:00 UTC** (midnight Pacific), so voice slots are booked from 08:15 UTC.
- **12 Dec 2026 owner rule:** finish only the episodes already started (EP13, EP15, EP16). **Do NOT start EP17, LONG or any new video until the owner says "resume".** Do not archive unfinished sessions either.

### Lessons learned (pass these to every new episode session)
- **Takes run long.** Gemini leaves many short pauses, so a 90-word script gives 37–45 s. Aim for **about 80 words** and put firm pace notes in `NOTES` ("must fit in 27 s, pauses under a quarter second"). The length gate is 34.5 s.
- **Showy personas** such as a game-show host score naturalness 7 in the final mix. Calmer deliveries pass, for example a late-night host or a hushed naturalist.
- **Stage directions get performed literally:** "Cough!" was voiced as a real cough. Narrate the action instead.
- **Whisper spelling mismatches:**
  - "grey" comes back as "gray", "180" as digits, "Gulp" as "Op".
  - Add mappings in `engine/align.py` `norm()`; "gray"→"grey" and "180" are already there.
- **Fallbacks count against the cap.** `gemini_raw` retries 5xx errors and falls back to other models, so cap the total HTTP requests with `tools/takes_capped.py`.
- **Format limits:**
  - GULP-CAM POV is used up for this 10-episode window (EP07, EP11).
  - Transformation is EP15's format, so EP16 must not use it back-to-back.
- **The shared Claude usage limit is the main bottleneck.** Gulp, Wobble Parade and EconFable share it.
  - Restart sessions **two at a time**; restarting six at once used it up in minutes.
  - Keep turns and outputs small.

## 3. Status of every episode (12 Dec, about 09:30 UTC)

| Ep | Topic / format | Slot (14:00 UTC) | State | Video ID |
|---|---|---|---|---|
| EP06 | pelican / slow-mo replay | Sat 12 Dec | scheduled (captions burned in; owner said leave it) | `_zF3noLnSqY` |
| EP07 | frog / GULP-CAM X-ray | Tue 15 Dec | scheduled | `2YAOB459Be4` |
| EP08 | Venus flytrap / countdown | Thu 17 Dec | scheduled | `In-X0W7H3aM` |
| EP09 | starfish / heist | Sat 19 Dec | scheduled | `5e0JzanfWTg` |
| EP10 | seawater / versus race | Tue 22 Dec | scheduled | `MMgH1kxG658` |
| EP11 | water journey / GULP-CAM POV | Thu 24 Dec | scheduled | `1p1pxueeqqQ` |
| EP12 | anteater / eating-contest counter | Sat 26 Dec | scheduled | `wgwKbDh4QrE` |
| EP13 | wrong pipe / character drama | Tue 29 Dec | **in progress**: everything built; voice retake 13 Dec 08:16 UTC, key `_2`, at most 4 requests (script v3, 81 words) | n/a |
| EP14 | black swallower / deep-sea mystery | Thu 31 Dec | scheduled | `XxKCRUPqBK4` |
| EP15 | flamingo / transformation | Sat 2 Jan | **in progress**: everything built; voice retake 13 Dec 08:15 UTC, key `_4`, at most 5 requests (script cut to 80 words) | n/a |
| EP16 | python heart / derived from LONG | Tue 5 Jan | **in progress**: started 11 Dec night; first voice 13 Dec 08:15 UTC, key `_4`, at most 5 requests; must not use the Transformation format | n/a |
| LONG | "Deep Dive" 16:9, about 5 min | Sun 3 Jan | **not started; on hold** (owner) | n/a |
| EP17 | owl pellet / mystery object | Thu 7 Jan | **not started; on hold** (owner) | n/a |

Upload records live in `studio/out/epNNN_*_youtube.json`. Status table: CLAUDE.md §0.

### Voice-slot plan (13 Dec)
- **`GEMINI_API_KEY_2`:** EP13, at most 4 requests (1 spare).
- **`GEMINI_API_KEY_4`:** EP15 and EP16, 5 requests each (full).
- **`GEMINI_API_KEY_3`:** free (last used by EP11 on 9 Dec).

## 4. Live Claude Code sessions (cloud, environment `env_01EAteJg3ixMzQ8P6rB9svMu`)

| Session | ID | State |
|---|---|---|
| Production manager (this one) | `session_01DDSHnTvCiAxYkxQfCRaZrc` | holds all follow-up tasks (below) |
| EP13 wrong pipe | `session_01DDSHnUTEG8JuESrumEwBMX` | idle until its own wake-up 13 Dec 08:16 |
| EP15 flamingo | `session_01DDSHnWLN4ntgaEo9nYpvWs` | idle until its own wake-up 13 Dec 08:15 |
| EP16 python heart | `session_01DDSHnWA1j3dthGsGFXJwLx` | idle until its own wake-up 13 Dec 08:15 |
| LONG | `session_01DDSHnRwHPrWwYJyTAvUfVt` | pending, never started; **leave it** (owner) |
| EP17 | `session_01DDSHnVswL9ZtDz3quSczce` | pending, never started; **leave it** (owner) |

All of EP07–EP12 and EP14 are archived. Each episode session messages the manager with `send_message` when it finishes.

## 5. Scheduled tasks (all bound to the manager session above)

**If the manager session is replaced, these tasks still fire into the old manager session.** A new manager should:
1. List them with `list_triggers`.
2. Recreate them bound to itself.
3. Delete the old ones.

Recreate these if needed:

| When (UTC) | Task |
|---|---|
| every 3 h (:52) | manager check-in (`trig_01K8LoS1YWV4SVN7wUVK9aWz`), with the 12 Dec owner rule in its prompt |
| 12 Dec 14:10 | EP06 comment "Which animal should we GULP-CAM next? 👇" |
| 14 Dec 14:20 / 19 Dec 14:20 | EP06 stats 48 h / 7 d |
| 15 Dec 14:10 | EP07 comment "Try swallowing with your eyes closed… does it feel different? 😅" |
| 17 Dec 14:20 / 22 Dec 14:20 | EP07 stats |
| 17 Dec 14:10 | EP08 comment (from `studio/out/ep008_flytrap_upload.md`) |
| 19 Dec 14:25 / 24 Dec 14:20 | EP08 stats |
| 19 Dec 14:10 | EP09 comment "Starfish or clam: who are you rooting for? 🐚" |
| 21 Dec / 26 Dec 14:05 | EP09 stats |
| 22 Dec 14:10 | EP10 comment "Have you ever swallowed seawater at the beach? Did it make you thirsty? 🌊" |
| 24 Dec / 29 Dec 14:15 | EP10 stats |
| 24 Dec 14:10 | EP11 comment (from `studio/out/ep011_water_upload.md`) |
| 26 Dec 14:10 / 31 Dec 14:05 | EP11 stats |
| 26 Dec 14:10 | EP12 comment "Guess how long an anteater's tongue is before the video says it 👀" |
| 28 Dec 14:05 / 2 Jan 14:10 | EP12 stats |
| 31 Dec 14:10 | EP14 comment "What's the biggest thing YOU ever ate in one bite? 😂🐟" |
| 2 Jan 14:15 / 7 Jan 14:05 | EP14 stats |

- **Comment task:** verify the video is public, then post the comment with `studio/tools/yt_api.py` (commentThreads insert). The API can't pin, so the owner pins it in Studio.
- **Stats task:**
  - run `python studio/tools/yt_report.py <id> "<EP> 48h|7d"`;
  - add one line plus one lesson to `studio/ANALYTICS.md` (CLAUDE.md §12 rules);
  - pass the lesson to running episode sessions, then commit and push.

## 6. What the next manager should do
1. Read this file and CLAUDE.md. Pull `main`.
2. `list_sessions`. For EP13, EP15 and EP16, read how their last turn ended (`list_events` with kinds `result`).
3. If a usage limit stopped one, send it a short "resume" message once the limit resets.
4. When an episode reports done:
   - verify `studio/out/<ep>_youtube.json` on `main`;
   - move its follow-up tasks to the manager;
   - archive the session.
5. Do **not** start EP17 or LONG until the owner says resume. When they do:
   - LONG goes first (EP16 is derived from it and must publish after it);
   - give each session a key and voice slot that keeps every key at 10 or fewer requests per day.
6. Keep CLAUDE.md §0 and `studio/TOPICS.md` current. Report to the owner in a few short lines.

**17 Dec 02:10:** Step 0: vidIQ 5 credits (renews 14 Jan), TubeLab 0. Task A snapshots saved for EP15 `2j9etGkyZTI` and EP17 `vZUxPt0HEKw` (research/snapshots/2026-12-17_*); both already have 5 hashtags and 11–12 tags, so no edit is needed. Today: EP08 goes public 14:00 UTC, so post its pinned comment in the 14:12 daily run. If this manager stops at a usage limit, the daily task `trig_01JiYEEUiz5SwcsohzMDFQXt` and the 07:40 check-in pick everything up from this file.

**17 Dec 02:15:** EP18 scheduled `fHwbKxr7fQ0` 9 Jan 14:00 (verified: private, 31 s, 5 hashtags; Gemini take passed 8/9/9/9/10). Duplicate `oExlb56GRTs` private, no publishAt, P0D: owner asked whether to delete. yt_upload.py has no re-run guard (fix later). Archive EP18 session at the 07:40 check-in (it was still finishing its turn). Follow-ups: comment 9 Jan, stats 11/16 Jan.

**17 Dec 03:35:** LONG scheduled `8tOt1IdaEuQ` "Animals That Swallow the Impossible 😳" 3 Jan 14:00 (verified: private, 4:46; Kokoro af_heart all 8 chapters; the Gemini build failed, final listen 7). EP16 stays 5 Jan, after LONG. LONG + EP18 sessions ARCHIVED. Follow-ups: LONG comment 3 Jan (out/long_deepdive_upload.md), stats 10 Jan / 31 Jan. Still open: EP19 (07:20), EP20 (07:25).

**17 Dec:** OWNER said delete duplicate: `oExlb56GRTs` deleted (API 204); EP18 `fHwbKxr7fQ0` untouched.

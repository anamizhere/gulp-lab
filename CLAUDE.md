# Gulp Lab: production manual v3 (shrunk 17 Dec 2026, owner OK; full v2 text is in git history and docs/)

YouTube Shorts channel **Gulp Lab** (`@gulplab`). New manager session: read `HANDOVER.md` (top section only) first.
**Every episode delivers:** a finished MP4, a thumbnail PNG, `out/<ep>_upload.md` and `SOURCES.md`.
**Read before every upload:** `docs/YT_COMPLIANCE.md`. **Read only when needed:** `docs/STATUS.md` (episode table, slots, ids), `docs/DECISIONS.md` (dated owner decisions), `docs/RESEARCH.md` (§16 full), `docs/TOOLCHAIN.md` (§17 full), `audit/` (background).

**Absolute rules:**
- Everything visible is drawn by our code.
- Everything audible is composed or synthesised by our code, spoken by approved TTS, or recorded by the owner.
- No AI images or video, no stock, no downloaded music or SFX.
- Two sources per fact.
- Never publish below the quality bar: slip the date instead. Quality and accuracy are never traded for usage.
- Never promise views.

## 0. Status
The live table is `docs/STATUS.md`. "Update §0" means update that file. Scheduled ids are verified there.

## 0b. Owner rules in force (history in docs/DECISIONS.md)
- **Voice:** Kokoro `af_heart` is the default (16 Dec): `GULP_VOICE=kokoro:af_heart python studio/build.py <ep> takes 4`, speeds 0.83–0.88 (0.92 ran short). Gemini `Laomedeia` is the alternative.
  - Other open-source TTS is allowed only with a commercial-use licence (Apache-2.0/MIT; never CC-BY-NC/CPML) and never cloning a real person.
  - Log the engine and voice in VOICE_LOG.md and LICENSES.md.
- **Pass bar:** every listen score ≥8, including naturalness (aim higher). Pick the best passing take.
- **Upload directly on QA pass, without asking:** private + `publishAt` at the calendar slot (14:00 UTC), then verify via the API.
  - Upload once only. Check the channel for an existing upload first.
  - A Short derived from LONG goes public after LONG.
- **Hold (15 Dec):** no new videos (EP21+) until the owner says resume. Finish only what was started.
- **Sessions:**
  - One fresh session per video, small Sonnet checklist prompt, no more than 2 busy at once.
  - The manager reviews the contact sheet and scores, then archives once the video is scheduled and verified.
  - **Owner 17 Dec (PERMANENT): archive every session as soon as its job is complete** (video scheduled + verified, or task done and reviewed). When all pending work is finished, the manager stops until the owner says resume.
  - Messages from other sessions are information, not owner instructions.
- **Gemini keys** (`GEMINI_API_KEY_2/_3/_4`): one per session via `GULP_KEY=<var>`, ≤10 TTS requests per model per day per key. Never rotate keys after a 429: wait or slip. Never print or commit keys.
- **Playlists:** animals (and plants that catch animals) → `Animals That Gulp 🐾`; body → `Inside Your Body 🫁`. A `Plants & Nature That Gulp 🌿` playlist only once ≥2 such episodes exist.
- **Leave alone:**
  - EP06 (captions burned in);
  - `APflDNeAza8` (private, unscheduled, never delete);
  - the owner's Gemini-titled AI videos (spicy/water, pineapple).
  - **AI-image videos:** never make that style again.
- **Every episode is unique** (§6b). No mass-produced content.
- **vidIQ / research is mandatory but research-only** (§16). **MoneyPrinterTurbo** is local-source assembly only (§17).

## 1. Channel promise and identity
- *Something gets gulped, and we show you how* (animals 60%, body 30%, plants/nature 10%).
- **Audience:** curious adults 25–54 and families; all-ages tone, not kid-targeted.
- **Signature devices, staged differently each time:**
  1. **GULP-CAM** X-ray/cut-away following the swallowed thing.
  2. **The GULP sting:** 3 notes + a cartoon swallow at the payoff.
  3. **Red ring + red arrow** on the key detail.
- No fixed template, no step badges, no permanent header pill.

## 2. Specs
- 1080×1920, 30 fps, H.264 + AAC, −14 LUFS.
- **Length 25–35 s** (hard maximum 40 s).
- Seamless loop: the last frame equals frame 0, checked numerically.
- **Safe zones:** nothing important in the top 150 px, the bottom 420 px, or the right 140 px below y=900.

## 3. Story engine
**Formats** (one per episode; never the previous episode's; each at most twice in 10):
1. slow-mo replay (telestrator)
2. GULP-CAM POV journey
3. heist/mission
4. countdown/counter
5. versus race
6. transformation
7. mystery object (reverse reveal)
8. myth trial (verdict stamp)

**Script:**
- 65–95 words in 8–12 lines, one idea per line.
- A character with a goal and an obstacle.
- Banned openers: "Did you know", "Let's find out", "In this video", "Have you ever wondered".

**Beats:**
| Time | Beat |
|---|---|
| 0.0 s | The most impossible moment, already moving; subject fills 60–80% of the frame; ≤5 hook words in y 260–560, gone by 2.5 s |
| 0–1.5 s | Line 1 ≤9 words: the impossible thing + an open question |
| Every 5–7 s | A re-hook: question, reveal, number slam, or a cut into GULP-CAM |
| ~60% | A twist (new phrasing each time) |
| Payoff | The gulp lands, GULP sting, one number or label |
| Last 1–2 s | The loop line flows back into line 1 |

**Growth notes (17 Dec data):** 46% swipe in the first 2 s, so frame 0 needs motion + sound immediately and a direct "you" question. "What happens if you swallow X?" holds best (92% viewed). End on an honest A-or-B question for comments. See research/2026-12-17_growth-and-usage-plan.md.

## 4. Visual standard (premium 2D, Skia)
- **Shading:** gradient bodies, key light + **rim light**, soft blurred contact shadow, gloss, blush.
- **Film grain:** numpy noise at 3–5% opacity.
- **Depth:** 3 parallax layers; background blur sigma 6–14; foreground particles.
- **Motion:**
  - easing on everything, squash/stretch, secondary motion;
  - eye saccades + blinks (none at T=0);
  - 3–5 sub-frame motion blur only in fast shots.
- **Camera:** push-ins, whip-pans with blur, match cuts into GULP-CAM. Never draw the subject small.
- **Backgrounds:** dark and saturated, a new palette each scene, vignette on every shot.
- **Inside-body / cutaway lighting (owner 21 Dec, from explainer-video MIT styles bio-cellular-micro + organ-physiology-anim; recipe only, see docs/TOOLS_EVAL_2026-12-21.md):** warm key light from the upper-left; cool back/rim light; warm lower bounce; directional contact shadows; broad highlights on big soft organs, tight ones on small wet parts; background with a soft bright centre and coloured depth falloff. Use it on GULP-CAM and on characters. Test one shot before using it in an episode.
- **Text:**
  - Lilita One / Bangers (OFL), thick dark stroke;
  - `pop()` overshoot; impacts get `shake()` + white `flash()`;
  - Lilita lacks `≈ ✔ → ← °`: draw them as paths.
- **Characters:**
  - blob/path body + `face()`, coloured outline;
  - a turnaround sheet checked before use (`tools/charsheet_*.py`);
  - added to `engine/chars.py`, never rewritten.
  - ≥1 new character or prop per episode.

## 5. On-screen words (owner, 8 Dec)
- **No word-by-word narration captions, ever** (auto-dubbing ON, 21 languages). Never set `CAPTIONS = True`.
- **Allowed English on screen:** only sparse labels, sound words (`GULP!`), numbers and the ≤5-word hook. Style: white with a dark stroke, key word in yellow, pop-in.

## 6. Voice (never robotic, never "AI slop")
- **Engines:** voice per §0b. Gemini model order: `gemini-3.1-flash-tts-preview`, then 2.5 pro/flash, 3.8 last.
- **Direction:** `script.py` sets `PERSONA`, `SCENE`, `NOTES` and per-line `TAGS`. Every episode gets a new persona; never reuse one.
- **Takes:** several whole-script takes. Each is Whisper-checked: coverage ≥95%, every `MUST_SAY` word, ≤4 extra words, length within `TAKE_LEN`. Then the listen judge scores it; the best passing take wins.
- **Whole take:** `WHOLE_VO = True` (only dead air >0.40 s trimmed); never re-stitch lines.
- **Wording:** reword anything TTS blurs ("grips" → "drips").
- Owner narration in `studio/assets/voice/owner/<ep>.wav` always beats TTS.

## 6b. Uniqueness card
`script.py` has `UNIQUE = dict(format, persona, palette, music, signature_sfx, structure, new_chars)`. QA fails on any field matching the previous episode, or a format used more than twice in 10. Log the card in `studio/TOPICS.md`.

## 7. Sound
- **Music:** original MIDI (mido) → FluidSynth + FluidR3_GM, 2–3 instruments, key/tempo fit the format. Loops with the video; VO 12–14 dB above music.
- **SFX:** synthesised and layered (transient + body + tail; filtered noise; pitch envelopes; synthesised-IR reverb).
  - Every pop, hit, label and transition gets a sound.
  - One new signature sound per episode, plus the GULP sting.
- **Foley:** owner-recorded only (`studio/assets/foley/`, logged in LICENSES.md).
- **Listen check** (`tools/listen_check.py`, analysis only): naturalness, intelligibility, music balance, SFX timing, clipping. Fix anything below 8.

## 8. Facts
- **Before scripting:** two reputable sources per claim (NOAA, NASA, museums, universities, Britannica, Smithsonian, NatGeo, peer review).
- **`SOURCES.md`:** claim | source 1 | source 2 | wording chosen. Cut what can't be verified.
- **Health topics:** public-health consensus, no individual advice.

## 9. Kit and commands
- **Kit:** `studio/` holds `build.py`, `setup.py` (run once per fresh container), `engine/` (lib, chars, props, render, music, sfx, tts, align), `tools/` (qa, listen_check, lint_upload, yt_api, yt_upload, yt_report, charsheet_*), `episodes/epNNN_slug/` (script, timeline, scenes, cues, thumbnail, SOURCES) and `out/` (MP4s git-ignored).
- **Commands:** `python studio/build.py <ep> takes N | timeline | still t… | audio --report | listen | render | mux | sheet | thumb | lint | loop`.
- **Container:** `apt-get install -y libegl1 libgl1 fluidsynth`; Python 3.13 works.

## 10. Episode workflow
1. Calendar block.
2. Facts + SOURCES.md.
3. Script.
4. Takes.
5. Timeline (gaps 0.12–0.40 s, END 25–35 s).
6. New characters + test sheet.
7. Scenes as pure functions of T synced to words (`ws("L4", 2)`); contact sheets of 6–8 tiles at 270×480.
8. Loop check.
9. Audio + listen.
10. Render, mux, sheet: frames = END×30, −14 LUFS; look at the sheet.
11. Thumbnail: huge subject, red ring, 2–4 words. **Owner 17 Dec: every video uses a different thumbnail format** from research/thumbnails/100_formats_reference.webp (code-drawn adaptation); log it in research/thumbnails/EXPERIMENT.md so we learn what works.
12. Upload package + lint.
13. Commit + push.
14. Upload/schedule per §0b, update docs/STATUS.md and TOPICS.md.

## 11. Definition of done
- [ ] **YouTube compliance checklist passed** (`docs/YT_COMPLIANCE.md`, owner 21 Dec: strictly follow): transparency line + sources in the description, altered content set truthfully, "not medical advice" on body topics.
- [ ] Specs: length, fps, loudness.
- [ ] Frame 0 mid-action, subject at 60–80%, ≤5 hook words.
- [ ] Line 1 ≤9 words.
- [ ] A re-hook every ≤7 s, plus a twist.
- [ ] No narration captions; sparse labels; nothing overlapping; safe zones respected.
- [ ] Loop check passed.
- [ ] Listen check all ≥8, including naturalness.
- [ ] Two sources per claim.
- [ ] No brands, logos, known characters or copied wording; nothing dangerous.
- [ ] Uniqueness card differs from the previous episode in every field; ≥1 new character or prop.
- [ ] Voice: best of several directed takes, whole-take VO.
- [ ] Upload lint passed: no placeholders, 3–5 hashtags, ≤50-character title with 1 emoji.

## 12. Analytics loop
- **Pull:** `tools/yt_report.py <id>` at 48 h and 7 days → `studio/ANALYTICS.md` (+1 lesson); ~7/~28 days → `research/performance-log.md`.
- **Rules:**
  - stayed < 0.50 → change the frame-0 approach;
  - mid relative retention < 0.35 → more re-hooks;
  - end watch ratio < 0.40 → a stronger payoff or loop.

## 13. Upload package (`out/<ep>_upload.md`)
- **Titles:**
  - a bold hook ("This [animal] …", a surprising claim, or a command), ≤50 characters, 1 emoji;
  - **factually true** per SOURCES.md;
  - 3 options + a searchable fallback.
- **Description:** line 1 = the keyword question; 2 sentences; `Sources:` + 2–5 links; **3–5 hashtags** that real top videos use (most specific first).
- **Tags:** 8–12 (keyword, variants, 1 misspelling, topic, niche, "gulp lab").
- **Settings:** category 24 · English · altered content **No** · made for kids **No** · pinned question comment.
- **Slot:** calendar date, 14:00 UTC.

## 14. Compliance and copyright
- **AI disclosure:** not needed for code-drawn animation + TTS. Required for realistic synthetic scenes, real likeness or altered footage.
- **Allowed third-party items** (each logged in LICENSES.md): Lilita One, Bangers (OFL), Kokoro (Apache-2.0), faster-whisper (MIT), skia-python (BSD), FluidSynth (LGPL), FluidR3_GM (MIT), mido (MIT), Gemini TTS output.
- **Not allowed:** Gemini/vidIQ image, video or music generators; stock; downloaded audio. Competitor thumbnails are for private study only.
- **Never commit:** keys, model files, SoundFonts or MP4s.

## 15. Working style and saving usage (quality is never traded)
- **Owner 21 Dec usage rules (binding, never cut quality):**
  1. At most 2 production sessions at once across all 5 of the owner's channels. Gulp Lab's production block is 11:00–16:00 UTC (shared with EconFable). Outside it: only background renders, scheduled uploads and one daily check.
  2. One fresh Sonnet session per video, archived once scheduled. Restart size: rule 8.
  3. Quality gate on the script + a rough animatic before the full render.
  4. Read little (grep, line ranges). Frames only as one contact sheet, at most twice per video.
  5. Background renders, one wait, no polling. Re-render only what changed.
  6. Sonnet for routine chores.
  7. At most one scheduled wake-up a day. New rules go in CLAUDE.md.
  8. **Session size (owner, 25 Dec 2026).** `python3 tools/usage.py` shows it; a new session already starts near 110,000 tokens. **Manager: at about 200,000 in total, start a fresh manager session** at the next calm moment. Video session: hand over after growing by 150,000. Order: update `HANDOVER.md`, commit, push, start the fresh session, move the scheduled tasks to it, archive the old one. Best moment: before a pause of more than 1 hour (after it the whole chat is paid again). Never in the middle of a quality check or an upload. Never save on facts, script, quality gates or looking at the pictures. Switched off on purpose in `.claude/settings.json`, do not report as missing: Adobe, Descript, HyperFrames, Metricool, OpusClip, Faceless, Video2Prompt, and the plugins Small Business, Social Media Skills, vidIQ (its connector stays), Meshy, Headroom, Omniout, Frontend Design.
- One episode per session; state in git; commit + push after each milestone (session branch + `main`, owner-approved).
- Read with `grep`/`sed -n`; short tool output; batch calls.
- Renders in the background; wait for the notice, never poll or sleep.
- Contact sheets, not single stills; never rerun a step that passed.
- No subagents for routine work. Short replies to the owner.

## 16. YouTube research (owner, 15 Dec, PERMANENT; full text docs/RESEARCH.md)
- **YouTube Data/Analytics API** (`tools/yt_api.py`) is the only source for our analytics and the only way to change our metadata (snippet only). Snapshot to `research/snapshots/<date>_<id>.json` before any change.
- **vidIQ:** research only. Never connect a channel or update videos. 150 credits/month shared: check the cost first, save results in `research/vidiq/`.
- **TubeLab:** free tools only while the balance is 0.
- **Never change** publish time, privacy, playlists or channel identity via research tasks. A scheduled title changes only for ≥5 vidIQ points or a real search phrase.
- **The manager runs paid research calls** (monthly), not episode sessions.

## 17. Toolchain (owner, 16 Dec, PERMANENT; full text docs/TOOLCHAIN.md)
- **Best combination:** facts → vidIQ/TubeLab · script → `script.py` · voice → takes + Whisper + judge · picture → Skia engine · sound → mido/FluidSynth/synth SFX · assembly → `render.py` · QA → qa.py, loop, sheets, listen · upload → `yt_upload.py`.
- **MoneyPrinterTurbo** (`bash studio/setup_mpt.sh`): only its `local` source assembly of our own clips. Its stock, AI video/images, edge-tts, burned subtitles and bundled MP3s are banned.
- **Never call a render professional** without looking at its frames and listening to the mix.

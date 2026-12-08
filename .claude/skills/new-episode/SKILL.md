---
name: new-episode
description: Produce the next Gulp Lab Short end to end (facts, script, TTS, animation, sound, listen check, lint, delivery). Use when asked to "make the next episode", "make EPxx", or work on any episode in audit/CALENDAR_30_DAYS.md.
---

# New episode pipeline (Gulp Lab v2)

Manual: `CLAUDE.md` (§3 story, §4 visuals, §5 on-screen words, §6 voice, §7 sound, §8 facts, §11 done, §13 upload).
Kit: `studio/`. One episode per session. Commit + push (main and session branch) after every milestone.

## 0. Setup (skip what is already done)
- [ ] `python studio/setup.py` (apt packages, pip requirements, SoundFont, fonts, Kokoro). Check `python studio/build.py doctor`.
- [ ] `git log --oneline | head` and CLAUDE.md §0: which episode is next? Read its block only: `grep -n "EPnn" audit/CALENDAR_30_DAYS.md` then `sed -n`.

## 1. Facts first
- [ ] List every claim the script will make.
- [ ] Two reputable sources per claim (fetch the pages, quote the line). Cut what can't be verified.
- [ ] Write `studio/episodes/epNNN_slug/SOURCES.md`: claim | source 1 | source 2 | wording chosen.

## 2. Script (`script.py`)
- [ ] Format differs from the previous episode (CLAUDE.md §3 list; ≤2 uses in 10).
- [ ] 65–95 words, 8–12 lines, one idea per line, each line has a delivery note.
- [ ] Line 1 ≤9 words: the impossible thing + open question. No banned openers.
- [ ] Re-hook every 5–7 s; twist at ~60%; payoff = gulp + GULP sting + one number; last line loops into line 1.

## 3. Voice (CLAUDE.md §6: never robotic)
- [ ] New PERSONA / SCENE / NOTES / TAGS / MUST_SAY in script.py (never reuse a persona); `WHOLE_VO = True`.
- [ ] `build.py <ep> takes 4` → best take (Whisper coverage + judge scores). Free tier = 10 TTS calls/model/day: budget takes.
- [ ] `build.py <ep> tts` (Gemini voice chosen by the owner; Kokoro fallback).
- [ ] `build.py <ep> align`: compare heard text to script; reword any line whose meaning changes.
- [ ] `build.py <ep> timeline`: gaps 0.12–0.40 s, END 25–35 s.

## 4. Picture
- [ ] New character/prop → `build.py <ep> charsheet` → look at it before use. Add to `engine/chars.py`/`props.py`.
- [ ] Scenes are pure functions of T, synced to words. GULP-CAM shot, red ring/arrow on the key detail.
- [ ] Frame 0: mid-action, subject 60–80% of frame, ≤5 hook words in y 260–560, gone by 2.5 s.
- [ ] `build.py <ep> sheet` (6–8 stills, 270×480 tiles). Look at it. Fix. Repeat.
- [ ] Loop: frame 0 vs frame N−1 numeric check passes.

## 5. Sound
- [ ] `build.py <ep> audio --report` (music via MIDI+FluidSynth, layered SFX, GULP sting, −14 LUFS, VO 12–14 dB over music).
- [ ] `build.py <ep> listen`: every score ≥8, else fix and re-run.

## 6. Finish
- [ ] `build.py <ep> render && mux`: frames = END×30, loudness −14 LUFS.
- [ ] `build.py <ep> thumb`: huge subject, red ring, 2–4 words.
- [ ] `out/<ep>_upload.md` (3 titles, description with 2+ links, 6–8 hashtags, 8–12 tags, settings, pinned comment, slot) → `build.py <ep> lint`.
- [ ] Definition of done (CLAUDE.md §11) all ticked.
- [ ] Commit + push. SendUserFile MP4 + thumbnail + upload.md; ask the owner to listen once.
- [ ] Update CLAUDE.md §0 and `studio/TOPICS.md`. Upload to YouTube only if the owner asks (private + publishAt, verify).

## Owner rule (8 Dec 2026): NO narration captions
- Auto-dubbing is on (21 languages). Never put word-by-word narration on screen. Only a few English words to point something out (labels, sound words, numbers, ≤5-word hook). Scenes must not set `CAPTIONS = True`.

## Lessons from EP07
- 2.5/3.8 TTS models hit the free-tier daily quota first; `gemini-3.1-flash-tts-preview` with a structured director's prompt gave the most natural takes (judge 9–10).
- Re-stitching lines with fixed gaps sounded choppy (judge naturalness 7): keep the whole take (`WHOLE_VO`).
- Whisper tokens: compare flattened normalised tokens (`heard_tokens`), or `74%` and `X-ray` look 'missing'.

## Lessons from EP06 (read before starting)
- Start: `python studio/setup.py` then `python studio/build.py doctor` (the env setup script may not have run).
- Voice: use `build.py <ep> ttswhole` (one directed take of the whole script, split by Whisper) — single-line takes were slow (~2.3 words/s) and rate-limited. `align` compresses pauses to 0.22 s. Target END 25–35 s.
- `gemini-3.8-flash-tts` often reads the direction prompt aloud: every take is Whisper-verified; split keeps only script words.
- Alignment uses Whisper `medium.en` (small.en mishears). Word timings (script wording, Whisper timing) are for syncing visuals and SFX, not captions.
- Listen check: `gemini-3.5-flash` is the reliable judge; others are often 429/503. `gemini-2.5-*` text models are unavailable.
- Mix: VO 12–14 dB over music (`vo_over_music_db` in `audio --report`); tune `MUSIC_DB` in cues.py.
- Mux uses an exact `-t` (no `-shortest`), frames must equal END×30.
- Never hand-edit QA/align results to pass a gate; fix the cause.
- Scratchpad files can vanish: keep scripts in `studio/tools/`, logs in `episodes/<ep>/build/`.
- Upload (owner-authorised after QA PASS): `python studio/tools/yt_upload.py <ep_dir_name> --publish-at <slot> --playlist <id from studio/playlists.json>`; then send_later for the comment post (+10 min), 48 h and 7-day stats.
- Commit the final voice lines to `episodes/<ep>/voice/`.

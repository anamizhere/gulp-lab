# Growth + usage plan, 17 Dec 2026 (YouTube Analytics API, pulled today)

## What the data says
| Video | Views | Avg % viewed | Likes |
|---|---|---|---|
| EP06 pelican (v2 kit) | 8,148 | 75% | 35 |
| Biggest Gulp on Earth (whale) | 3,444 | 81% | 27 |
| What Happens If You Swallow Gum? | 3,236 | 92% | 33 |
| Snake swallows egg | 2,674 | 57% | 15 |
| EP07 frog (2 days live) | 1,361 | n/a | 8 |
| AI-image / medical videos | 7–1,334 | 40–66% | 0–37 |

- **People who stay watch to the end (75–92% viewed), so the stories work.** The weak points are earlier and later:
  - **Swipe-away at 0–2 s:** EP06 stayed 0.54, so 46% swiped. Shorts that go viral usually hold ≥0.70.
  - **Engagement:** likes are about 0.4% of views, there are almost no comments, and about 4 subs per 8k views. The feed only pushes a Short to bigger batches when stayed rate and engagement are high.
- Shorts feed = 97% of traffic. Searchable "what happens if you swallow X" titles hold best.
- Cadence is 2 Shorts a week; the feed rewards more frequent posting.

## Changes for the next episodes (EP21+, when the owner says resume)
1. **Frame 0 / line 1:** motion and a sound in the first 0.2 s, and a direct "you" question ("Could YOU…?"). No slow intro. Target stayed ≥0.65, checked at 48 h with tools/yt_report.py.
2. **Series of the proven winner:** "What happens if you swallow ___?" (gum: 92% viewed, searchable). Candidates, facts not checked yet: a coin, a cherry pit, a fish bone, toothpaste, an ice cube. Keep the animal "This [animal]…" titles (EP06 style).
3. **Comment bait that is honest:** end on an A-or-B question, spoken and shown as 2 words, plus the pinned comment.
4. **Owner decision needed:** an A/B test with key-word captions on one Short (gum had captions and is our best at 92%). The current rule bans them because of auto-dubbing.
5. **Cadence: 4 Shorts a week.** With Kokoro as the default voice there is no quota wait, so one session finishes one Short in one run.

## Usage savings (Claude limit)
- **One small Sonnet session per video** with a fixed checklist: no research, no HANDOVER/audit reading, background renders, no polling, one contact sheet, one ≤5-line report. Opus is used only by the manager.
- **Kokoro default:** before this, sessions woke 3–5 times per episode on Gemini 429s and the 5-hour limit, and each wake re-read the context. That was the main waste.
- **At most 2 video sessions at once.**
- **Research once a month in the manager session**, not per episode.
- **Proposed:** shrink CLAUDE.md (≈9k tokens, loaded into every session) to about 3k by moving the dated owner-decision history to docs/DECISIONS.md. Needs the owner's OK.
- **build.py takes** now supports `GULP_VOICE=kokoro:af_heart`, with speeds 0.84–0.92. Speeds ≥0.95 ran under 23 s on EP19.

## Tools
- The Skia engine, MIDI/FluidSynth sound and Kokoro already cover picture, sound and voice within the Absolute rules. Remotion, Manim and MoviePy add nothing our engine lacks.
- **Worth one test:** Chatterbox TTS (MIT, emotion control) to push naturalness above 8. It is CPU-heavy, so test it in its own venv so it can't break Kokoro.

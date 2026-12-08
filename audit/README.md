# Gulp Lab audit — 8 Dec 2026

| File | What it is |
|---|---|
| `AUDIT_REPORT.md` | The full audit: channel data, production, competitors, compliance, growth, environment, usage. **Start with §0.** |
| `CALENDAR_30_DAYS.md` | 9 Dec – 7 Jan: 12 Shorts + 1 long video. Each has titles, a frame-0 hook, a first line, beats, audience, description, 6–8 researched hashtags, tags, a pinned comment and facts to verify. |
| `METADATA_FIXES.md` | Exact API changes: hold the 2 scheduled AI videos, fix the 2 placeholder descriptions, altered-content flags, channel keywords, playlists. |
| `CLAUDE_v2.md` | The proposed new production manual (copy it to the root as `CLAUDE.md`). |
| `data/snapshot.json` | The analytics numbers behind the report. |

## Five findings that matter most
1. **Viewers are being reached but they swipe away.** 91% of views come from the Shorts feed, and only 50–58% of viewers stayed past the first seconds on the best videos (about 30% on the AI-image videos).
2. **Retention collapses mid-video** (snake, mint, black hole: watch ratio 0.85 → 0.48 between 20% and 50%). The fixed "Step 1/2/3" template is the main suspect.
3. **The production kit was never committed.** It must be rebuilt, and pushed after every milestone.
4. **AI-image videos (7 live + 2 scheduled)** break the channel's own rules. Their altered-content flag is unset, and two live descriptions are placeholder text.
5. **Leaders' Shorts are 25–35 s:** a mid-action close-up on frame 0, a mini-story, captions on. Volume doesn't win; quality per video does.

Labels in the report: [DATA] measured · [OFFICIAL] YouTube Help text · [HYPOTHESIS] a judgement to be tested.

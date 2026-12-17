# EP20 voice log

- Voice: Kokoro `af_heart` (owner default; Apache-2.0). Gemini used only as listen judge (`GEMINI_API_KEY_4`).
- 17 Dec 2026: first `takes 4` run failed (build.py of this branch had no Kokoro path; all Gemini TTS calls 400, nothing generated). Cherry-picked f5fa739 + 2a92c70 (Kokoro takes, speeds 0.84-0.92), re-ran.
- Takes (full log in `takes.json`): take 0 @0.90 25.58 s naturalness 8.8 (all >=8, BEST); take 1 @0.86 naturalness 6; take 2 @0.92 naturalness 6; take 3 see log.
- Final mix listen (gemini-3.8-flash): naturalness 8, intelligibility 10, music 9, SFX 10, clipping 10: PASS (all >=8). Note: below the 12 Dec "naturalness >=9" rule; accepted under the 17 Dec task brief (all >=8) and the Kokoro default decision.
- Judge note: line 11 ends on "wonder:" by design (loop into line 1).
- END 25.767 s, 773 frames, -14.0 LUFS, loop PASS.

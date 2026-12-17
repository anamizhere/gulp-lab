# EP19 voice log
- 17 Dec 2026: engine Kokoro `af_heart` (Apache-2.0), no Gemini TTS; Gemini only as listen judge (GEMINI_API_KEY_3).
- Takes (speed): 0.95, 1.0, 0.92, 1.03, 0.98. Only 0.92 (23.29 s) met the length floor. Judge on that same audio varied between runs: nat 6 (run 1), 8.5 (run 2, takes 5).
- Chosen: take 2 @0.92. Take judge 8.5/10/8.5/9/10. Final-mix listen: nat 8, intell 10, music 9, SFX 9, clipping 9 (PASS).
- END 23.6 s (<25 s, below the 25-35 s spec); frames 708; -14.0 LUFS; loop check PASS (loop.json).
- Status: NOT uploaded; QA_MANUAL.json (manual items) not written, so qa.py fails.

## 17 Dec, retake for length (manager request)
- TAKE_MAX_PAUSE 0.28 -> 0.36; Kokoro af_heart speeds 0.86/0.84/0.85 (KOKORO_SPEEDS edited locally, not committed).
- Chosen take 2 @0.85, 25.74 s. Take judge 9/10/9/9/10. Final-mix listen: nat 8, intell 9, music 9, SFX 9, clipping 10 (PASS).
- END 25.77 s, 773 frames, -14.0 LUFS, loop PASS. QA_MANUAL.json deliberately not written (manager signs). Not uploaded.

# EP19 voice log
- 17 Dec 2026: engine Kokoro `af_heart` (Apache-2.0), no Gemini TTS; Gemini only as listen judge (GEMINI_API_KEY_3).
- Takes (speed): 0.95, 1.0, 0.92, 1.03, 0.98. Only 0.92 (23.29 s) met the length floor. Judge on that same audio varied between runs: nat 6 (run 1), 8.5 (run 2, takes 5).
- Chosen: take 2 @0.92. Take judge 8.5/10/8.5/9/10. Final-mix listen: nat 8, intell 10, music 9, SFX 9, clipping 9 (PASS).
- END 23.6 s (<25 s, below the 25-35 s spec); frames 708; -14.0 LUFS; loop check PASS (loop.json).
- Status: NOT uploaded; QA_MANUAL.json (manual items) not written, so qa.py fails.

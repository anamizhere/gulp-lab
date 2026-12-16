# EP17 voice log
- 13 Dec: scratch Kokoro guide track for timing only (never published).
- 15 Dec 20:17 UTC: Gemini `gemini-3.1-flash-tts-preview` on GEMINI_API_KEY_3: 429 on requests 1–3 (quota already spent); stopped, no key switch.
- 16 Dec ~13:00 UTC: same key and model: 429 on requests 1–4; stopped.
- 16 Dec: owner rule (CLAUDE.md, 16 Dec 07:15 UTC) allows Kokoro when Gemini quota is spent. Two whole-script Kokoro v0.7 takes (Apache-2.0), speed 0.95, Whisper coverage 1.0 on all lines:
  - `af_heart`: 26.73 s; final-mix listen (gemini-3.5-flash judge) naturalness 8, intelligibility 9.5, music 9, SFX timing 9.5, harshness 9.5 → **chosen**
  - `af_bella`: 26.43 s; naturalness 7, intelligibility 9, music 9, SFX 8, harshness 9 → rejected
- Published engine/voice: **Kokoro-82M `af_heart`** (Apache-2.0), whole take, no re-stitching.

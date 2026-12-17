# LONG voice log (Gemini Laomedeia, gemini-3.1-flash-tts-preview, key GEMINI_API_KEY_4 only)

| Date (UTC) | Chapter | Requests | Result | Judge scores (nat/intel/expr/pace/clip) |
|---|---|---|---|---|
| 13 Dec 16:06 | ch0 cold open | 1 | PASS, take 0 (14.2 s) | 9/9/9/9/10 |
| 13 Dec 16:08 | ch1 pelican | 1 | PASS, take 0 (40.8 s); first rejected only for Whisper spelling 'head first' (script respelt, same words, re-judged with --reuse, 0 requests) | 9/10/9/9/10 |

13 Dec: the 08:30 slot was missed (usage limit); manager reported key _4 had ~2 requests left, so 2 used. Remaining: ch2-ch7 (6 chapters) from 14 Dec 08:30 (5 per day).
| 15 Dec 20:16 | ch2 frog | 1 | PASS, take 0 (46.0 s) | 10/10/10/10/10 |
| 15 Dec 20:18 | ch3 sea star | 1 | PASS, take 0 (49.4 s) | 9.2/9.8/9.4/9.5/9.8 |
| 15 Dec 20:19 | ch4 anteater | 1 | REJECTED (naturalness 7.8: synthetic prosody on 'about two feet long', 'muscular stomach grinds'); A3/A8 reworded, ch4 direction note added | 7.8/9.8/8.0/8.8/9.8 |
| 15 Dec 20:20 | ch5 swallower | 1 | PASS, take 0 (53.0 s) | 9/10/9/9/10 |
| 15 Dec 20:21 | ch6 python | 1 | NOT KEPT (naturalness 8.5 < 9: synthetic prosody on 'forty times normal'); Y4 reworded ('burns energy about forty times faster'), ch6 direction note added | 8.5/9.5/8.5/9.0/9.5 |

14 Dec slot missed (reminder delivered only on 15 Dec 20:15). Remaining: ch4, ch6 retakes + ch7, from 16 Dec 13:20 UTC.
| 16 Dec 07:20 | ch6 python | 0 | PASS under owner rule 16 Dec (naturalness >=8; verified in manager transcript): 15 Dec take kept, original Y4 wording restored, re-judged with --reuse | 8.5/9.5/8.5/9.0/9.5 |
| 16 Dec 18:45 | ch4 anteater | 1 | PASS, take 0 (48.5 s, reworded A3/A8 + direction note) | 9.5/9.8/9.6/9.5/9.8 |
| 17 Dec 02:08 | ch7 outro | 1 | PASS, take 0 (17.1 s) | 9.5/10/9.0/9.5/10 |

All 8 chapters pass in ONE voice: Gemini Laomedeia (gemini-3.1-flash-tts-preview), key _4 only, 9 TTS requests in total.

17 Dec ~03:00 UTC final-mix listen (Gemini voice, all chapters): run 1 = 9/9/9/9/10 (before softening 2 SFX); on the final mix runs 2-4 = naturalness 7, 7, 8 (median 7 < 8; one run cited t=426 s in a 349 s video). Not scheduled on that. Trying Kokoro af_heart (owner default since 16 Dec evening) for all 8 chapters (tools/long_kokoro.py; Gemini build backed up in chN/build_gemini/). Speed 1.0 too fast for the length window; rerun at 0.88 in progress.

## Final voice: Kokoro-82M `af_heart` (Apache-2.0), all 8 chapters (one voice), 17 Dec
One continuous whole-chapter take per chapter (tools/long_kokoro.py), same Whisper + judge gate; speed 0.88 (ch1, ch4: 0.84 for the length window / a better take).
| Chapter | Speed | Judge (nat/intel/expr/pace/clip) |
|---|---|---|
| ch0 | 0.88 | 9/10/8/9/10 |
| ch1 | 0.84 | 9/9/9/9/9 |
| ch2 | 0.88 | 9.5/9.8/9.2/9.5/9.5 |
| ch3 | 0.88 | 9/10/9/9/9 |
| ch4 | 0.84 | 9/10/9/9/10 (first judge call failed on a network error; re-judged same take) |
| ch5 | 0.88 | 9/9.5/8.5/9/9 |
| ch6 | 0.88 | 9/10/9/9/10 |
| ch7 | 0.88 | 9/10/9/9/10 |
Final mix (4.76 min, -14.0 LUFS, VO 13.3 dB over music), 3 judge runs: naturalness 8.5 / 8 / 8, all other scores 9-9.5 -> PASS (min 8). Gemini build kept in chN/build_gemini/.

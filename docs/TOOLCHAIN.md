# MoneyPrinterTurbo + production toolchain (CLAUDE.md §17, full text)
**Repo:** https://github.com/harry0703/MoneyPrinterTurbo (MIT; tested at commit 73ad6ac). **Restore:** `bash studio/setup_mpt.sh` (clones into git-ignored `vendor/`, makes `vendor/mpt-venv`, forces `video_source = "local"`). Test clips: `python studio/tools/mpt_testclips.py <dir>`.

**What MPT is:** an automatic "faceless video" pipeline: LLM script → clips from stock sites (Pexels/Pixabay/Coverr) or paid AI text-to-video APIs → edge-tts voice → burned subtitles → bundled MP3 music → MoviePy/ffmpeg assembly with simple transitions (fade, slide, zoom), 9:16 / 16:9 / 1:1, WebUI + CLI batch.

**Verified 16 Dec (`research/mpt_test/`):** MPT `combine_videos` + `generate_video` with `video_source="local"` assembled 3 engine-rendered clips into 1080×1920 and 1920×1080, 30 fps, H.264/AAC, sequential order, FadeIn transitions, subtitles and BGM off. Works with no API keys. Limitation seen in the frames: its 16:9 "cover" fit crops vertical material badly, so landscape videos must be rendered natively at 16:9 (as LONG is).

**Use / don't use (the Absolute rules and §5/§6/§14 win):**
| MPT feature | Gulp Lab use |
|---|---|
| `local` source + `combine_videos` (order, transitions, aspect, codec fallback) | **Allowed:** assembling our own rendered scenes, compilations of published Shorts, alternate aspect versions |
| CLI/WebUI batch, task history | Allowed for local-source assembly jobs |
| LLM title/description/keyword generation | Draft only; final metadata still follows §13/§16 (real vidIQ data, true titles) |
| Pexels/Pixabay/Coverr/aigei stock clips | **Banned** (no stock) |
| WaveSpeed/Seedance/MiniMax/etc. AI video, `openai_image` images | **Banned** (no AI images/video; AI-style videos flopped and needed altered-content labels) |
| edge-tts / Azure voices | **Not used** (voice = Gemini Laomedeia takes or owner VO, §6) |
| Burned subtitles | **Banned** (§5, auto-dubbing) |
| Bundled `resource/songs/*.mp3` | **Banned** (no licence info; music = our MIDI + FluidR3, §7) |
| Zoom/slide "Ken Burns" motion on stills | Never as a substitute for animation |

**Best combination (per stage):** facts/topic → vidIQ + TubeLab free (§16) · script/persona → our `script.py` · voice → Gemini takes + Whisper + listen judge · picture → Skia engine (`engine/chars.py`, parallax, rim light, motion blur, GULP-CAM) · music/SFX → mido + FluidSynth + synthesized SFX · assembly → our `render.py` concat + mux (MPT `local` only when re-cutting finished clips) · QA → `tools/qa.py`, loop check, contact sheets, listen check · metadata → §13/§16 · upload → `yt_upload.py`.
**Character consistency:** characters live in `engine/chars.py` as parametric functions (never rewritten), each with a turnaround sheet (`tools/charsheet_*.py`) checked before use; this is what keeps identity, proportions and colours identical across shots and episodes.
**Not available here yet:** Blender (not installed; `bpy` wheels need Python 3.11, this container has 3.13), GPU, any free text-to-video model. A 3D test needs a Python 3.11 venv + `pip install bpy` first; log the result here before using it in an episode.
**QA rule (unchanged, reinforced):** never call a render professional without looking at its real frames (contact sheet) and listening to the final mix.

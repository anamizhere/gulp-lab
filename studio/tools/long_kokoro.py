"""Re-voice every LONG chapter with Kokoro af_heart (Apache-2.0): one continuous whole-chapter take per chapter, then the normal
judge + split (build.cmd_takes --reuse, no Gemini TTS). Backs the Gemini build up to chN/build_gemini/ first.
python tools/long_kokoro.py [voice] [speed]"""
import os, sys, shutil, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import build
from engine import tts
import soundfile as sf
voice = sys.argv[1] if len(sys.argv) > 1 else "af_heart"; speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
ONLY = sys.argv[3].split(",") if len(sys.argv) > 3 else [f"ch{i}" for i in range(8)]
D = os.path.join(os.path.dirname(__file__), "..", "episodes", "long_deepdive")
def no_tts(*a, **k): raise RuntimeError("Gemini TTS disabled in long_kokoro")
tts.gemini_raw = no_tts
res = {}
for cid in ONLY:
    d = os.path.join(D, cid); b = os.path.join(d, "build")
    if not os.path.exists(os.path.join(d, "build_gemini")): shutil.copytree(b, os.path.join(d, "build_gemini"))
    S = build.load(d, "script"); text = "\n".join(t for _, t, _ in S.LINES)
    p = build.B(d, "takes", "take0.wav"); tts.kokoro_tts(text, p, voice=voice, speed=speed)
    a, sr = sf.read(p); a = build.compress_pauses(a, sr, 0.40, -40); sf.write(p, a, sr)
    ok = build.cmd_takes(d, 1, reuse=True)
    r = json.load(open(os.path.join(b, "takes.json")))[-1]; res[cid] = {"pass": ok, "scores": r.get("scores"), "dur": r.get("dur"), "rej": r.get("rejected"), "missing": r.get("missing")}
    print(cid, res[cid], flush=True)
json.dump(res, open(os.path.join(D, "build", f"kokoro_{voice}_{speed}_{'-'.join(ONLY)}.json"), "w"), indent=1)

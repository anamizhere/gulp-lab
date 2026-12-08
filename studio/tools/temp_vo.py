"""TEMP scratch VO (Kokoro, local) so scenes/cues can be built before the Gemini takes. Never published.
python tools/temp_vo.py ep008  -> episodes/<ep>/build/lines/_whole.wav (overwritten later by `build.py <ep> takes`)."""
import sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from build import ep_dir, load, B
from engine import tts
d = ep_dir(sys.argv[1]); S = load(d, "script"); parts = []
for lid, text, _ in S.LINES:
    p = B(d, "temp", f"{lid}.wav"); tts.kokoro_tts(text, p, speed=1.12); a, sr = sf.read(p)
    idx = np.where(np.abs(a) > 10 ** (-45 / 20))[0]; parts += [a[idx[0]:idx[-1]], np.zeros(int(.22 * sr))]
sf.write(B(d, "lines", "_whole.wav"), np.concatenate(parts), sr); open(B(d, "TEMP_VO"), "w").write("kokoro scratch VO: replace with Gemini takes\n")
print("temp VO", sum(len(x) for x in parts) / sr, "s")

"""Voice audition: render the same 2 lines with several voices -> assets/voice/samples/<kind>_<name>.wav
Usage: python tools/voice_audition.py gemini:Puck kokoro:af_heart ..."""
import sys, os, numpy as np, soundfile as sf, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import tts
LINES = [("This bird just caught a fish… and it won't even chew it.", "Hushed and amazed, like sharing a secret, slight pause after 'fish'."),
         ("Wait for it… the head tips back, and — GULP! Headfirst, in one go.", "Building excitement, short pause before GULP, then a delighted punch on GULP.")]
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "voice", "samples")
def build(voice):
    kind, name = voice.split(":"); parts = []; tmp = tempfile.mkdtemp()
    for i, (t, d) in enumerate(LINES):
        p = f"{tmp}/{i}.wav"
        info = tts.speak(t, d, p, voice)
        a, sr = sf.read(p); parts += [a, np.zeros(int(0.5 * sr))]
    os.makedirs(OUT, exist_ok=True)
    sf.write(f"{OUT}/{kind}_{name}.wav", np.concatenate(parts), sr); print(kind, name, info)
if __name__ == "__main__":
    for v in sys.argv[1:]: build(v)

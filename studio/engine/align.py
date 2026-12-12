"""Word alignment with faster-whisper (MIT). Returns words with start/end per line wav."""
_M = None
def model():
    global _M
    if _M is None:
        from faster_whisper import WhisperModel
        _M = WhisperModel("medium.en", device="cpu", compute_type="int8")
    return _M

def load16k(wav):
    import soundfile as sf, numpy as np
    from scipy.signal import resample_poly
    from math import gcd
    a, sr = sf.read(wav, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    g = gcd(sr, 16000)
    return resample_poly(a, 16000 // g, sr // g).astype("float32")

def words(wav, prompt=None):
    segs, _ = model().transcribe(load16k(wav), word_timestamps=True, beam_size=5, initial_prompt=prompt, vad_filter=False)
    out = []
    for s in segs:
        for w in s.words:
            out.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 3)})
    return out

import re
NUM = {"60": "sixty", "11": "eleven", "3": "three", "0": "zero", "30": "thirty", "5": "five", "2": "two", "1": "one", "10": "ten", "20": "twenty", "40": "forty"}
def norm(t):
    t = t.lower().replace("slow -mo", "slowmo").replace("slo-mo", "slowmo").replace("slow-mo", "slowmo").replace("slo -mo", "slowmo").replace("slow mo", "slowmo")
    t = re.sub(r"\bx\s*-?\s*rays?\b", "xray", t).replace("%", " percent")
    t = re.sub(r"\b74\b", "seventy four", t)
    t = re.sub(r"\b180\b", "a hundred and eighty", t)          # EP11: Whisper writes the spoken number as digits
    t = re.sub(r"\b3\s*\.\s*5\b", "three and a half", t)         # EP10: 'three and a half percent' -> '3.5%' (also split '3' '.5')
    t = re.sub(r"\b150\b", "a hundred and fifty", t)           # EP12: '150 times a minute'
    t = re.sub(r"^\s*,?\s*000\b", "thousand", t)                # EP12: Whisper splits '30,000' into '30' + ',000'
    t = re.sub(r"\b30\s*,\s*000\b", "thirty thousand", t)
    t = re.sub(r"\bgray\b", "grey", t)
    t = re.sub(r"\b(op|gup|golp)\b", "gulp", t)                  # Whisper sometimes hears a short "Gulp!" as "Op"                          # EP15: Whisper uses the US spelling of 'grey'
    ws = re.sub(r"[^a-z0-9 ]", "", t.replace("-", " ").replace("'", "")).split()
    return [NUM.get(w, w) for w in ws]

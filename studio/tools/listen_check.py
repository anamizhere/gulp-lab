"""Listen check: send a mix (wav/mp3) to a Gemini audio-understanding model, get JSON scores 1-10.
Analysis only: Gemini creates nothing. Usage: python listen_check.py file.wav [--context "..."] [--voice-only]"""
import os, sys, json, base64, subprocess, tempfile, time, argparse, requests

MODELS = ["gemini-3.5-flash", "gemini-3.8-flash", "gemini-3-flash-preview", "gemini-3.1-pro-preview", "gemini-3.5-flash-lite"]
KEYS_FULL = ["voice_naturalness", "intelligibility", "music_balance", "sfx_timing", "clipping_harshness"]
KEYS_VOICE = ["voice_naturalness", "intelligibility", "expressiveness", "pacing", "clipping_harshness"]

def _mp3(path):
    tmp = tempfile.mktemp(suffix=".mp3")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "1", "-b:a", "96k", tmp], check=True)
    return open(tmp, "rb").read()

def listen(path, context="", voice_only=False, transcript=None):
    keys = KEYS_VOICE if voice_only else KEYS_FULL
    prompt = ("You are a strict professional audio engineer and YouTube Shorts producer. Listen to this audio "
              + ("(narration only, no music expected). " if voice_only else "(a finished Short's mix: narration, original music, sound effects). ")
              + (f"Context: {context}. " if context else "")
              + (f"Intended script: {transcript}. " if transcript else "")
              + "Score each 1-10 (10 = broadcast quality, 8 = good enough to publish, 5 = clearly amateur): "
              + ", ".join(keys)
              + " (for clipping_harshness, 10 = perfectly clean). Be critical: robotic prosody, odd emphasis, "
                "mispronunciations, music masking words, late/early SFX, harsh highs, clicks all cost points. "
                "Return ONLY JSON: {\"scores\": {...}, \"problems\": [{\"t\": seconds, \"issue\": \"...\"}], "
                "\"heard_text\": \"...\", \"summary\": \"one sentence\"}")
    body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(_mp3(path)).decode()}},
                                    {"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
    last = None
    for m in MODELS:
        for a in range(3):
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                              headers={"x-goog-api-key": os.environ[os.environ.get("GULP_KEY", "GEMINI_API_KEY_2")]}, json=body, timeout=300)
            if r.status_code == 200:
                try:
                    txt = r.json()["candidates"][0]["content"]["parts"][-1]["text"]
                    s = txt[txt.find("{"):txt.rfind("}") + 1]
                    res = json.loads(s)
                    res["model"] = m
                    sc = res.get("scores", {})
                    res["min"] = min(sc.values()) if sc else 0
                    res["pass"] = res["min"] >= 8
                    return res
                except Exception as e:
                    last = f"{m}: parse {e}"
            else:
                last = f"{m}: {r.status_code} {r.text[:200]}"
                if r.status_code in (400, 404) or (r.status_code in (429, 503) and a >= 2):
                    break
            time.sleep(6 * (a + 1))
    raise RuntimeError(last)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--context", default="")
    ap.add_argument("--voice-only", action="store_true"); ap.add_argument("--transcript")
    a = ap.parse_args()
    res = listen(a.file, a.context, a.voice_only, a.transcript)
    print(json.dumps(res, indent=1, ensure_ascii=False))

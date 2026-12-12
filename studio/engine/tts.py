"""Voice: Gemini TTS (directed delivery) with Kokoro af_heart fallback.
Gemini output = 24 kHz 16-bit mono PCM (base64) -> wav. Key: GEMINI_API_KEY_2 (TTS + listen checks only)."""
import os, base64, time, wave, json, requests
import numpy as np

TTS_MODELS = ["gemini-3.1-flash-tts-preview", "gemini-2.5-pro-preview-tts", "gemini-2.5-flash-preview-tts", "gemini-3.8-flash-tts"]  # 3.8 tends to read the direction aloud: last
DEFAULT_VOICE = os.environ.get("GULP_VOICE", "gemini:Laomedeia")  # owner pick pending (8 Dec): Laomedeia | Achird | kokoro:af_heart
STYLE = "warm, playful, natural storyteller"

def _key():
    """Each episode session uses ONE key (owner decision 9 Dec): set GULP_KEY=GEMINI_API_KEY_3 (etc.) for the session; default _2."""
    return os.environ[os.environ.get("GULP_KEY", "GEMINI_API_KEY_2")]

def write_wav(path, pcm16, sr=24000):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm16)

def gemini_tts(text, direction, voice, out_wav, models=TTS_MODELS, retries=3):
    d = direction.rstrip(". ")
    prompt = f"Say in a {STYLE} voice ({d[0].lower() + d[1:]}): {text}"
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    last = None
    for model in models:
        for a in range(retries):
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                              headers={"x-goog-api-key": _key()}, json=body, timeout=180)
            if r.status_code == 200:
                try:
                    part = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                    pcm = base64.b64decode(part["data"])
                    sr = 24000
                    mt = part.get("mimeType", "")
                    if "rate=" in mt:
                        sr = int(mt.split("rate=")[1].split(";")[0])
                    write_wav(out_wav, pcm, sr)
                    return {"model": model, "voice": voice, "sr": sr}
                except (KeyError, IndexError) as e:
                    last = f"{model}: bad response {str(r.text)[:200]}"
            else:
                last = f"{model}: {r.status_code} {r.text[:200]}"
                if r.status_code in (400, 404):
                    break
            time.sleep(4 * (a + 1))
    raise RuntimeError(f"Gemini TTS failed: {last}")

_KOKORO = None
def kokoro_tts(text, out_wav, voice="af_heart", speed=1.0):
    global _KOKORO
    from kokoro import KPipeline
    if _KOKORO is None:
        _KOKORO = KPipeline(lang_code="a")
    chunks = [a for _, _, a in _KOKORO(text, voice=voice, speed=speed)]
    audio = np.concatenate([np.asarray(c) for c in chunks]).astype(np.float32)
    pcm = (np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes()
    write_wav(out_wav, pcm, 24000)
    return {"model": "kokoro", "voice": voice, "sr": 24000}

def verify(text, wav):
    """Whisper the take; reject if it says extra words (prompt read aloud) or misses many."""
    from engine import align
    heard = align.norm(" ".join(w["w"] for w in align.words(wav)))
    want = align.norm(text)
    import difflib
    r = difflib.SequenceMatcher(None, want, heard).ratio()
    return r >= 0.8 and len(heard) <= len(want) + 2, " ".join(heard), r

def speak(text, direction, out_wav, voice=DEFAULT_VOICE, tries=4):
    """voice = 'gemini:<Name>' or 'kokoro:<name>'. Every Gemini take is verified with Whisper;
    bad takes are retried (rotating models), then Kokoro fallback."""
    kind, name = voice.split(":", 1)
    if kind == "gemini":
        for i in range(tries):
            models = TTS_MODELS[i % len(TTS_MODELS):] + TTS_MODELS[:i % len(TTS_MODELS)]
            try:
                info = gemini_tts(text, direction, name, out_wav, models=models)
            except Exception as e:
                print("  ! Gemini TTS error:", str(e)[:120]); continue
            ok, heard, r = verify(text, out_wav)
            if ok:
                info["heard"] = heard; return info
            print(f"  ! take rejected ({info['model']}, match {r:.2f}): {heard[:80]}")
        print("  ! Gemini failed verification, Kokoro fallback")
        return kokoro_tts(text, out_wav)
    return kokoro_tts(text, out_wav, voice=name)


def director_prompt(S):
    """Structured director's prompt (audio profile, scene, notes, transcript with inline tags).
    Per-episode PERSONA/SCENE/NOTES in script.py keep every episode's performance different (no template voice)."""
    tags = getattr(S, "TAGS", {})
    lines = []
    for lid, text, note in S.LINES:
        t = tags.get(lid)
        lines.append((f"[{t}] " if t else "") + text)
    return ("# AUDIO PROFILE\n" + S.PERSONA.strip() + "\n\n## THE SCENE\n" + S.SCENE.strip() +
            "\n\n### DIRECTOR'S NOTES\n" + S.NOTES.strip() +
            "\nRead ONLY the transcript below. Never read headings, notes or bracketed tags aloud." +
            "\n\n#### TRANSCRIPT\n" + "\n".join(lines))

def _cap_check(model):
    """Optional hard cap on TTS HTTP requests (all models, retries included): set GULP_TTS_CAP=<n> and GULP_TTS_LOG=<file>.
    Each request appends one line to the log; once n lines exist, no further request is sent."""
    cap, log = os.environ.get("GULP_TTS_CAP"), os.environ.get("GULP_TTS_LOG")
    if not cap or not log: return
    n = sum(1 for _ in open(log)) if os.path.exists(log) else 0
    if n >= int(cap): raise RuntimeError(f"TTS request cap reached ({n}/{cap})")
    with open(log, "a") as f: f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {model}\n")

def gemini_raw(prompt, voice, out_wav, models=TTS_MODELS, temperature=1.0):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "temperature": temperature,
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    last = None
    for model in models:
        for a in range(3):
            _cap_check(model)
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                              headers={"x-goog-api-key": _key()}, json=body, timeout=240)
            if r.status_code == 200:
                try:
                    part = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                    mt = part.get("mimeType", ""); sr = int(mt.split("rate=")[1].split(";")[0]) if "rate=" in mt else 24000
                    write_wav(out_wav, base64.b64decode(part["data"]), sr); return {"model": model, "voice": voice, "sr": sr}
                except (KeyError, IndexError):
                    last = f"{model}: bad response {r.text[:150]}"
            else:
                last = f"{model}: {r.status_code}"
                if r.status_code in (400, 404, 429): break
            time.sleep(5 * (a + 1))
    raise RuntimeError(f"Gemini TTS failed: {last}")

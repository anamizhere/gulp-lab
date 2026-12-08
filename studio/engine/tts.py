"""Voice: Gemini TTS (directed delivery) with Kokoro af_heart fallback.
Gemini output = 24 kHz 16-bit mono PCM (base64) -> wav. Key: GEMINI_API_KEY_2 (TTS + listen checks only)."""
import os, base64, time, wave, json, requests
import numpy as np

TTS_MODELS = ["gemini-3.8-flash-tts", "gemini-2.5-pro-preview-tts", "gemini-2.5-flash-preview-tts"]
DEFAULT_VOICE = os.environ.get("GULP_VOICE", "gemini:Laomedeia")  # owner pick pending (8 Dec): Laomedeia | Achird | kokoro:af_heart
STYLE = ("You are the narrator of a fun animal-science Short. Natural, warm, playful storyteller, "
         "not an announcer. Conversational American English, varied pitch, tiny smile in the voice. ")

def _key():
    return os.environ["GEMINI_API_KEY_2"]

def write_wav(path, pcm16, sr=24000):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm16)

def gemini_tts(text, direction, voice, out_wav, models=TTS_MODELS, retries=3):
    prompt = f"{STYLE}Delivery: {direction}\nSay exactly this line and nothing else:\n{text}"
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

def speak(text, direction, out_wav, voice=DEFAULT_VOICE):
    """voice = 'gemini:<Name>' or 'kokoro:<name>'. Falls back to Kokoro if Gemini fails."""
    kind, name = voice.split(":", 1)
    if kind == "gemini":
        try:
            return gemini_tts(text, direction, name, out_wav)
        except Exception as e:
            print("  ! Gemini TTS failed, Kokoro fallback:", str(e)[:120])
            return kokoro_tts(text, out_wav)
    return kokoro_tts(text, out_wav, voice=name)

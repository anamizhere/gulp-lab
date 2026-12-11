"""Run `build.py <ep> takes N` with TTS restricted to gemini-3.1-flash-tts-preview and a hard cap on TTS HTTP requests
(shared-key quota slots). python tools/takes_capped.py ep009 4 --cap 5"""
import sys, os, functools, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import tts
import build
ep, n = sys.argv[1], int(sys.argv[2]); cap = int(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 5
MODEL = "gemini-3.1-flash-tts-preview"; used = [0]; _post = requests.post
def post(url, *a, **k):
    if "tts" in url:
        if MODEL not in url: raise RuntimeError("blocked: non-assigned TTS model")
        if used[0] >= cap: raise RuntimeError(f"TTS request cap {cap} reached")
        used[0] += 1; print(f"[tts request {used[0]}/{cap}]", flush=True)
    return _post(url, *a, **k)
requests.post = post
tts.gemini_raw = functools.partial(tts.gemini_raw, models=[MODEL])
tts.TTS_MODELS[:] = [MODEL]
build.cmd_takes(build.ep_dir(ep), n, reuse="--reuse" in sys.argv)
print("TTS requests used:", used[0])

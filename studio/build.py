"""Gulp Lab v2 build tool.
python studio/build.py <ep> tts [L3 L5] | align | timeline | still T.. | sheet | audio [--report] | listen | render | mux | thumb | lint | all
python studio/build.py doctor"""
import sys, os, json, importlib.util, subprocess, shutil, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EPS = os.path.join(HERE, "episodes"); OUT = os.path.join(HERE, "out")

def ep_dir(ep):
    for d in sorted(os.listdir(EPS)):
        if d.startswith(ep): return os.path.join(EPS, d)
    sys.exit(f"no episode {ep}")

def load(d, name):
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(d)}_{name}", os.path.join(d, f"{name}.py"))
    m = importlib.util.module_from_spec(spec); sys.path.insert(0, d); spec.loader.exec_module(m); return m

def B(d, *p):
    x = os.path.join(d, "build", *p); os.makedirs(os.path.dirname(x), exist_ok=True); return x

def cmd_tts(d, only):
    from engine import tts
    S = load(d, "script"); voice = getattr(S, "VOICE", tts.DEFAULT_VOICE)
    for lid, text, note in S.LINES:
        if only and lid not in only: continue
        info = tts.speak(text, note, B(d, "lines", f"{lid}.wav"), voice)
        print(lid, info["model"], info["voice"])

def cmd_align(d):
    from engine import align
    import soundfile as sf, numpy as np
    S = load(d, "script"); res = {}
    for lid, text, note in S.LINES:
        p = B(d, "lines", f"{lid}.wav")
        a, sr = sf.read(p)
        # trim leading/trailing silence (-45 dB)
        env = np.abs(a) > 10 ** (-45 / 20); idx = np.where(env)[0]
        s0, s1 = max(0, idx[0] - int(0.03 * sr)), min(len(a), idx[-1] + int(0.06 * sr))
        sf.write(B(d, "lines", f"{lid}_trim.wav"), a[s0:s1], sr)
        ws = align.words(B(d, "lines", f"{lid}_trim.wav"))
        heard = " ".join(w["w"] for w in ws)
        ok = align.norm(heard) == align.norm(text)
        res[lid] = {"text": text, "heard": heard, "match": ok, "dur": round((s1 - s0) / sr, 3), "words": ws}
        print(f"{lid} {'OK ' if ok else 'DIFF'} {res[lid]['dur']:.2f}s | {heard}")
    json.dump(res, open(B(d, "align.json"), "w"), indent=1)

def cmd_timeline(d):
    import soundfile as sf, numpy as np
    S = load(d, "script"); A = json.load(open(B(d, "align.json")))
    gaps = getattr(S, "GAPS", {}); t = getattr(S, "LEAD_IN", 0.12); sr = 24000
    lines, words, chunks = {}, [], []
    for lid, text, note in S.LINES:
        a, sr = sf.read(B(d, "lines", f"{lid}_trim.wav"))
        lines[lid] = {"s": round(t, 3), "e": round(t + len(a) / sr, 3), "text": text}
        for i, w in enumerate(A[lid]["words"]):
            words.append({"line": lid, "i": i, "w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)})
        chunks.append((t, a)); t += len(a) / sr + gaps.get(lid, 0.22)
    end = getattr(S, "END", None) or round(t - gaps.get(S.LINES[-1][0], 0.22) + getattr(S, "TAIL", 0.5), 2)
    end = round(round(end * 30) / 30, 4)
    vo = np.zeros(int(end * sr) + sr)
    for t0, a in chunks:
        i = int(t0 * sr); vo[i:i + len(a)] += a[: len(vo) - i]
    sf.write(B(d, "vo.wav"), vo[: int(end * sr)], sr)
    TL = {"end": end, "frames": int(round(end * 30)), "lines": lines, "words": words}
    json.dump(TL, open(B(d, "timeline.json"), "w"), indent=1)
    for lid, L in lines.items(): print(f"{lid} {L['s']:6.2f}-{L['e']:6.2f}  {L['text']}")
    print(f"END {end}s  frames {TL['frames']}")
    if not 25 <= end <= 35: print("!! END outside 25-35 s")

def frame_fn(d):
    from engine import render
    return render.episode_frame(d, load)

def cmd_still(d, ts, name="still"):
    from engine import render
    f = frame_fn(d); paths = []
    for t in ts:
        p = os.path.join(OUT, "stills", f"{os.path.basename(d)}_{name}_{t:05.2f}.png"); os.makedirs(os.path.dirname(p), exist_ok=True)
        render.save_png(f(float(t)), p); paths.append(p)
    print("\n".join(paths)); return paths

def cmd_sheet(d, ts=None, cols=4):
    from engine import render
    TL = json.load(open(B(d, "timeline.json")))
    if not ts:
        S = load(d, "scenes"); ts = getattr(S, "SHEET_TIMES", None) or [round(TL["end"] * k / 8, 2) for k in range(8)]
    p = os.path.join(OUT, f"{os.path.basename(d)}_sheet.png")
    render.contact_sheet(frame_fn(d), ts, p, cols=cols); print(p)

def cmd_render(d, workers=4):
    from engine import render
    TL = json.load(open(B(d, "timeline.json")))
    render.render_video(d, TL["frames"], B(d, "video.mp4"), workers=workers); print(B(d, "video.mp4"))

def cmd_audio(d, report):
    from engine import mix
    C = load(d, "cues"); TL = json.load(open(B(d, "timeline.json")))
    st = mix.build_mix(d, C, TL, B(d, "mix.wav"), report=report); print(st)

def cmd_listen(d):
    from tools import listen_check
    S = load(d, "script"); txt = " ".join(t for _, t, _ in S.LINES)
    r = listen_check.listen(B(d, "mix.wav"), context=f"finished YouTube Short mix, '{S.TITLE}'", transcript=txt)
    json.dump(r, open(B(d, "listen.json"), "w"), indent=1)
    print(json.dumps(r["scores"]), "min", r["min"], r["model"], "PASS" if r["pass"] else "FAIL")
    for p in r.get("problems", [])[:8]: print("  ", p)

def cmd_mux(d):
    ep = os.path.basename(d); os.makedirs(OUT, exist_ok=True); out = os.path.join(OUT, f"{ep}.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", B(d, "video.mp4"), "-i", B(d, "mix.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)
    pr = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames,r_frame_rate,width,height",
                         "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    ln = subprocess.run(["ffmpeg", "-i", out, "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True).stderr
    il = [l for l in ln.splitlines() if "Input Integrated" in l or "Input True Peak" in l]
    TL = json.load(open(B(d, "timeline.json")))
    print(out, "| video", pr, "| expected frames", TL["frames"], "|", " ".join(x.strip() for x in il))

def cmd_thumb(d):
    from engine import render
    T = load(d, "thumbnail"); p = os.path.join(OUT, f"{os.path.basename(d)}_thumbnail.png")
    render.save_png(T.draw(), p); print(p)

def cmd_lint(d):
    from tools import lint_upload
    p = os.path.join(OUT, f"{os.path.basename(d)}_upload.md"); ok = lint_upload.lint(p); print("LINT", "PASS" if ok else "FAIL")
    return ok

def cmd_loop(d):
    from engine import render
    import numpy as np
    TL = json.load(open(B(d, "timeline.json"))); f = frame_fn(d)
    a = render.to_np(f(0.0)).astype(float); b = render.to_np(f(TL["frames"] / 30.0)).astype(float); c = render.to_np(f((TL["frames"] - 1) / 30.0)).astype(float)
    d0 = np.abs(a - b).mean(); d1 = np.abs(a - c).mean()
    # neighbour-frame motion elsewhere, for comparison: the seam should look like any other frame step
    e = render.to_np(f(1 / 30.0)).astype(float); dn = np.abs(a - e).mean()
    ok = d0 < 1.0 and d1 <= max(2.5 * dn, 6.0)
    json.dump({"end_vs_0": round(d0, 3), "last_vs_0": round(d1, 3), "f1_vs_0": round(dn, 3), "pass": bool(ok)}, open(B(d, "loop.json"), "w"))
    print(f"loop: f(END)~f(0) {d0:.2f} | f(N-1)->f(0) step {d1:.2f} vs f(0)->f(1) step {dn:.2f} -> {'PASS' if ok else 'FAIL'}")

def doctor():
    for b in ["ffmpeg", "fluidsynth"]: print(b, bool(shutil.which(b)))
    for m in ["skia", "numpy", "mido", "soundfile", "pyloudnorm", "faster_whisper", "kokoro"]:
        try: __import__(m); print(m, "ok")
        except Exception as e: print(m, "MISSING", e)
    print("sf2", os.path.exists(os.path.join(HERE, "assets", "sf2", "FluidR3_GM.sf2")) or os.path.exists("/usr/share/sounds/sf2/FluidR3_GM.sf2"))
    for k in ["GEMINI_API_KEY_2", "YT_CLIENT_ID", "YT_REFRESH_TOKEN_Gulp"]: print(k, "set" if os.environ.get(k) else "MISSING")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "doctor": doctor(); sys.exit()
    d, c, rest = ep_dir(a[0]), a[1], a[2:]
    t0 = time.time()
    if c == "tts": cmd_tts(d, rest)
    elif c == "align": cmd_align(d)
    elif c == "timeline": cmd_timeline(d)
    elif c == "still": cmd_still(d, [float(x) for x in rest])
    elif c == "sheet": cmd_sheet(d, [float(x) for x in rest] or None)
    elif c == "audio": cmd_audio(d, "--report" in rest)
    elif c == "listen": cmd_listen(d)
    elif c == "render": cmd_render(d)
    elif c == "mux": cmd_mux(d)
    elif c == "thumb": cmd_thumb(d)
    elif c == "lint": cmd_lint(d)
    elif c == "loop": cmd_loop(d)
    elif c == "qa":
        from tools import qa; qa.run(os.path.basename(d)[:5])
    elif c == "all":
        for step in ["tts", "align", "timeline", "audio", "render", "mux", "sheet", "listen", "loop", "lint"]:
            print(f"== {step}")
            {"tts": lambda: cmd_tts(d, []), "align": lambda: cmd_align(d), "timeline": lambda: cmd_timeline(d),
             "audio": lambda: cmd_audio(d, True), "render": lambda: cmd_render(d), "mux": lambda: cmd_mux(d),
             "sheet": lambda: cmd_sheet(d), "listen": lambda: cmd_listen(d), "loop": lambda: cmd_loop(d), "lint": lambda: cmd_lint(d)}[step]()
    else: sys.exit(__doc__)
    print(f"[{c} {time.time()-t0:.1f}s]")

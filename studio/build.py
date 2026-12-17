"""Gulp Lab v2 build tool.
python studio/build.py <ep> tts [L3 L5] | align | timeline | still T.. | sheet | audio [--report] | listen | render | mux | thumb | lint | all
python studio/build.py doctor"""
import sys, os, json, importlib.util, subprocess, shutil, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EPS = os.path.join(HERE, "episodes"); OUT = os.path.join(HERE, "out")

def ep_dir(ep):
    if os.path.isdir(ep) and os.path.exists(os.path.join(ep, "script.py")): return os.path.abspath(ep)   # LONG chapter folders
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

def cmd_tts_whole(d, tries=4, reuse=False):
    """One directed take of the whole script, split into lines by Whisper word times (more natural flow, consistent voice)."""
    from engine import tts, align
    import soundfile as sf, numpy as np, difflib
    S = load(d, "script"); kind, voice = os.environ.get("GULP_VOICE") or getattr(S, "VOICE", tts.DEFAULT_VOICE), None
    kind, voice = kind.split(":")
    full = "\n".join(t for _, t, _ in S.LINES)
    style = getattr(S, "WHOLE_STYLE", "an upbeat, fast-paced YouTube Short narrator: warm, playful and natural, about 175 words per minute, tight pauses")
    want = [(lid, align.norm(t)) for lid, t, _ in S.LINES]
    flat = [w for _, ws in want for w in ws]
    for k in range(tries):
        p = B(d, "lines", "_whole.wav")
        models = tts.TTS_MODELS[k % 2:] + tts.TTS_MODELS[:k % 2]
        if reuse and os.path.exists(p): info = {"model": "reused"}
        else:
            try: info = tts.gemini_tts(full, style, voice, p, models=models)
            except Exception as e: print("tts error", str(e)[:100]); continue
        ws = align.words(p); heard = [align.norm(w["w"]) for w in ws]
        hw = [h[0] if h else "" for h in heard]
        sm = difflib.SequenceMatcher(None, flat, hw); r = sm.ratio()
        print(f"take {k}: {info['model']} match {r:.2f} dur {ws[-1]['e']:.1f}s")
        if r < 0.85: continue
        mp = {a: b for blk in sm.get_matching_blocks() for a, b in zip(range(blk.a, blk.a + blk.size), range(blk.b, blk.b + blk.size))}
        a, sr = sf.read(p); idx = 0; bounds = []
        for lid, wl in want:
            i0, i1 = idx, idx + len(wl) - 1; idx += len(wl)
            js = [mp[i] for i in range(i0, i1 + 1) if i in mp]
            if not js: break
            bounds.append((lid, ws[min(js)]["s"], ws[max(js)]["e"]))
        if len(bounds) != len(want): print("could not map all lines"); continue
        for n, (lid, s, e) in enumerate(bounds):
            prev_e = bounds[n - 1][2] if n else 0; next_s = bounds[n + 1][1] if n + 1 < len(bounds) else len(a) / sr
            cs = max((prev_e + s) / 2, s - 0.12); ce = min((e + next_s) / 2, e + 0.45)
            sf.write(B(d, "lines", f"{lid}.wav"), a[int(cs * sr):int(ce * sr)], sr)
        print("split into", len(bounds), "lines"); return True
    return False

def heard_tokens(ws):
    """Flatten Whisper words into normalised tokens (each keeps its word's timing); merges 'x' + 'ray' -> 'xray'."""
    from engine import align
    toks = []
    for w in ws:
        for t in align.norm(w["w"]) or [""]: toks.append((t, w))
    out = []
    for t, w in toks:
        if out and out[-1][0] == "x" and t == "ray": out[-1] = ("xray", {**out[-1][1], "e": w["e"]}); continue
        if out and out[-1][0] == "sea" and t == "water": out[-1] = ("seawater", {**out[-1][1], "e": w["e"]}); continue
        if t == "freshwater": out += [("fresh", w), ("water", w)]; continue      # Whisper spelling of 'fresh water'
        if out and out[-1][0] == "three" and w["w"].strip().startswith(".5"): out += [("and", w), ("a", w), ("half", w)]; continue   # '3' '.5' = three and a half
        out.append((t, w))
    return [t for t, _ in out], [w for _, w in out]

KOKORO_SPEEDS = [0.86, 0.84, 0.88, 0.85, 0.83]   # 17 Dec: 0.92 gave END 23.6 s on EP19 (<25)
def cmd_takes(d, n=4, reuse=False):
    """Several directed whole-script takes -> Whisper coverage check -> listen-judge scores -> best take is split into lines,
    keeping its natural gaps (build/gaps.json). Log: build/takes.json."""
    from engine import tts, align
    from tools import listen_check
    import soundfile as sf, numpy as np, difflib
    S = load(d, "script"); kind, voice = os.environ.get("GULP_VOICE") or getattr(S, "VOICE", tts.DEFAULT_VOICE), None
    kind, voice = kind.split(":")
    prompt = tts.director_prompt(S); open(B(d, "takes", "prompt.txt"), "w").write(prompt)
    want = [(lid, align.norm(t)) for lid, t, _ in S.LINES]; flat = [w for _, ws in want for w in ws]
    log = []
    for k in range(n):
        p = B(d, "takes", f"take{k}.wav")
        if reuse and os.path.exists(p): info = {"model": "reused"}
        else:
            try:
                if kind == "kokoro":   # owner 16 Dec: Kokoro af_heart default; vary speed per take
                    sp = KOKORO_SPEEDS[k % len(KOKORO_SPEEDS)]
                    info = tts.kokoro_tts(" ".join(t for _, t, _ in S.LINES), p, voice=voice, speed=sp); info["model"] = f"kokoro:{voice}@{sp}"
                else: info = tts.gemini_raw(prompt, voice, p, temperature=1.0)
            except Exception as e: print("tts error", str(e)[:120]); continue
            # pauses: keep the performance, only trim dead air > 0.40 s
            a, sr = sf.read(p); a = compress_pauses(a, sr, 0.40, -40); sf.write(p, a, sr)
        a, sr = sf.read(p)
        mp_cap = getattr(S, "TAKE_MAX_PAUSE", 0.40)
        if mp_cap < 0.40: a = compress_pauses(a, sr, mp_cap, -40); sf.write(p, a, sr)   # tighter beats, same performance
        hw, ws = heard_tokens(align.words(p))
        sm = difflib.SequenceMatcher(None, flat, hw); M = sum(b.size for b in sm.get_matching_blocks())
        cov, extra = M / len(flat), len(hw) - M
        rec = {"take": k, "model": info["model"], "dur": round(len(a) / sr, 2), "coverage": round(cov, 3), "extra_words": extra}
        # per-line check: every MUST_SAY word heard, and at most 1 missing word per line
        mp_ = {x: y for blk in sm.get_matching_blocks() for x, y in zip(range(blk.a, blk.a + blk.size), range(blk.b, blk.b + blk.size))}
        must = getattr(S, "MUST_SAY", {}); i0 = 0; miss = []
        for lid, wl in want:
            got = [flat[i] for i in range(i0, i0 + len(wl)) if i in mp_]; i0 += len(wl)
            lost = [w for w in wl if w not in got]
            if len(lost) > 1 or any(m in lost for m in must.get(lid, [])): miss.append((lid, lost))
        if miss: rec["missing"] = miss
        if cov < 0.95 or extra > 4 or miss or not getattr(S, "TAKE_LEN", (23.0, 34.5))[0] <= len(a) / sr <= getattr(S, "TAKE_LEN", (23.0, 34.5))[1]:
            rec["rejected"] = "words/length"; print(rec); log.append(rec); continue
        try:
            r = listen_check.listen(p, context=getattr(S, "JUDGE_CONTEXT", f"narration take for a YouTube Short, '{S.TITLE}'") + f". Persona: {S.PERSONA.strip()[:200]}",
                                    voice_only=True, transcript=" ".join(t for _, t, _ in S.LINES))
            rec.update(scores=r["scores"], judge=r["model"], problems=r.get("problems", [])[:4])
            sc = r["scores"]; rec["score"] = round(sum(sc.values()) / len(sc) + min(sc.values()) * .5 + sc.get("voice_naturalness", 0) * .5, 2)
        except Exception as e: rec["judge_error"] = str(e)[:100]; rec["score"] = 0
        print({k_: rec[k_] for k_ in rec if k_ != "problems"}); log.append(rec)
    json.dump(log, open(B(d, "takes.json"), "w"), indent=1)
    good = [r for r in log if "rejected" not in r and r.get("scores") and min(r["scores"].values()) >= 8]
    if not good: print("no take passed (all scores >= 8 required)"); return False
    best = max(good, key=lambda r: r["score"]); print("BEST take", best["take"], best["scores"])
    p = B(d, "takes", f"take{best['take']}.wav"); shutil.copy(p, B(d, "lines", "_whole.wav"))
    a, sr = sf.read(p); hw, ws = heard_tokens(align.words(p))
    sm = difflib.SequenceMatcher(None, flat, hw)
    mp = {x: y for blk in sm.get_matching_blocks() for x, y in zip(range(blk.a, blk.a + blk.size), range(blk.b, blk.b + blk.size))}
    idx = 0; bounds = []
    for lid, wl in want:
        js = [mp[i] for i in range(idx, idx + len(wl)) if i in mp]; idx += len(wl)
        bounds.append((lid, ws[min(js)]["s"], ws[max(js)]["e"]))
    gaps = {}
    for i, (lid, s0, e0) in enumerate(bounds):
        prev_e = bounds[i - 1][2] if i else 0; next_s = bounds[i + 1][1] if i + 1 < len(bounds) else len(a) / sr
        cs = max((prev_e + s0) / 2, s0 - 0.12); ce = min((e0 + next_s) / 2, e0 + 0.45)
        sf.write(B(d, "lines", f"{lid}.wav"), a[int(cs * sr):int(ce * sr)], sr)
        if i + 1 < len(bounds): gaps[lid] = round(min(0.40, max(0.12, next_s - e0)), 3)
    json.dump(gaps, open(B(d, "gaps.json"), "w")); print("natural gaps", gaps)
    return True

def compress_pauses(a, sr, max_gap=0.22, thr_db=-38):
    import numpy as np
    fr = int(.01 * sr); n = len(a) // fr
    e = np.array([np.sqrt((a[i * fr:(i + 1) * fr] ** 2).mean()) for i in range(n)]) > 10 ** (thr_db / 20)
    out = []; run = 0; keep = int(max_gap / .01)
    for i in range(n):
        if e[i]: run = 0; out.append(a[i * fr:(i + 1) * fr])
        else:
            run += 1
            if run <= keep: out.append(a[i * fr:(i + 1) * fr])
    return np.concatenate(out) if out else a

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
        a = compress_pauses(a[s0:s1], sr, getattr(S, "MAX_PAUSE", 0.22)); s0, s1 = 0, len(a)
        fade = min(len(a), int(.008 * sr)); a[:fade] *= np.linspace(0, 1, fade); a[-fade:] *= np.linspace(1, 0, fade)
        sf.write(B(d, "lines", f"{lid}_trim.wav"), a, sr)
        ws = align.words(B(d, "lines", f"{lid}_trim.wav"))
        heard = " ".join(w["w"] for w in ws)
        import difflib
        ok = align.norm(heard) == align.norm(text) or difflib.SequenceMatcher(None, align.norm(heard), align.norm(text)).ratio() >= .85
        res[lid] = {"text": text, "heard": heard, "match": ok, "dur": round((s1 - s0) / sr, 3), "words": ws}
        print(f"{lid} {'OK ' if ok else 'DIFF'} {res[lid]['dur']:.2f}s | {heard}")
    json.dump(res, open(B(d, "align.json"), "w"), indent=1)

def script_words(text, heard):
    """Script wording with Whisper timing: align normalised tokens, interpolate unmatched words."""
    from engine import align
    import difflib
    toks = text.replace("...", "... ").split()
    tn = [(align.norm(x) or [""])[0] for x in toks]
    hn = [(align.norm(w["w"]) or [""])[0] for w in heard]
    sm = difflib.SequenceMatcher(None, tn, hn)
    mp = {a: b for blk in sm.get_matching_blocks() for a, b in zip(range(blk.a, blk.a + blk.size), range(blk.b, blk.b + blk.size))}
    out = []
    t0 = heard[0]["s"] if heard else 0; t1 = heard[-1]["e"] if heard else 1
    for i, tok in enumerate(toks):
        if i in mp: s, e = heard[mp[i]]["s"], heard[mp[i]]["e"]
        else:
            prev = max([j for j in mp if j < i], default=None); nxt = min([j for j in mp if j > i], default=None)
            ps = heard[mp[prev]]["e"] if prev is not None else t0; ns = heard[mp[nxt]]["s"] if nxt is not None else t1
            lo = prev if prev is not None else -1; hi = nxt if nxt is not None else len(toks)
            k = (i - lo) / (hi - lo); s = ps + (ns - ps) * (k - 0.5 / (hi - lo)); e = s + (ns - ps) / (hi - lo)
        out.append({"w": tok, "s": s, "e": e})
    return out

def cmd_timeline_whole(d, S):
    """WHOLE_VO: the chosen take is the VO, untouched (one continuous performance, no re-stitched lines).
    Line/word times come from Whisper on that take (script wording, Whisper timing)."""
    from engine import align
    import soundfile as sf, numpy as np, difflib
    p = B(d, "lines", "_whole.wav"); a, sr = sf.read(p)
    env = np.abs(a) > 10 ** (-45 / 20); idx = np.where(env)[0]
    a = a[max(0, idx[0] - int(.03 * sr)): idx[-1] + int(.08 * sr)]
    lead = getattr(S, "LEAD_IN", 0.12); tail = getattr(S, "TAIL", 0.5)
    end = round(round((lead + len(a) / sr + tail) * 30) / 30, 4)
    vo = np.zeros(int(end * sr)); i = int(lead * sr); vo[i:i + len(a)] = a[:len(vo) - i]
    sf.write(B(d, "vo.wav"), vo, sr); sf.write(B(d, "lines", "_whole_trim.wav"), a, sr)
    hw, ws = heard_tokens(align.words(B(d, "lines", "_whole_trim.wav")))
    want = [(lid, align.norm(t)) for lid, t, _ in S.LINES]; flat = [w for _, x in want for w in x]
    sm = difflib.SequenceMatcher(None, flat, hw)
    mp = {x: y for blk in sm.get_matching_blocks() for x, y in zip(range(blk.a, blk.a + blk.size), range(blk.b, blk.b + blk.size))}
    lines, words, k = {}, [], 0; res = {}
    for lid, text, note in S.LINES:
        n = len(want[[w[0] for w in want].index(lid)][1]); js = [mp[i] for i in range(k, k + n) if i in mp]; k += n
        s0, e0 = ws[min(js)]["s"], ws[max(js)]["e"]
        heard = [dict(ws[j], w=hw[j]) for j in sorted(set(js))]
        lines[lid] = {"s": round(lead + s0, 3), "e": round(lead + e0, 3), "text": text}
        for i_, w in enumerate(script_words(text, heard)):
            words.append({"line": lid, "i": i_, "w": w["w"], "s": round(lead + w["s"], 3), "e": round(lead + w["e"], 3)})
        res[lid] = {"text": text, "heard": " ".join(h["w"] for h in heard), "match": len(js) >= n - 1, "coverage": round(len(js) / n, 2)}
    json.dump(res, open(B(d, "align.json"), "w"), indent=1)
    TL = {"end": end, "frames": int(round(end * 30)), "lines": lines, "words": words, "whole_vo": True}
    json.dump(TL, open(B(d, "timeline.json"), "w"), indent=1)
    for lid, L in lines.items(): print(f"{lid} {L['s']:6.2f}-{L['e']:6.2f} cov {res[lid]['coverage']}  {L['text']}")
    print(f"END {end}s  frames {TL['frames']} (whole-take VO)")
    if not 25 <= end <= 35: print("!! END outside 25-35 s")

def cmd_timeline(d):
    import soundfile as sf, numpy as np
    S = load(d, "script")
    if getattr(S, "WHOLE_VO", False): return cmd_timeline_whole(d, S)
    A = json.load(open(B(d, "align.json")))
    gaps = getattr(S, "GAPS", {}); t = getattr(S, "LEAD_IN", 0.12); sr = 24000
    if os.path.exists(B(d, "gaps.json")): gaps = {**json.load(open(B(d, "gaps.json"))), **gaps}   # natural gaps from the chosen take
    lines, words, chunks = {}, [], []
    for lid, text, note in S.LINES:
        a, sr = sf.read(B(d, "lines", f"{lid}_trim.wav"))
        lines[lid] = {"s": round(t, 3), "e": round(t + len(a) / sr, 3), "text": text}
        for i, w in enumerate(script_words(text, A[lid]["words"])):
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
    render.contact_sheet(frame_fn(d), ts, p, cols=cols, **({'tw': 480, 'th': 270} if os.environ.get('GULP_FMT') == '16x9' else {})); print(p)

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
    TL0 = json.load(open(B(d, "timeline.json")))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", B(d, "video.mp4"), "-i", B(d, "mix.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{TL0['frames'] / 30:.4f}", "-movflags", "+faststart", out], check=True)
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
    for k in [os.environ.get("GULP_KEY", "GEMINI_API_KEY_2"), "YT_CLIENT_ID", "YT_REFRESH_TOKEN_Gulp"]: print(k, "set" if os.environ.get(k) else "MISSING")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "doctor": doctor(); sys.exit()
    d, c, rest = ep_dir(a[0]), a[1], a[2:]
    if os.path.basename(d).startswith("long_") or os.path.basename(os.path.dirname(d)).startswith("long_"): os.environ["GULP_FMT"] = "16x9"
    t0 = time.time()
    if c == "tts": cmd_tts(d, rest)
    elif c == "takes": cmd_takes(d, int([x for x in rest if x.isdigit()][0]) if any(x.isdigit() for x in rest) else 4, reuse="--reuse" in rest)
    elif c == "ttswhole": cmd_tts_whole(d, reuse="--reuse" in rest)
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

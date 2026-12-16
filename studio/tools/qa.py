"""Definition-of-done gate (CLAUDE.md §11). python tools/qa.py <ep>  -> out/<ep>_qa.json (pass true/false).
Manual checks (frame 0 composition, safe zones, re-hooks, format variety, new character) are recorded in
episodes/<ep>/QA_MANUAL.json by the producer after looking at the contact sheets."""
import os, sys, json, subprocess, importlib.util
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from tools import lint_upload

def load_scenes(d):
    src = open(os.path.join(d, "scenes.py")).read()
    class M: CAPTIONS = "CAPTIONS = True" in src.replace(" ", "").replace("CAPTIONS=True", "CAPTIONS = True")
    return M

def run(ep):
    d = [os.path.join(HERE, "episodes", x) for x in sorted(os.listdir(os.path.join(HERE, "episodes"))) if x.startswith(ep)][0]
    name = os.path.basename(d); out = os.path.join(HERE, "out"); R = {}
    TL = json.load(open(os.path.join(d, "build", "timeline.json")))
    mp4 = os.path.join(out, f"{name}.mp4")
    pr = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames,r_frame_rate,width,height",
                         "-of", "json", mp4], capture_output=True, text=True).stdout
    s = json.loads(pr)["streams"][0]
    R["size_1080x1920"] = s["width"] == 1080 and s["height"] == 1920
    R["fps_30"] = s["r_frame_rate"] == "30/1"
    R["frames_match"] = abs(int(s["nb_read_frames"]) - TL["frames"]) <= 1
    R["length_25_35"] = 25 <= TL["end"] <= 35
    ln = subprocess.run(["ffmpeg", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float([l for l in ln.splitlines() if l.strip().startswith("I:")][-1].split()[1])
    R["loudness_-14"] = abs(I + 14) <= 1.0; R["_lufs"] = I
    lis = json.load(open(os.path.join(d, "build", "listen.json")))
    R["listen_all_>=8"] = lis["min"] >= 8; R["_listen"] = lis["scores"]
    R["voice_naturalness_>=8"] = lis["scores"].get("voice_naturalness", 0) >= 8  # owner 16 Dec 2026: 8 acceptable, aim higher
    spec = importlib.util.spec_from_file_location("s", os.path.join(d, "script.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    R["line1_<=9_words"] = len(S.LINES[0][1].split()) <= 9
    wc = sum(len(t.split()) for _, t, _ in S.LINES); R["words_65_95"] = 65 <= wc <= 95
    al = json.load(open(os.path.join(d, "build", "align.json")))
    R["voice_heard_ok"] = all(v.get("match") or v.get("accepted") for v in al.values())
    R["no_captions_flag"] = not getattr(load_scenes(d), "CAPTIONS", False)
    eps = sorted(x for x in os.listdir(os.path.join(HERE, "episodes")) if x < name and os.path.exists(os.path.join(HERE, "episodes", x, "script.py")))
    U = getattr(S, "UNIQUE", None)
    if U and eps:
        sp = importlib.util.spec_from_file_location("p", os.path.join(HERE, "episodes", eps[-1], "script.py")); PS = importlib.util.module_from_spec(sp); sp.loader.exec_module(PS)
        PU = getattr(PS, "UNIQUE", {}); same = [k for k in U if PU.get(k) and PU.get(k) == U[k]]
        fmt_uses = 0
        for x in eps[-9:]:
            sp = importlib.util.spec_from_file_location("q", os.path.join(HERE, "episodes", x, "script.py")); Q = importlib.util.module_from_spec(sp); sp.loader.exec_module(Q)
            fmt_uses += getattr(Q, "UNIQUE", {}).get("format") == U.get("format")
        R["unique_vs_previous"] = not same and fmt_uses < 2; R["_unique_same_fields"] = same
    else: R["unique_vs_previous"] = False
    R["sources_md"] = os.path.exists(os.path.join(d, "SOURCES.md"))
    R["upload_lint"] = not lint_upload.check(os.path.join(out, f"{name}_upload.md"))[0]
    R["thumbnail"] = os.path.exists(os.path.join(out, f"{name}_thumbnail.png"))
    loop = json.load(open(os.path.join(d, "build", "loop.json"))) if os.path.exists(os.path.join(d, "build", "loop.json")) else {}
    R["loop_seamless"] = loop.get("pass", False)
    man = os.path.join(d, "QA_MANUAL.json")
    M = json.load(open(man)) if os.path.exists(man) else {}
    for k in ["frame0_mid_action_subject_60_80", "hook_text_<=5_words_gone_2.5s", "rehook_every_<=7s", "twist", "no_narration_captions_labels_safe_zones",
              "two_sources_per_claim", "no_brands_or_copied", "format_differs_from_previous", "new_character_or_prop"]:
        R["manual:" + k] = bool(M.get(k))
    R["pass"] = all(v for k, v in R.items() if not k.startswith("_"))
    json.dump(R, open(os.path.join(out, f"{name}_qa.json"), "w"), indent=1)
    for k, v in R.items():
        if not k.startswith("_") and k != "pass" and not v: print("  FAIL", k)
    print("QA", "PASS" if R["pass"] else "FAIL", f"(LUFS {I}, listen {lis['scores']})")
    return R["pass"]

if __name__ == "__main__":
    sys.exit(0 if run(sys.argv[1]) else 1)

"""QA for the LONG 16:9 video (CLAUDE.md §11 adapted): python tools/long_qa.py -> out/long_deepdive_qa.json, exit 0 on PASS."""
import os, sys, json, subprocess, importlib.util
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, HERE)
from tools import lint_upload
def mod(p, n="m"):
    sp = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def run():
    name = "long_deepdive"; d = os.path.join(HERE, "episodes", name); out = os.path.join(HERE, "out"); R = {}
    TL = json.load(open(os.path.join(d, "build", "timeline.json"))); mp4 = os.path.join(out, f"{name}.mp4")
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                   "stream=nb_read_frames,r_frame_rate,width,height", "-of", "json", mp4], capture_output=True, text=True).stdout)["streams"][0]
    R["size_1920x1080"] = s["width"] == 1920 and s["height"] == 1080
    R["fps_30"] = s["r_frame_rate"] == "30/1"
    R["frames_match"] = abs(int(s["nb_read_frames"]) - TL["frames"]) <= 1
    R["length_4_6_min"] = 240 <= TL["end"] <= 380; R["_end"] = TL["end"]
    ln = subprocess.run(["ffmpeg", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float([l for l in ln.splitlines() if l.strip().startswith("I:")][-1].split()[1]); R["loudness_-14"] = abs(I + 14) <= 1.0; R["_lufs"] = I
    R["real_voice_not_temp"] = not TL.get("temp_vo") and not any(os.path.exists(os.path.join(d, c["id"], "build", "TEMP_VO")) for c in TL["chapters"] if c["id"].startswith("ch"))
    takes_ok = True; R["_takes"] = {}
    for c in TL["chapters"]:
        if not c["id"].startswith("ch"): continue
        p = os.path.join(d, c["id"], "build", "takes.json")
        if not os.path.exists(p): takes_ok = False; continue
        good = [r for r in json.load(open(p)) if r.get("scores") and "rejected" not in r and min(r["scores"].values()) >= 8 and r["scores"].get("voice_naturalness", 0) >= 9]
        takes_ok &= bool(good); R["_takes"][c["id"]] = max((r["scores"] for r in good), key=lambda x: sum(x.values()), default=None)
    R["chapter_takes_nat>=9_all>=8"] = takes_ok
    lis = json.load(open(os.path.join(d, "build", "listen.json")))
    R["final_listen_all>=8"] = lis["min"] >= 8; R["final_listen_naturalness>=9"] = lis["scores"].get("voice_naturalness", 0) >= 9; R["_listen"] = lis["scores"]
    R["no_captions_flag"] = "CAPTIONS = False" in open(os.path.join(d, "scenes.py")).read()
    R["sources_md"] = os.path.exists(os.path.join(d, "SOURCES.md"))
    R["upload_lint"] = not lint_upload.check(os.path.join(out, f"{name}_upload.md"))[0]
    R["thumbnail"] = os.path.exists(os.path.join(out, f"{name}_thumbnail.png"))
    S = mod(os.path.join(d, "script.py"), "ls"); U = getattr(S, "UNIQUE", {})
    same = []
    for ep in ("ep014_swallower", "ep015_flamingo", "ep016_python"):
        PU = getattr(mod(os.path.join(HERE, "episodes", ep, "script.py"), ep), "UNIQUE", {})
        same += [f"{ep}:{k}" for k in U if PU.get(k) and PU.get(k) == U[k]]
    R["unique_card"] = bool(U) and not same; R["_unique_same"] = same
    M = json.load(open(os.path.join(d, "QA_MANUAL.json"))) if os.path.exists(os.path.join(d, "QA_MANUAL.json")) else {}
    for k in ["frame0_mid_action_hook_<=5_words", "rehook_each_chapter", "no_narration_captions_labels_sparse", "two_sources_per_claim",
              "no_brands_or_copied", "new_character_or_prop", "contact_sheets_checked"]:
        R["manual:" + k] = bool(M.get(k))
    R["pass"] = all(v for k, v in R.items() if not k.startswith("_"))
    json.dump(R, open(os.path.join(out, f"{name}_qa.json"), "w"), indent=1)
    for k, v in R.items():
        if not k.startswith("_") and k != "pass" and not v: print("  FAIL", k)
    print("QA", "PASS" if R["pass"] else "FAIL", f"(LUFS {I}, listen {lis['scores']})"); return R["pass"]
if __name__ == "__main__": sys.exit(0 if run() else 1)

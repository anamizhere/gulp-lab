"""Crash/timing sweep for LONG: render one frame every STEP s, report exceptions and slowest frames. python tools/long_sweep.py [step]"""
import os, sys, time, traceback; os.environ["GULP_FMT"] = "16x9"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import json, build
d = build.ep_dir(os.path.join(os.path.dirname(__file__), "..", "episodes", "long_deepdive")); f = build.frame_fn(d)
TL = json.load(open(os.path.join(d, "build", "timeline.json"))); step = float(sys.argv[1]) if len(sys.argv) > 1 else .5
errs, slow = [], []; t = 0.0
while t < TL["end"]:
    t0 = time.time()
    try: f(t)
    except Exception as e: errs.append((round(t, 2), repr(e)[:160], traceback.format_exc().splitlines()[-3][:160]))
    slow.append((time.time() - t0, round(t, 2))); t += step
print("errors", len(errs)); [print(" ", e) for e in errs[:12]]
slow.sort(reverse=True); print("slowest", [(round(a, 2), b) for a, b in slow[:6]], "mean", round(sum(a for a, _ in slow) / len(slow), 3))

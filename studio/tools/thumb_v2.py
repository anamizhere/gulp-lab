"""Render thumbnail_v2 for an episode dir: python tools/thumb_v2.py <epdir> [more...]  (LONG: sets GULP_FMT=16x9)."""
import os, sys, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
for e in sys.argv[1:]:
    if e.startswith("long"): os.environ["GULP_FMT"] = "16x9"
    d = os.path.join(ROOT, "episodes", e)
    from engine import render
    sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(e + "_tv2", os.path.join(d, "thumbnail_v2.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    p = os.path.join(ROOT, "out", f"{e}_thumbnail_v2.png"); render.save_png(m.draw(), p); print(p)

"""LONG Deep Dive (16:9): dispatcher. Chapter shots live in sc_chN.py; shared museum kit in long_kit.py.
Owner rule (8 Dec): NO narration captions; only sparse labels / numbers / sound words."""
from engine.lib import *
import long_kit as K
import sc_ch0, sc_ch1, sc_ch2, sc_ch3, sc_ch4, sc_ch5, sc_ch6, sc_ch7

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55
MODS = {"ch0": sc_ch0, "ch1": sc_ch1, "ch2": sc_ch2, "ch3": sc_ch3, "ch4": sc_ch4, "ch5": sc_ch5, "ch6": sc_ch6, "ch7": sc_ch7}
SEGS = []

def setup(ctx):
    TL = ctx["TL"]; K.setup_times(TL)
    chs = TL["chapters"]; SEGS.clear()
    for i, cc in enumerate(chs):
        t1 = chs[i + 1]["start"] if i + 1 < len(chs) else TL["end"] + 1
        SEGS.append((cc["start"], t1, cc))
    for m in MODS.values():
        if hasattr(m, "setup"): m.setup(TL)
    MBLUR[:] = [x for m in MODS.values() for x in getattr(m, "MBLUR", [])]
    global SHEET_TIMES
    SHEET_TIMES = [round(cc["vo"] + k, 2) for cc in chs if cc["id"] not in ("title",) for k in (0.3, 4.0)][:16]

def draw(c, T, ctx):
    for t0, t1, cc in SEGS:
        if t0 <= T < t1:
            if cc["id"] == "title": K.title_card(c, T, t0, t1); return
            if cc["id"] in K.EXHIBITS and T < cc["vo"]: K.card(c, T, cc["id"], t0, cc["vo"]); return
            MODS[cc["id"]].draw(c, T, cc, t1); return
    MODS["ch7"].draw(c, T, SEGS[-1][2], T + 1)

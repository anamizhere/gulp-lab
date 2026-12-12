"""Outro: the moonlit hall, each case lights as it is named, the question, and a quiet end tail (room for end-screen elements)."""
from engine.lib import *
from engine import props
from long_kit import *
import long_kit as K
MBLUR = []
WORDS = ["net", "eyeball", "stomach", "tongue", "balloon", "heart"]

def setup(TL): pass

def draw(c, T, cc, t_next):
    t0 = cc["start"]; o2 = TM["O2"]; o3 = TM["O3"]
    hits = [wf("O2", w) for w in WORDS]
    cur = max([i for i, h in enumerate(hits) if T >= h - .1], default=-1) if o2 - .2 < T < o3 else -1
    lit = lambda i: (.35 + .65 * smooth(seg(T, t0, t0 + 1.0))) if cur < 0 else (1.0 if i == cur else .45)
    z = lerp(1.25, 1.0, ease_io(seg(T, t0, o2))) + .04 * seg(T, o3, cc["end"] + 4)
    with camera(c, z, W / 2, 520):
        K.hall_bg(c, T, blur=8, cases=6, lit=lit, case_draw=lambda cc_, i: K.mini(K.EXHIBITS[i])(cc_, T))
        if cur >= 0:
            x, y = K.case_pos(cur); red_ring(c, x, y, 150, T, hits[cur] - .1, sw=10)
    if T < o2:
        K.label(c, "6", W / 2 - 160, 230, 190, T, wf("O1", "six", 0), col=YEL)
        K.label(c, "GULPS", W / 2 + 130, 230, 150, T, wf("O1", "gulps"), t_out=o2 - .1)
    if T > o3 - .1:
        K.label(c, "?", W / 2, 250, 260, T, wf("O3", "most"), col=YEL)

"""EP09 sound: original heist-jazz music (E minor, walking pizzicato upright bass + brushed snare + muted vibraphone stabs;
GULP-CAM section swaps the vibes for a low string pad), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, -2.8, 8.0

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("E", [0, 3, 7, 10]), ("C", [0, 4, 7, 11]), ("A", [0, 3, 7, 10]), ("B", [0, 4, 7, 10])]   # Em7 Cmaj7 Am7 B7
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 100; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    cs, ce = L["L8"] - .15, L["L10"] + .3
    s = M.Song(bpm, {"bass": (0, 45, 110, 64, 30), "vib": (1, 11, 70, 70, 60), "pad": (2, 48, 62, 64, 70), "dr": (9, 0, 70, 64, 20)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "2"); beat = b * 4; tb = beat * spb
        cam = cs - .2 <= tb < ce
        walk = [0, iv[1], iv[2], (iv[3] + 1) if b % 4 == 3 else iv[2] + 2]
        for k, st in enumerate(walk): s.add("bass", beat + k, .5, r + st, 100 if k == 0 else 84)          # walking pizz bass
        for k in range(4):                                                                               # brushes + ride
            s.add("dr", beat + k, .2, 51, 52 + (10 if k % 2 else 0)); 
            if k % 2: s.add("dr", beat + k, .2, 38, 34)
            s.add("dr", beat + k + .66, .1, 42, 30)
        if not cam:                                                                                      # muted vibe stabs (syncopated)
            for o in ((1.5,), (.5, 2.5))[b % 2]:
                for i in iv[1:]: s.add("vib", beat + o, .35, r + 24 + i, 66)
        else:
            for i in iv[:3]: s.add("pad", beat, 4, r + 12 + i, 60)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising vibraphone+brass notes in E, landing on a bass + cymbal hit."""
    s = M.Song(120, {"br": (0, 61, 108, 64, 40), "vib": (1, 11, 100, 64, 70), "bass": (2, 45, 110, 64, 30), "dr": (9, 0, 110, 64, 20)})
    for i, nn in enumerate(["E5", "G5", "B5"]):
        s.add("br", i * .28, .26 if i < 2 else 1.2, M.n(nn), 110); s.add("vib", i * .28, .5, M.n(nn) + 12, 96)
    s.add("br", .56, 1.2, M.n("E5"), 104); s.add("bass", .56, 1.0, M.n("E2"), 120); s.add("dr", .56, 1.0, 49, 110)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Crack: a beat of silence before it; twist: music thins; room for the GULP sting."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    tc = wf("L5", "cracks"); dip(tc - .45, tc + .02, .2)
    dip(L["L7"] - .02, L["L7"] + .5, .3)
    gp = wf("L10", "gulp"); dip(gp - .05, gp + 1.1, .25)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    loop = wf("L11", "who") - .05
    # loop run-up: whip to the next target; stomach starts to ooze (frame 0 = mid-ooze)
    add(loop - .05, "whoosh", -10, .3, up=True, d=.35)
    add(loop + .3, "suction", -10, -.3, n=3)
    add(loop + .7, "squelch", -14, 0, d=.6)
    add(wf("L1", "stomach") - .05, "marker", -14, .3, d=.35)          # red arrow on the stomach
    add(L["L2"] - .08, "whoosh", -10, 0, up=False, d=.3)               # whip to the blueprint
    add(L["L2"] + .05, "marker", -16, -.3, d=.6)                       # chalk sketch
    add(wf("L2", "target") + .05, "stamp", -4, -.3)                    # TARGET stamp
    add(L["L2"] + .25, "tumbler", -6, .4, n=7)                         # signature: safe dial
    add(wf("L2", "safe") - .1, "clunk", -8, 0)                         # padlock
    add(L["L3"] - .05, "whoosh", -12, 0, d=.3)
    add(wf("L3", "feet") - .1, "pop", -14, 0, f=900)                   # label
    for i in range(6): add(wf("L3", "crew") + .1 + .14 * i, "suction", -9 - (i % 2) * 2, -.6 + .24 * i)   # signature: tube feet stick
    tp = wf("L3", "pull"); add(tp - .02, "stretch", -6, 0, d=.5); add(tp - .02, "slam", -12)
    add(L["L4"] - .08, "whoosh", -12, 0, d=.3)
    add(wf("L4", "holds") - .2, "pop", -14, 0, f=700)                  # meter pops in
    add(wf("L4", "tighter") - .05, "stretch", -8, .2, d=.6)
    add(wf("L5", "muscle"), "ticktock", -12, -.2, n=4, bpm=100)
    add(wf("L5", "tired"), "boing", -14, 0, f=160)
    tc = wf("L5", "cracks"); add(tc - .02, "clunk", -2); add(tc - .02, "slam", -6)
    add(L["L6"], "whoosh", -14, 0, d=.4, up=False)
    add(wf("L6", "millimeter") - .3, "tumbler", -12, .3, n=3, gap=.05)  # caliper clicks
    add(wf("L6", "millimeter"), "slam", -8)
    add(L["L7"] - .1, "xray", -6, 0, d=.8)
    add(wf("L7", "two"), "pop", -10, .3, f=900); add(wf("L7", "two") + .18, "pop", -10, .3, f=600)
    add(wf("L7", "stomachs"), "slam", -10)
    add(wf("L8", "out") - .1, "squelch", -6, .3, d=.7)                 # match cut into GULP-CAM
    add(wf("L8", "shell") - .05, "pour", -12, 0, d=1.0)
    add(wf("L9", "digests") - .1, "pour", -10, 0, d=1.6)                # juices fizz
    add(wf("L9", "inside"), "squelch", -14, -.2, d=.5)
    ts = wf("L10", "slurps"); add(ts - .02, "slurp", -2, 0)             # signature: slurp back
    gp = wf("L10", "gulp"); add(gp - .03, "gulp", -1); add(gp - .03, sting(), -4)
    add(wf("L11", "empty") - .05, "stamp", -4, -.2)
    add(wf("L11", "getaway") - .1, "whoosh", -10, .5, d=.6)
    return C

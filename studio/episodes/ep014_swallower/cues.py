"""EP14 sound: original music (F# minor 70 bpm 'late-night radio mystery': warm pads + low piano + sparse glass harmonics;
GULP-CAM section adds a soft pulsing bass), new GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 2.0, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("F#", [0, 3, 7, 10]), ("D", [0, 4, 7, 11]), ("B", [0, 3, 7, 10]), ("C#", [0, 4, 7, 10])]   # F#m7 Dmaj7 Bm7 C#7
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 70; bars = max(4, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    cs, ce = L["L5"], L["L7"]
    s = M.Song(bpm, {"pad": (0, 89, 92, 64, 90), "pno": (1, 0, 100, 58, 70), "gls": (2, 92, 70, 80, 110), "bs": (3, 33, 90, 64, 30)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3") if root in ("F#", "D") else M.n(root + "2"); beat = b * 4; tb = beat * spb
        for i in iv: s.add("pad", beat, 4, r + 12 + i, 62)
        s.add("pno", beat, 2.5, r - 12, 84); s.add("pno", beat + 2.5, 1.4, r - 12 + 7, 66)       # low piano: root + fifth
        mel = [(1, 24 + iv[2]), (2.5, 24 + iv[1])] if b % 2 == 0 else [(1.5, 24 + iv[3]), (3, 24 + iv[2])]
        for o, st in mel: s.add("pno", beat + o, 1.0, r + st, 58)
        if b % 2 == 1: s.add("gls", beat + 3, 1.5, r + 36 + iv[1], 50)
        if cs - .2 <= tb < ce:
            for k in range(8): s.add("bs", beat + k * .5, .35, r - 12 + (0 if k % 4 else 0), 78 if k % 2 == 0 else 60)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting (EP14): 3 descending-then-up glass/vibes notes in F# minor landing on a deep piano + pad hit."""
    s = M.Song(120, {"vib": (0, 11, 112, 64, 60), "pno": (1, 0, 116, 64, 50), "pad": (2, 89, 100, 64, 80)})
    for i, nn in enumerate(["C#6", "A5", "F#6"]):
        s.add("vib", i * .26, .3 if i < 2 else 1.4, M.n(nn), 112)
    s.add("pno", .52, 1.4, M.n("F#2"), 120); s.add("pno", .52, 1.4, M.n("C#3"), 104); s.add("pad", .52, 1.6, M.n("F#4"), 96)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L3", "wide") - .3, wf("L3", "wide") + .3, .35)           # the creak in near-silence
    gp = wf("L6", "gulp"); dip(gp - .05, gp + 1.2, .25)              # room for the sting
    dip(L["L8"] - .05, L["L8"] + .6, .3)                              # twist: the music holds its breath
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    loop = wf("L11", r"^this") - .1; pre = loop - END
    add(END + pre + .05, "ep14_beam", -10, .3, d=1.6)                  # searchlight finds the fish (loop run-up)
    add(END - .35, "ep14_stretch", -16, 0, d=.6)
    add(wf("L1", "twice") - .05, "pop", -10, .3, f=700)                  # x2
    add(wf("L1", "how"), "ding", -16, 0, f=1480)
    add(L["L2"] - .08, "whoosh", -12, -.3, d=.5)
    add(L["L2"] + .1, "glide", -16, .4, d=.8)                          # swims in
    add(wf("L2", "ruler") - .25, "whoosh", -14, -.2, d=.35)
    add(wf("L2", "ruler") + .2, "marker", -14, 0, d=.3)
    add(wf("L2", "ruler") + .25, "pop", -9, 0, f=520)                  # 25 cm
    add(L["L3"] - .05, "whoosh", -12, 0, d=.4, up=False)
    add(L["L3"] + .05, "glug", -18, .4, n=2)
    add(wf("L3", "dark") - .1, "pop", -12, .4, f=380)                  # depth gauge 700 m+
    add(wf("L3", "jaws") - .05, "ep14_creak", -2, 0, d=.8)             # signature: jaw-hinge creak
    add(wf("L3", "jaws") + .05, "pop", -12, 0, f=900)                  # CREAK!
    add(wf("L3", "wide") - .2, "marker", -14, -.2, d=.35)              # red ring
    add(wf("L4", "teeth") - .15, "marker", -14, .2, d=.35)
    add(L["L4"] + .1, "glide", -16, .5, d=1.2)                         # prey slides in
    for i, w in enumerate(("fold",)): add(wf("L4", w) - .02, "tick", -8, .1)
    add(wf("L4", "fold") + .12, "tick", -9, .1); add(wf("L4", "fold") + .24, "tick", -10, .1)
    add(L["L5"] - .1, "xray", -6, 0, d=.8)                             # match cut into GULP-CAM
    for i, (lid, pat, k) in enumerate((("L5", "walks", 0), ("L5", "bite", 0), ("L5", "bite", 1), ("L6", "belly", 0), ("L6", "balloon", 0))):
        t = wf(lid, pat, k); add(t - .05, "squelch", -11, -.2 + .1 * i, d=.35); add(t, "ep12_bite" if False else "pop", -14, 0, f=240 + 30 * i)
    add(wf("L6", "belly") - .1, "ep14_stretch", -3, 0, d=1.1)           # signature: rubbery belly stretch
    gp = wf("L6", "gulp"); add(gp - .03, "gulp", -4); add(gp - .03, sting(), -6.5); add(gp, "slam", -12)
    add(L["L7"] - .15, "whoosh", -12, .2, d=.35)
    add(wf("L7", "ten") - .05, "slam", -7); add(wf("L7", "ten"), "pop", -10, 0, f=640)     # x10
    add(wf("L7", "weight") - .05, "clunk", -10, .4)
    add(wf("L8", "big") - .1, "deflate", -18, 0, d=.6)
    add(wf("L8", "digest"), "squelch", -12, 0, d=.5)
    add(wf("L9", "spoils") - .05, "ep14_burble", -6, -.2, d=1.4)        # signature: gas burble
    add(wf("L9", "gas") - .05, "pop", -11, -.4, f=820)
    add(wf("L9", "floats") - .1, "whoosh", -17, 0, d=1.1, up=True)
    add(L["L9e"] if "L9e" in L else wf("L9", "up") + .3, "ep14_burble", -16, .2, n=6, d=1.0)
    add(wf("L9", "up"), "marker", -15, .4, d=.3)
    add(L["L10"] - .1, "whoosh", -10, 0, d=.5)
    add(wf("L10", "found"), "stamp", -6, .3)                            # 2007 stamp
    add(wf("L10", "four") - .05, "slam", -7); add(wf("L10", "four"), "pop", -10, 0, f=560)   # x4
    add(wf("L10", "four") + .15, "stretch", -16, 0, d=.5)
    add(wf("L11", "year"), "sparkle", -12, -.4, n=6)
    add(wf("L11", "biggest"), "sparkle", -12, .4, n=6)
    add(wf("L11", "biggest") + .3, "sparkle", -14, 0, n=5)
    return C

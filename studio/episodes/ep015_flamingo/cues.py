"""EP15 sound: original music (Bb major 112 bpm: nylon-guitar ukulele-style strum + glockenspiel + soft kick; GULP-CAM drops to
muted plucks; the twist turns to Gm-Eb-Cm-F), GULP sting, SFX cues synced to words. Signature: camera shutter, glitter shimmer, tongue pump."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 6.6, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("A#", [0, 4, 7]), ("G", [0, 3, 7]), ("D#", [0, 4, 7]), ("F", [0, 4, 7])]        # Bb Gm Eb F
CH_TW = [("G", [0, 3, 7]), ("D#", [0, 4, 7]), ("C", [0, 3, 7]), ("F", [0, 4, 7])]       # twist: Gm Eb Cm F
MEL = [7, 4, 0, 4, 12, 7, 4, 7]                                                          # glock motif (chord tones, eighths)

def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 112; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    cs, ce = L["L5"] - .1, L["L7"] - .1            # GULP-CAM: muted plucks only
    ts, te = L["L9"] - .1, L["L11"] + 1.0          # twist colouring
    s = M.Song(bpm, {"gt": (0, 24, 96, 58, 40), "gl": (1, 9, 74, 74, 60), "dr": (9, 0, 84, 64, 20)})
    for b in range(bars):
        beat = b * 4; tb = beat * spb
        tw = ts <= tb < te; cam = cs <= tb < ce
        root, iv = (CH_TW if tw else CH)[b % 4]; r = M.n(root + "3")
        voice = [r + 12 + i for i in iv] + [r + 24]                         # high, ukulele-like voicing
        if not cam:   # island strum: D . D U . U D U
            for o, v, up in ((0, 92, 0), (1, 80, 0), (1.5, 64, 1), (2.5, 66, 1), (3, 82, 0), (3.5, 62, 1)):
                for j, nn in enumerate(voice[::-1] if up else voice): s.add("gt", beat + o + j * .02, .45, nn, v - 4 * j)
            if not tw:
                for k, iv2 in enumerate(MEL):
                    if (b % 2 == 1 and k >= 4) or k % 2 == 1 and b % 4 == 3: continue
                    s.add("gl", beat + k * .5, .4, r + 24 + iv2, 70 if k % 4 == 0 else 58)
            else:
                s.add("gl", beat, 1.5, r + 24 + iv[2], 56); s.add("gl", beat + 2, 1.5, r + 24 + iv[1], 50)
            for o in (0, 2): s.add("dr", beat + o, .1, 36, 70)
            for k in range(8): s.add("dr", beat + k * .5, .05, 70, 40 + (10 if k % 2 else 0))   # maracas
        else:         # GULP-CAM: muted plucks on 8ths, low and dry
            for k in range(8): s.add("gt", beat + k * .5, .18, voice[k % 3] - 12, 70 if k % 2 == 0 else 54)
            s.add("dr", beat, .1, 36, 60)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising glockenspiel + guitar notes (Bb-D-F) landing on a bright Bb chord with a low tom."""
    s = M.Song(120, {"gl": (0, 9, 116, 64, 50), "gt": (1, 24, 110, 64, 40), "dr": (9, 0, 100, 64, 30)})
    for i, nn in enumerate(["A#5", "D6", "F6"]):
        s.add("gl", i * .26, .3, M.n(nn), 110); s.add("gt", i * .26, .3, M.n(nn) - 24, 96)
    for j, nn in enumerate(["A#3", "D4", "F4", "A#4", "D5"]): s.add("gt", .78 + j * .025, 1.4, M.n(nn), 104)
    s.add("gl", .78, 1.4, M.n("A#6"), 112); s.add("dr", .78, .6, 45, 110); s.add("dr", .78, 1.0, 49, 70)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """'where's it from?': light dip; twist: a full stop for the gasp; room for the GULP sting; 'almost white': thin."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L1", "how") - .05, L["L2"] - .05, .45)
    gp = TL["lines"]["L6"]["e"] + .12; dip(gp - .05, gp + 1.1, .25)
    dip(wf("L9", "twist") - .12, wf("L9", "parents") + .1, .12)
    dip(wf("L11", "white") - .1, L["L12"], .5, ramp=.2)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    add(END - .3, "pop", -12, -.2, f=700)                                   # hook pops across the loop seam
    add(wf("L1", "pink") - .03, "sparkle", -16, .3)
    add(wf("L1", "how") - .05, "pop", -11, -.3, f=900)                     # '?'
    add(L["L2"] - .1, "whoosh", -12, .3, d=.4, up=True)                      # whip to the makeover stage
    add(wf("L2", "makeover") - .1, "ep15_shimmer", -9, 0, d=1.0)
    tc = wf("L3", "chick"); add(tc - .04, "ep15_shutter", -6, .2)
    add(tc + .3, "pop", -15, -.3, f=500)                                    # BEFORE photo lands
    add(L["L4"] - .12, "whoosh", -12, -.3, d=.4, up=True)
    add(wf("L4", "dinner") + .05, "whoosh", -16, .2, d=.6, up=False)         # the head flips down
    add(wf("L4", "upside") + .12, "splash", -11, .3)
    add(L["L5"] - .12, "xray", -8, 0, d=.8)                                   # match cut into GULP-CAM
    gp = TL["lines"]["L6"]["e"] + .12
    k = 0
    while True:                                                              # tongue pumps: 2 per second (pump() peaks)
        t = (k + .5) / 2.0 - .06; k += 1
        if t >= gp - .2: break
        if t > L["L5"]: add(t, "ep15_pump", -13, -.1 + .2 * (k % 2), seed=1503 + k % 4, f=130 + 12 * (k % 3))
    add(wf("L5", "sieve") - .08, "marker", -14, .2, d=.35)
    add(wf("L5", "tongue") - .05, "marker", -15, -.2, d=.3)
    for i in range(3): add(wf("L6", "out") - .05 + i * .07, "pop", -17, -.3 + .3 * i, f=1100 + 150 * i)
    ti = wf("L6", "shrimp")
    for i in range(5): add(ti - .1 + i * .12, "pop", -18, .3 - .15 * i, f=1500 + 120 * i, d=.08)
    add(gp - .03, "gulp", 2); add(gp - .03, sting(), -4)
    add(L["L7"] - .1, "whoosh", -12, .3, d=.4, up=True)
    add(wf("L7", "pigment") - .2, "ep15_shimmer", -13, -.2, d=.8)
    add(wf("L7", "carrot") - .1, "pop", -10, .3, f=650); add(wf("L7", "carrot"), "boing", -18, .3, f=500)
    add(L["L8"] - .12, "whoosh", -12, -.3, d=.4, up=True)
    f0, y0 = wf("L8", "feather"), wf("L8", "years")
    for i in range(6): add(f0 + .1 + i * (y0 - f0) / 6, "sparkle", -15, -.4 + .16 * i, seed=1550 + i)
    add(y0 - .05, "slam", -9); add(y0, "ding", -12, .2, f=1397)
    add(L["L9"] - .1, "whoosh", -12, .3, d=.4, up=True)
    add(wf("L9", "twist") - .08, "slam", -7)
    add(wf("L9", "fade") - .1, "ep15_shimmer", -11, 0, d=1.2, up=False)      # the pink drains away
    r0 = wf("L10", "red")
    for i in range(5): add(r0 - .1 + i * .32, "pop", -17, -.2, f=380 + 30 * (i % 2), d=.1)   # milk drips
    add(wf("L10", "milk") - .08, "marker", -14, -.2, d=.35); add(wf("L10", "milk"), "pop", -13, -.3, f=800)
    add(L["L11"] - .1, "whoosh", -14, 0, d=.35, up=False)
    tw = wf("L11", "white"); add(tw - .07, "ep15_shutter", -6, -.2); add(tw + .2, "pop", -14, .3, f=560)
    add(L["L12"] - .12, "whoosh", -13, .2, d=.4, up=True)
    add(wf("L12", "eat") - .05, "splash", -14, -.3)
    add(wf("L12", "eat") + .3, "ep15_pump", -14, -.2)
    add(wf("L12", "back") - .05, "ep15_shimmer", -11, .1, d=1.0)
    return C

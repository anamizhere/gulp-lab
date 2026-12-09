"""EP08 sound: original music (D minor 'countdown thriller': cello ostinato + woodblock clock-tick + celesta;
GULP-CAM section adds a low tremolo string pad + timpani), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 10.6, 8.0
PEAK_CEIL_DB = -1.5      # headroom for AAC/true-peak overshoot (GULP payoff stack at ~26 s)

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("D", [0, 3, 7]), ("D", [0, 3, 7]), ("A#", [0, 4, 7]), ("A", [0, 4, 7])]   # Dm Dm Bb A (thriller cadence)
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 108; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    cs, ce = L["L8"], L["L10"]                         # GULP-CAM section
    s = M.Song(bpm, {"vc": (0, 42, 100, 54, 40), "cel": (1, 8, 84, 76, 70), "trem": (2, 44, 70, 64, 70),
                     "tim": (3, 47, 96, 64, 40), "wb": (9, 0, 64, 70, 20)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "2"); beat = b * 4; tb = beat * spb
        cam = cs - .2 <= tb < ce
        for k in range(8):                                                # cello ostinato: root / fifth / octave staccato eighths
            st = (0, 7, 12, 7, 0, 7, 12 + (3 if b % 2 else 0), 7)[k]
            s.add("vc", beat + k * .5, .3, r + st, 92 if k % 2 == 0 else 74)
        for k in range(4):                                                # clock tick (woodblock hi/lo)
            s.add("wb", beat + k, .1, 76 if k % 2 == 0 else 77, 62 + (8 if k == 0 else 0))
        if not cam:
            mel = [(0, 12 + iv[1]), (1.5, 12 + iv[2]), (2, 24), (3, 12 + iv[2])] if b % 2 == 0 else [(0, 12 + iv[2]), (1, 12 + iv[1]), (2.5, 12)]
            for o, st in mel: s.add("cel", beat + o, .6, r + 24 + st, 70)
        else:
            for i in iv: s.add("trem", beat, 4, r + 12 + i, 66)
            s.add("tim", beat, .5, r, 80); s.add("tim", beat + 2, .5, r, 64)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising celesta+brass notes in D, landing on a timpani hit."""
    s = M.Song(120, {"br": (0, 61, 110, 64, 40), "tim": (1, 47, 110, 64, 40), "gl": (2, 8, 96, 64, 70)})
    for i, nn in enumerate(["D5", "F5", "A5"]):
        s.add("br", i * .28, .26 if i < 2 else 1.2, M.n(nn), 112); s.add("gl", i * .28, .5, M.n(nn) + 12, 96)
    s.add("br", .56, 1.2, M.n("D5"), 104); s.add("tim", .56, 1.0, M.n("D2"), 120)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Rewind: music drops out; snap: a hard stop before the clamp; twist: thin; room for the GULP sting."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    c1 = wf("L1", "counting"); dip(c1 + .05, L["L2"] - .05, .25)
    sn = wf("L4", "snap"); dip(sn - .4, sn + .02, .2)
    dip(L["L6"] - .02, L["L6"] + .45, .3)
    gp = wf("L9", "gulp"); dip(gp - .05, gp + 1.1, .25)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    pre = (L["L11"] - .1) - END                                           # loop run-up (negative times wrap to the end)
    # loop run-up: fly buzzes in, touch 1, touch 2 (frame 0 = mid-snap in slow-mo)
    add(END + pre, "buzz", -12, .4, d=.9)
    add(END + pre * .45, "blip", -6, .3, n=1)
    add(END - .8, "blip", -5, .3, n=2)
    add(END - .7, "whoosh", -14, 0, d=.8, up=True)
    add(0.02, "ticktock", -14, -.3, n=3)
    c1 = wf("L1", "counting"); add(c1 + .02, "rewind", -8, 0, d=.6)       # rewind back to touch zero
    add(L["L2"] - .05, "buzz", -8, .5, d=1.4)                              # the fly arrives
    add(wf("L2", "bumps") - .02, "marker", -14, .3, d=.35)                 # red ring on the hair
    add(wf("L2", r"^one"), "blip", -3, .3, n=1)                            # signature: count blip 1
    add(L["L3"] - .05, "pop", -12, -.4, f=820)                             # thought bubble
    add(wf("L3", "raindrop"), "pop", -14, -.4, f=1300)
    add(wf("L3", "waits") - .2, "ticktock", -10, .2, n=4)
    add(wf("L4", "bump"), "pop", -16, 0, f=500)
    add(wf("L4", r"^two"), "blip", -2, .3, n=2)
    sn = wf("L4", "snap"); add(sn - .03, "clamp", 0, 0)                    # signature: trap clamp + tooth rattle
    add(sn - .05, "slam", -10)
    add(L["L5"] + .05, "tick", -10, -.4); add(wf("L5", "tenth") - .03, "slam", -6)
    add(L["L6"] - .05, "whoosh", -12, .2, up=False)
    add(wf("L6", "catch"), "pop", -12, -.4, f=700); add(wf("L6", "eating") - .1, "pop", -12, 0, f=600); add(wf("L6", "eating") + .1, "pop", -12, .4, f=900)
    add(wf("L7", "twig") - .1, "pop", -10, .4, f=400)
    add(wf("L7", "kick") + .05, "boing", -14, .3, f=180)                   # the red X: no kick
    add(wf("L7", "trap") - .2, "timelapse", -8, 0, d=1.4)
    add(L["L8"] - .1, "xray", -6, 0, d=.8)                                 # match cut into GULP-CAM
    add(L["L8"] + .2, "buzz", -12, 0, d=.6)
    for i, w in enumerate(("three", "four", "five")):
        t = wf("L8", w); add(t, "blip", -2 + i, .3 * (i - 1), n=3 + i); add(t - .02, "pop", -14, 0, f=300 + 80 * i)
    add(wf("L9", "food"), "ding", -8, 0, f=1175)
    add(wf("L9", "juices") - .05, "pour", -8, 0, d=1.2)
    gp = wf("L9", "gulp"); add(gp - .03, "gulp", -4); add(gp - .03, sting(), -6.5)
    add(L["L10"] - .05, "timelapse", -8, 0, d=1.8)
    add(wf("L10", "swings"), "stretch", -12, 0, d=.8)
    return C

"""EP11 sound: original music (E major 124 bpm 'water-ride tour': marimba + synth bass + shaker; the kidney station adds
a marimba arpeggio lift), GULP sting, SFX cues synced to words. Signature: sonar ping at each tour stop + waterslide glide + sieve trickle."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 1.2, 8.0

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("E", [0, 4, 7]), ("C#", [0, 3, 7]), ("A", [0, 4, 7]), ("B", [0, 4, 7])]     # I vi IV V (bright tour loop)
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 124; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    ks, ke = L["L7"], L["L10"]                                                     # kidney station: arpeggio lift
    s = M.Song(bpm, {"mar": (0, 12, 104, 70, 50), "bass": (1, 38, 96, 60, 20), "mar2": (2, 12, 80, 50, 70), "sh": (9, 0, 70, 80, 25)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4; tb = beat * spb
        lift = ks - .1 <= tb < ke
        for k, (o, d) in enumerate([(0, .75), (1, .5), (1.5, .5), (2.5, .5), (3, .75)]):          # synth bass: bouncy root/fifth
            s.add("bass", beat + o, d * .9, r - 12 + (7 if k in (2, 4) else 0), 96 if k == 0 else 84)
        mel = [(0, 12 + iv[2]), (.5, 12 + iv[1]), (1, 12), (1.75, 12 + iv[1]), (2.5, 12 + iv[2]), (3, 24)] if b % 2 == 0 else \
              [(0, 24), (.75, 12 + iv[2]), (1.5, 12 + iv[1]), (2, 12 + iv[2]), (3, 12 + iv[1]), (3.5, 12)]
        for o, st in mel: s.add("mar", beat + o, .4, r + st, 92 if o in (0, 2) else 78)
        if lift:
            for k in range(8): s.add("mar2", beat + k * .5, .3, r + 24 + (iv * 3)[k % 3] + (12 if k >= 6 else 0), 70)
        for k in range(8): s.add("sh", beat + k * .5, .1, 82, 70 if k % 2 else 50)                 # shaker eighths
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising marimba + glockenspiel notes in E, landing on an E major chord with a synth-bass drop."""
    s = M.Song(120, {"mar": (0, 12, 120, 64, 50), "gl": (1, 9, 100, 64, 70), "bass": (2, 38, 110, 64, 20)})
    for i, nn in enumerate(["E5", "G#5", "B5"]):
        s.add("mar", i * .25, .3, M.n(nn), 120); s.add("gl", i * .25, .5, M.n(nn) + 12, 92)
    for nn in ["E5", "G#5", "B5", "E6"]: s.add("mar", .75, 1.0, M.n(nn), 110)
    s.add("gl", .75, 1.2, M.n("E6") + 12, 100); s.add("bass", .75, 1.0, M.n("E2"), 120)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Breathing room: dips under the splash, the whoosh, the 180 L slam and the GULP sting."""
    L, wf = _t(TL); SR = 48000; END = TL["end"]
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        a, b = max(0, a), min(len(g), b)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L6", "whoosh") - .05, wf("L6", "whoosh") + .4, .45)
    h = wf("L8", "hundred"); dip(h - .3, h + .02, .3)
    gp = wf("L11", "gulp"); dip(gp - .05, END, .3)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    gp = wf("L11", "gulp")
    # loop run-up: the new sip rushes in from the far end of the throat, GULP, slide (frame 0 = mid-slide)
    add(wf("L11", "here") - .1, "whoosh", -12, 0, d=1.0, up=True)
    add(gp - .03, "gulp", -1); add(gp - .03, sting(), -4)
    add(gp + .2, "glide", -10, 0, d=1.0)
    add(0.02, "glide", -14, -.2, d=1.2)
    add(wf("L1", "blood") - .02, "pop", -14, .3, f=700)                   # hook words settle
    add(wf("L1", "how") + .02, "pop", -10, .4, f=1100)                    # the question mark
    add(L["L2"] - .05, "sonar", -9, -.3)                                  # signature: sonar ping, tour starts
    add(L["L2"] + .02, "pop", -16, .5, f=500)                             # route map pops in
    sl = wf("L2", "slide"); add(sl - .05, "glide", -5, 0, d=1.0)          # signature: waterslide glide
    add(sl, "whoosh", -12, 0, d=.6, up=False)
    sp = wf("L3", "splash"); add(L["L2"] + .02 + (sp + .12 - (L["L2"] + .02)) * 0, "whoosh", -16, 0, d=.4, up=False)
    add(sp + .1, "splash", -4, 0)
    add(wf("L3", "keep") + .2, "glide", -9, .3, d=.8)
    add(L["L4"] - .05, "sonar", -10, .2, f=1320)                          # stop 2: villi forest
    fg = wf("L4", "fingers"); add(fg - .2, "marker", -14, .3, d=.35); add(fg, "pop", -10, .3, f=900)
    add(wf("L5", "soak") - .02, "squelch", -8, 0, d=.5)
    add(wf("L5", "water") - .1, "trickle", -16, .3, d=.8)
    wh = wf("L6", "whoosh"); add(wh - .08, "whoosh", -3, -.2, d=.7, up=True); add(wh - .05, "glide", -10, 0, d=.9)
    add(wf("L6", "bloodstream"), "pop", -12, 0, f=700)
    add(wf("L6", "minutes") - .1, "ticktock", -12, .4, n=4, bpm=240)       # stopwatch
    add(L["L7"] - .05, "sonar", -8, -.4, f=1175)                          # stop 3: kidney station
    add(wf("L7", "kidneys"), "pop", -12, 0, f=600)
    add(wf("L7", "filters") - .05, "trickle", -8, 0, d=1.6)               # signature: sieve trickle
    h = wf("L8", "hundred"); add(h - .02, "slam", -4); add(h, "ding", -10, 0, f=1319)
    add(wf("L8", "day") - .1, "trickle", -12, 0, d=1.0)
    tw = L["L9"]; add(tw + .02, "boing", -12, 0, f=350); add(tw + .1, "whoosh", -8, .3, d=.8, up=True)
    add(wf("L9", "back") - .05, "pop", -8, 0, f=1000)
    add(L["L10"] - .05, "whoosh", -12, 0, d=.6, up=False)                 # tilt down to the exit
    add(wf("L10", "liter"), "pop", -9, .3, f=800)
    pe = wf("L10", "pee"); add(pe - .3, "clunk", -14, -.2); add(pe, "boing", -10, -.2, f=520); add(pe + .1, "trickle", -16, -.2, d=.6)
    add(wf("L11", "nope"), "rewind", -14, 0, d=.6)                         # route map rewinds: the tour resets
    return C

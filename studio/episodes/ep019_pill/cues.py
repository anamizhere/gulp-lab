"""EP19 sound: original music (D major 92 bpm 'calm night-shift groove': soft Rhodes electric piano + warm synth pad + brushed shaker;
the stomach stretch drops the shaker, the liver twist thins to pad + Rhodes), new GULP sting at the payoff (the velvet lining gulps
the medicine), signature SFX (telemetry chirp at each checkpoint, capsule-shell fizz, liver scanner sweep) synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, -1.0, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("D", [0, 4, 7, 11]), ("B", [0, 3, 7, 10]), ("G", [0, 4, 7, 11]), ("A", [0, 4, 7, 9])]     # Dmaj7 Bm7 Gmaj7 A6
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 92; bars = max(4, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    s = M.Song(bpm, {"rho": (0, 4, 92, 60, 50), "pad": (1, 89, 70, 70, 80), "shk": (9, 0, 64, 74, 30)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4; tb = beat * spb
        stomach = L["L3"] - .1 <= tb < L["L5"]; liver = L["L8"] - .1 <= tb < L["L10"]
        for st in iv: s.add("pad", beat, 3.9, r + st, 48)                          # warm pad, whole bar
        s.add("rho", beat, 1.4, r - 12, 70)                                      # Rhodes left hand
        for o, v in ((0, 66), (1.5, 58), (3, 62)):                               # Rhodes comp: soft off-beat chords
            for st in iv[1:]: s.add("rho", beat + o, .9, r + 12 + st - 12 * (st > 7), v - (8 if liver else 0))
        if b % 2 == 1:                                                           # little melodic answer
            for o, st in ((2.5, 19 + iv[1]), (3.25, 19 + iv[2] - 2)): s.add("rho", beat + o, .5, r + st - 7, 54)
        if not stomach and not liver:
            for k in range(8): s.add("shk", beat + k * .5, .2, 82, 46 if k % 2 else 60)   # brushed shaker
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting (EP19): 3 rising Rhodes notes in D major (A, D, F#) landing on a warm pad chord + low D."""
    s = M.Song(120, {"rho": (0, 4, 112, 64, 60), "pad": (1, 89, 100, 64, 80)})
    for i, nn in enumerate(["A4", "D5", "F#5"]):
        s.add("rho", i * .26, .3 if i < 2 else 1.2, M.n(nn), 104)
    for nn in ["D2", "D3", "A3", "F#4", "A4"]: s.add("rho", .52, 1.2, M.n(nn), 100)
    for nn in ["D3", "A3", "F#4"]: s.add("pad", .52, 1.4, M.n(nn), 90)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    tp = wf("L6", "soak")
    dip(tp - .05, tp + 1.2, .25)                                     # room for the sting
    dip(wf("L8", "liver") - .05, wf("L8", "liver") + .45, .4)        # twist: the music takes a breath
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    tg = wf("L10", "gulp"); loop = tg + .02
    # loop seam: the new capsule is gulped and we fall back into the throat
    add(tg - .02, "gulp", -5); add(loop - .02, "whoosh", -13, 0, d=.5, up=False)
    add(END - .25, "ep19_chirp", -14, -.3)                                       # checkpoint 0 (throat) at the seam
    add(.1, "pop", -12, 0, f=620); add(.3, "pop", -13, 0, f=780)                # hook pops
    add(.2, "whoosh", -16, 0, d=1.2, up=False)                                  # falling wind
    add(wf("L1", "capsule"), "boing", -20, .2, f=260)                           # worried capsule wobble
    add(wf("L1", "where") , "ding", -19, 0, f=1320)
    add(L["L2"] - .1, "whoosh", -13, 0, d=.4)                                   # cut to the cut-away
    add(wf("L2", "muscle"), "squelch", -15, 0, d=.5)
    add(wf("L2", "squeeze") - .05, "ep17_squeeze", -13, 0, n=2)                 # muscle ring squeezes
    add(wf("L2", "squeeze") - .05, "marker", -15, .3, d=.3)                     # red arrows
    add(wf("L2", "squeeze"), "pop", -11, 0, f=700)                              # SQUEEZE!
    add(wf("L2", "stomach") - .05, "ep19_chirp", -11, -.3)                      # checkpoint 1
    add(wf("L3", "there") - .2, "whoosh", -12, 0, d=.4, up=False)               # drop
    add(wf("L3", "there") + .12, "splash", -8)                                  # splashdown
    add(wf("L3", "there") + .15, "pop", -13, 0, f=560)                          # SPLASH!
    tb = wf("L3", "breaks") - .05
    add(tb, "clunk", -14); add(tb, "pop", -10, 0, f=880)                        # shell cracks open: FIZZ!
    add(tb + .05, "ep19_fizz", -7, 0, d=1.6)                                    # signature: shell fizz
    add(wf("L3", "dissolve"), "sparkle", -17, .2, n=5)
    add(L["L4"] - .08, "whoosh", -15, 0, d=.35)
    add(L["L4"] + .05, "pop", -12, 0, f=520)                                    # gauge pops in
    add(wf("L4", "soak") - .1, "marker", -13, 0, d=.4)                           # red ring on the gauge
    add(wf("L4", "here") - .1, "boing", -16, 0, f=170)                           # LOW
    add(wf("L4", "here") - .05, "pop", -12, 0, f=420)
    add(L["L5"] - .1, "whoosh", -9, 0, d=.6)                                    # whip into the intestine
    add(L["L5"] + .05, "glide", -14, 0, d=1.0)
    add(wf("L5", "intestine"), "ep19_chirp", -11, .3)                            # checkpoint 2
    add(L["L6"] - .05, "whoosh", -15, 0, d=.35)
    add(wf("L6", "velvet") - .05, "marker", -13, 0, d=.35)                       # red ring on one villus
    add(wf("L6", "velvet") + .1, "marker", -15, .3, d=.3)
    tp = wf("L6", "soak")
    add(tp - .02, "gulp", -3); add(tp, sting(), -6.5); add(tp, "slam", -14); add(tp, "pop", -11, 0, f=600)   # payoff GULP!
    add(tp + .25, "slurp", -16, 0, d=.6)
    add(L["L7"] - .08, "whoosh", -14, 0, d=.35)
    for i in range(10): add(L["L7"] + .05 + i * .1, "tick", -21, -.45 + i * .1)  # floor tiles flip in
    th = wf("L7", "thirty"); add(th, "slam", -9); add(th, "pop", -10, 0, f=980); add(th - .05, "sparkle", -14, 0, n=6)   # 30 m2
    add(L["L8"] - .08, "whoosh", -13, 0, d=.4)                                  # cut to the route map
    add(L["L8"] + .1, "trickle", -18, 0, d=1.2)                             # blood flow
    tl = wf("L8", "liver"); add(tl - .05, "ep19_chirp", -9, -.3)               # checkpoint 3: the liver
    add(tl, "marker", -13, -.3, d=.35); add(tl, "pop", -10, 0, f=760)          # LIVER
    add(wf("L8", "first") - .05, "slam", -11); add(wf("L8", "first"), "pop", -10, .3, f=900)   # 1ST!
    add(L["L9"] - .08, "whoosh", -14, 0, d=.4)
    add(L["L9"] + .05, "ep19_scan", -9, 0, d=1.0)                                # signature: liver scanner
    add(wf("L9", "change"), "pop", -12, 0, f=640)                                # CHANGED
    add(wf("L9", "change") + .1, "blip", -17, .2, n=2)
    tr = wf("L9", "rest"); add(tr - .05, "whoosh", -14, 0, d=.4); add(tr, "ep19_chirp", -11, .3)   # checkpoint 4: the body
    add(tr + .1, "trickle", -15, 0, d=1.3); add(wf("L9", "body"), "sparkle", -16, 0, n=6)
    add(L["L10"] + .05, "whoosh", -15, 0, d=.6)                                  # zoom to the mouth
    return C

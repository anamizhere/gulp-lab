"""EP07 sound: original music (A minor night-pond groove: kalimba + upright bass + brushed percussion;
the X-ray section adds vibraphone arpeggios + halo pad), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 7.5, 8.0

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("A", [0, 3, 7, 10]), ("F", [0, 4, 7, 11]), ("C", [0, 4, 7, 11]), ("G", [0, 4, 7, 10])]   # Am7 Fmaj7 Cmaj7 G7
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 96; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    xs, xe = L["L6"], L["L9"]                          # x-ray section
    s = M.Song(bpm, {"kal": (0, 108, 96, 50, 40), "bass": (1, 32, 104, 64, 20), "vib": (2, 11, 80, 84, 70),
                     "pad": (3, 94, 46, 64, 80), "dr": (9, 0, 62, 64, 30)})
    rif = [(0, 12), (.5, 15), (1, 19), (1.75, 17), (2.5, 15), (3, 12), (3.5, 10)]
    rif2 = [(0, 15), (.75, 12), (1.5, 10), (2, 7), (3, 10), (3.5, 12)]
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4; tb = beat * spb
        xray = xs - .2 <= tb < xe
        for o, iv_, v in ((0, 0, 100), (1.5, 7, 80), (2, 12, 86), (3.5, 7, 76)):   # walking upright bass
            s.add("bass", beat + o, .45, r - 12 + iv_, v)
        m = rif if b % 2 == 0 else rif2
        if not xray:
            for o, st in m: s.add("kal", beat + o, .4, M.n("A4") + st - (0 if b % 4 < 2 else 3), 82)
        else:
            for k in range(8):                                           # x-ray: shimmering vibraphone arpeggio
                s.add("vib", beat + k * .5, .45, r + 24 + iv[k % 4] - 12, 70 + 8 * (k % 2))
            for i in iv: s.add("pad", beat, 4, r + i + 12, 52)
        for k in range(8):                                               # brushed shaker + soft kick
            s.add("dr", beat + k * .5, .1, 70, 30 + (12 if k % 2 else 0))
        s.add("dr", beat, .2, 36, 62); s.add("dr", beat + 2.5, .2, 36, 44)
        if b % 2 == 1: s.add("dr", beat + 3, .2, 39, 40)                 # hand clap
    return M.render(s, END, loop=True, gain=.6)

def sting():
    s = M.Song(120, {"br": (0, 61, 110, 64, 40), "tp": (1, 47, 110, 64, 40), "gl": (2, 9, 90, 64, 70)})
    for i, nn in enumerate(["A4", "C5", "E5"]):
        s.add("br", i * .3, .28 if i < 2 else 1.2, M.n(nn), 112); s.add("gl", i * .3, .5, M.n(nn) + 12, 90)
    s.add("br", .6, 1.2, M.n("A4"), 100); s.add("tp", .6, 1.0, M.n("A2"), 120)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Slow-mo tongue: music drops to a whisper around the snap; twist: brief stop; make room for the GULP sting."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    sn = wf("L2", "snap"); dip(sn - .45, sn + .05, .3)
    gp = wf("L8", "gulp"); dip(gp - .05, gp + 1.1, .25)
    dip(L["L9"] - .02, L["L9"] + .5, .15)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    # frame 0: cricket legs kicking, eyes squeezing (wraps from the end for the loop)
    add(0.02, "squelch", -10, .0, d=.6); add(0.05, "pop", -14, -.3, f=520)
    add(0.3, "chirp", -16, .5, n=2)
    add(END - .85, "squelch", -12, 0, d=.7)                                # 'watch closely' -> eyes start to sink
    add(wf("L11", "watch") - .05, "marker", -14, .3, d=.35)                 # red ring on the eye
    add(L["L2"] - .1, "whoosh", -10, .3, up=False)
    add(L["L2"] + .2, "chirp", -10, .6, n=2)                               # the cricket, unaware
    sn = wf("L2", "snap"); add(sn - .22, "tongue", -3, .4)                 # signature: tongue snap
    add(sn - .02, "slam", -10, .3)
    add(L["L3"], "whoosh", -10, -.2, up=True)
    add(wf("L3", "ten") - .03, "slam", -5); add(wf("L3", "ten") + .12, "boing", -12, 0, f=240)   # jelly wobble
    add(L["L4"] + .05, "pop", -14, -.4, f=700)
    add(wf("L4", "runny") - .05, "pour", -12, 0, d=.6)
    add(wf("L4", "thick") - .05, "stretch", -8, .1, d=.7)
    add(wf("L4", "sticky"), "marker", -12, .2, d=.35)
    add(L["L5"] + .05, "whoosh", -12, .2)
    add(wf("L5", "chew") - .05, "pop", -10, -.4, f=450); add(wf("L5", "chew") + .2, "slam", -12, -.4)
    add(wf("L5", "how") - .02, "pop", -12, .5, f=900)
    add(L["L6"] - .1, "xray", -4, 0, d=.9)                                  # signature: GULP-CAM power-up
    add(wf("L6", "eyes"), "marker", -12, .2, d=.35)
    add(wf("L7", "sink") - .05, "squelch", -4, 0, d=.8)
    add(wf("L8", "shove") - .1, "squelch", -10, -.2, d=.5)
    add(wf("L8", "shove"), "whoosh", -14, -.3)
    gp = wf("L8", "gulp"); add(gp - .03, "gulp", -1); add(gp - .03, sting(), -4)
    add(gp + .3, "boing", -14, 0, f=520)                                    # eye pops back up
    add(L["L9"] - .02, "freeze", -8)
    add(wf("L9", "stopped") + .02, "clunk", -4, .3)
    for i in range(3): add(L["L9"] + .9 + i * .8, "squelch", -16, -.1, d=.3)  # failed swallow tries
    add(L["L10"] + .15, "whoosh", -12, -.3, up=True)
    for i in range(2): add(L["L10"] + .2 + i * .17, "ding", -12, -.3, f=1180)
    for i in range(4): add(L["L10"] + .55 + i * .11, "ding", -12, .3, f=1320 + 60 * i)
    add(L["L10"] + .7, "clunk", -12, .3)
    add(wf("L10", "seventy") - .03, "slam", -4)
    return C

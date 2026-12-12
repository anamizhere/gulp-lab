"""EP12 sound: original music (Bb major 132 bpm game-show funk: brass stabs + slap bass + handclaps; GULP-CAM section drops to
slap bass + warm pad + muted clap), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 7.0, 8.0
PEAK_CEIL_DB = -1.5      # headroom for AAC/true-peak overshoot (GULP + confetti stack)

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("A#", [0, 4, 7]), ("G", [0, 3, 7]), ("D#", [0, 4, 7]), ("F", [0, 4, 7])]   # Bb Gm Eb F (bright game-show turnaround)
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 132; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    cs, ce = L["L9"], L["L11"]                         # GULP-CAM section
    s = M.Song(bpm, {"br": (0, 61, 92, 70, 40), "bs": (1, 36, 104, 64, 10), "pad": (2, 89, 72, 64, 70), "dr": (9, 0, 96, 64, 20)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "2"); beat = b * 4; tb = beat * spb
        cam = cs - .2 <= tb < ce
        # slap bass: syncopated octave pops
        for o, st, v in ((0, 0, 100), (.75, 12, 84), (1.5, 0, 92), (2, 7, 88), (2.75, 12, 82), (3.5, 10 if iv[1] == 4 else 12, 86)):
            s.add("bs", beat + o, .22, r + st, v)
        # drums: kick on 1 and 3-and, claps on 2 and 4, eighth hats
        for o in (0, 2.5): s.add("dr", beat + o, .1, 36, 92)
        for o in (1, 3): s.add("dr", beat + o, .1, 39, 70 if cam else 96)
        for k in range(8): s.add("dr", beat + k * .5, .05, 42, 52 + (14 if k % 2 == 0 else 0))
        if not cam:   # brass stabs on the off-beats (game-show hits)
            for o in ((1.5, 3) if b % 2 == 0 else (.5, 2, 3.5)):
                for i in iv: s.add("br", beat + o, .18, r + 24 + i, 92)
        else:
            for i in iv: s.add("pad", beat, 4, r + 24 + i, 70)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising brass notes in Bb (Bb-D-F) landing on a big Bb with a timpani hit and a cymbal."""
    s = M.Song(120, {"br": (0, 61, 112, 64, 40), "tim": (1, 47, 110, 64, 40), "dr": (9, 0, 100, 64, 30)})
    for i, nn in enumerate(["A#4", "D5", "F5"]):
        s.add("br", i * .26, .24, M.n(nn), 112)
    for nn in ["A#4", "D5", "F5", "A#5"]: s.add("br", .78, 1.3, M.n(nn), 108)
    s.add("tim", .78, 1.0, M.n("A#2"), 122); s.add("dr", .78, 1.0, 49, 100)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Board reset: short stop; twist (ants bite): music drops for the gasp; room for the GULP sting; overnight: thin."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L1", "how") - .05, L["L2"] - .02, .3)
    dip(wf("L6", "wait") - .1, wf("L6", "bite") + .15, .2)
    import os, vo_onsets
    gp, tm = vo_onsets.gulp_tomorrow(os.path.dirname(os.path.abspath(__file__)), wf("L10", "thousand")); dip(gp - .05, gp + 1.2, .25)
    dip(tm, wf("L11", "zero") + .3, .55, ramp=.25)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    # tongue flicks: the real 2.5-per-second rhythm, in the flick shots (cold open / loop, the flick round)
    ph0 = (2 * np.pi / 3) / (2 * np.pi) / 2.5            # flick(T) peaks when 2.5*T + 1/3 is a half-integer
    def flicks(t0, t1, gdb, pan):
        k = np.ceil((t0 * 2.5 + 1 / 3 - .5));
        while True:
            t = (k + .5 - 1 / 3) / 2.5 - .09
            if t >= t1: break
            if t >= t0: add(t % END, "ep12_flick", gdb, pan, seed=1202 + int(k) % 5)
            k += 1
    loop = min(wf("L11", "zero") + .45, END - .35)
    flicks(loop - END, wf("L2", "welcome") - .25, -14, .3)
    flicks(L["L4"] + .1, L["L6"] - .1, -15, .3)
    # cold open: the board rolls a whole day
    t30 = wf("L1", "thirty"); add(t30, "ep12_flap", -10, -.2, n=24, rate=26)
    add(wf("L1", "how") - .05, "pop", -10, .3, f=900)
    add(L["L2"] - .08, "whoosh", -10, .4, d=.45, up=True)                  # whip-pan to the stage
    add(L["L2"] - .02, "ep12_flap", -11, -.2, n=5)                         # board resets to 0
    add(wf("L2", "contest") + .1, "ep12_cheer", -16, 0, d=1.4)
    add(wf("L3", "weapon") - .05, "pop", -12, -.3, f=700)                  # the '?'
    add(wf("L3", "sticky") - .12, "stretch", -12, .2, d=.6)               # tongue unrolls along the tape
    add(wf("L3", "long") - .03, "slam", -8); add(wf("L3", "long"), "marker", -15, .3, d=.35)
    add(wf("L4", "flicks") - .1, "ep12_flap", -14, -.2, n=4)
    add(wf("L4", "fifty"), "ding", -9, -.3, f=1397)                         # meter maxes at 150
    for i in range(8):                                                     # the board flutters as the score climbs
        add(L["L4"] + .3 + i * .55, "ep12_flap", -17, -.2, n=3)
    add(wf("L5", "loaded") - .05, "marker", -15, 0, d=.35)
    add(wf("L6", "wait") - .05, "ep12_buzzer", -12, 0, kind="oops")         # twist buzzer
    b = wf("L6", "bite")
    for i in range(4): add(b - .05 + i * .09, "ep12_bite", -9, .3 - .2 * i)
    add(b, "boing", -14, -.2, f=420)
    add(L["L7"] - .05, "ticktock", -12, -.3, n=4)                          # the minute clock
    add(wf("L7", "leaves") - .05, "whoosh", -14, -.4, d=.5, up=False)
    add(wf("L7", "standing") - .05, "ding", -10, .2, f=1760)               # tick mark: nest left standing
    for t in (L["L8"], wf("L8", "next", 1), wf("L8", "score")):          # next nest, next minute: whip-pans + board flutter
        add(t - .08, "whoosh", -12, 0, d=.35, up=True); add(t + .05, "ep12_flap", -14, -.2, n=6)
    add(L["L9"] - .1, "xray", -6, 0, d=.8)                                 # match cut into GULP-CAM
    add(wf("L9", "teeth") - .05, "pop", -12, .3, f=500)
    add(wf("L9", "stomach"), "squelch", -10, 0, d=.5)
    for k in range(2):
        t = wf("L10", "grind", k); add(t, "squelch", -8, -.2 + .4 * k, d=.45); add(t + .05, "clunk", -14)
    th = wf("L10", "thousand"); add(th - .05, "ep12_flap", -9, -.2, n=10, rate=34)
    add(th, "ep12_buzzer", -9, 0, kind="win"); add(th + .05, "ep12_cheer", -12, 0, d=1.8)
    import os, vo_onsets                                   # Whisper glues 'Gulp!' to 'Tomorrow?': measure from the VO
    gp, _ = vo_onsets.gulp_tomorrow(os.path.dirname(os.path.abspath(__file__)), th); add(gp - .03, "gulp", -1); add(gp - .03, sting(), -5)
    add(wf("L11", "zero") - .05, "ep12_flap", -10, -.2, n=6)               # overnight reset to 0
    return C

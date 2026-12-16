"""EP18 sound: original music (C minor 100 bpm 'quiet escape caper': muted clavinet ostinato + soft timpani pulses + celesta glints;
the X-ray plan stretch thins to clavinet + celesta), new GULP sting at the payoff (the fish snaps at empty water), SFX synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 11.0, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("C", [0, 3, 7]), ("G#", [0, 4, 7]), ("F", [0, 3, 7]), ("G", [0, 4, 7])]     # Cm Ab Fm G
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 100; bars = max(4, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    ps, pe = L["L4"], L["L7"]                                      # X-ray plan stretch: thinner, tiptoe texture
    s = M.Song(bpm, {"clv": (0, 7, 84, 64, 30), "tim": (1, 47, 92, 64, 50), "cel": (2, 8, 78, 70, 70)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4; tb = beat * spb
        plan = ps - .1 <= tb < pe
        pat = [0, 7, 12, 7, 3, 7, 12, 15] if iv[1] == 3 else [0, 7, 12, 7, 4, 7, 12, 16]
        for k in range(8):                                         # muted clavinet: staccato 8th-note sneak
            s.add("clv", beat + k * .5, .22, r - 12 + pat[k], (70 if k % 2 else 84) - (12 if plan else 0))
        if not plan:
            s.add("tim", beat, .9, r - 24, 72)                         # soft timpani pulses on 1 and 3
            s.add("tim", beat + 2, .6, r - 24 + 7, 56)
        if b % 2 == 1 or plan:                                     # celesta glints
            for o, st in ((1.5, 24 + iv[2]), (3, 24 + iv[1] + 12 * (b % 2 == 0))):
                s.add("cel", beat + o, .5, r + st, 60)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting (EP18): 3 rising celesta + clavinet notes in C minor (G, C, Eb) landing on a timpani hit and a low C-minor clavinet chord."""
    s = M.Song(120, {"cel": (0, 8, 110, 64, 60), "clv": (1, 7, 104, 64, 40), "tim": (2, 47, 120, 64, 50)})
    for i, nn in enumerate(["G5", "C6", "D#6"]):
        s.add("cel", i * .26, .3 if i < 2 else 1.2, M.n(nn), 104); s.add("clv", i * .26, .2, M.n(nn) - 12, 92)
    for nn in ["C3", "G3", "C4", "D#4"]: s.add("clv", .52, .5, M.n(nn), 110)
    s.add("tim", .52, 1.2, M.n("C2"), 124)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    snap = TL["lines"]["L8"]["e"] + .02
    dip(snap - .05, snap + 1.2, .25)                                # room for the sting
    dip(wf("L7", "gill") - .05, wf("L7", "gill") + .45, .4)         # twist: the music takes a breath
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    loop = wf("L10", "^but") - .08; snap = TL["lines"]["L8"]["e"] + .02
    add(loop - .05, "whoosh", -13, 0, d=.4)                             # whip back to the X-ray (loop run-up)
    add(loop + .02, "xray", -12, 0, d=.6)
    add(END - .3, "ep18_wriggle", -12, .2, d=.6, n=3)                  # the tail wriggles across the seam
    add(.3, "marker", -15, .2, d=.35)                                   # red ring on the gill
    add(.1, "pop", -12, 0, f=620); add(.3, "pop", -13, 0, f=780)       # hook pops
    add(.6, "ep18_wriggle", -9, .2, d=.9, n=5)                          # signature: rubbery wriggle
    add(wf("L1", "escape"), "ding", -18, 0, f=1320)
    add(L["L2"] - .1, "rewind", -12, 0, d=.4)                           # rewind to the river
    add(L["L2"] - .05, "whoosh", -13, 0, d=.4)
    add(wf("L2", "plan"), "ep18_wriggle", -14, .4, d=.6, n=3)           # eel swims in
    add(wf("L2", "hungry") - .3, "whoosh", -10, .2, d=.5, up=False)     # suction
    gp = wf("L2", "stomach") - .02; add(gp, "gulp", -3); add(gp + .02, "slam", -13)
    add(gp, "pop", -11, 0, f=520)                                        # GULP!
    add(L["L3"] - .08, "whoosh", -13, 0, d=.4)                          # cut to the monitor
    add(wf("L3", "scientist"), "xray", -9, 0, d=.8)                      # screen powers up
    add(wf("L3", "scientist") + .05, "pop", -12, 0, f=740)              # X-RAY
    add(wf("L3", "video") - .1, "marker", -14, 0, d=.35)                 # ring on the eel
    add(L["L4"] - .08, "whoosh", -14, 0, d=.4)
    add(wf("L4", "first"), "pop", -10, 0, f=640); add(wf("L4", "first"), "slam", -14)      # STEP 1
    add(wf("L4", "way") - .1, "marker", -12, 0, d=.6)                    # dotted route drawn
    add(wf("L5", "turns") - .1, "ep18_wriggle", -9, 0, d=.7, n=4)       # it turns
    add(wf("L5", "crawl"), "squelch", -16, 0, d=.45)
    add(wf("L5", "tail") - .05, "pop", -11, 0, f=820)                    # TAIL FIRST
    add(wf("L5", "tail"), "marker", -15, .3, d=.3)                       # red arrow
    add(wf("L6", "^but"), "pop", -10, 0, f=680); add(wf("L6", "^but"), "slam", -14)      # STEP 2
    add(wf("L6", "exit") - .1, "blip", -14, .3, n=1)                    # the mouth EXIT sign flickers
    add(wf("L6", "mouth") - .05, "marker", -11, .3, d=.4)                # red X
    add(wf("L6", "mouth") + .1, "boing", -18, .3, f=180)
    gl = wf("L7", "gill")
    add(gl - .1, "xray", -10, 0, d=.5); add(gl - .05, "slam", -9); add(gl, "pop", -9, 0, f=900)     # twist: GILLS!
    add(gl + .05, "ding", -14, -.2, f=1760)                              # EXIT lights up
    add(gl + .1, "marker", -14, 0, d=.35)
    add(wf("L7", "tail") - .05, "ep18_flup", -6, .1)                    # signature: gill cover flup
    add(wf("L7", "poke") - .05, "ep18_wriggle", -9, .1, d=.6, n=3)
    add(L["L8"] - .08, "whoosh", -13, 0, d=.4)                          # cut back to the river
    add(L["L8"], "ep18_stopwatch", -8, .4, n=10)                        # signature: mission stopwatch
    add(wf("L8", "wriggle") - .05, "ep18_wriggle", -7, -.2, d=1.0, n=6)
    add(wf("L8", "free") - .1, "ep18_flup", -9, -.1)
    add(wf("L8", "free"), "pop", -9, -.3, f=880)                         # FREE!
    add(wf("L8", "free") + .2, "whoosh", -15, -.4, d=.4)                 # darts off
    add(wf("L8", "minute") - .05, "ding", -15, .4, f=1320)               # 1 MIN
    add(snap - .25, "whoosh", -12, .1, d=.3, up=False)                   # lunge
    add(snap, "gulp", -4); add(snap + .02, sting(), -6.5); add(snap + .02, "slam", -13)   # payoff: GULP? at empty water
    add(snap + .5, "boing", -17, 0, f=240)                               # puzzled
    add(L["L9"] - .08, "whoosh", -14, 0, d=.4)
    t9 = wf("L9", "thirty"); add(t9, "slam", -11); add(t9, "pop", -12, 0, f=600)            # 32
    for i in range(8): add(L["L9"] + .05 + i * .12, "tick", -20, -.4 + i * .1)               # icons pop in
    nn = wf("L9", "nine"); add(nn - .05, "sparkle", -12, 0, n=6); add(nn, "slam", -9); add(nn, "pop", -10, 0, f=980)   # 9/32
    add(wf("L9", "escaped") - .05, "pop", -11, 0, f=760)                 # ESCAPED
    add(wf("L10", "most"), "squelch", -22, 0, d=.4)                      # the grey ones dim (soft, not sad)
    return C

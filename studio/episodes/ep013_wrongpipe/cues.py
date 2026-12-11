"""EP13 sound: original music (C minor 80 bpm soap-opera melodrama: piano arpeggios + solo cello, timpani for the dramatic stabs),
GULP sting (lands on a C-major 'happy ending' chord), SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 0.5, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("C", [0, 3, 7]), ("G#", [0, 4, 7]), ("F", [0, 3, 7]), ("G", [0, 4, 7])]   # Cm Ab Fm G (melodrama cadence)
MEL = [[(0, 15), (1.5, 14), (2, 12), (3, 11)], [(0, 12), (2, 15), (3, 20)], [(0, 17), (1, 15), (2, 12), (3, 8)], [(0, 7), (2, 11), (3, 14)]]
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 80; bars = max(6, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    tw0, tw1 = L["L6"], L["L7"]                         # the twist: drop to a dramatic hold
    al0, al1 = L["L8"], L["L10"]                        # wrong tunnel + alarm: urgent cello pulses
    s = M.Song(bpm, {"pno": (0, 0, 92, 58, 60), "vc": (1, 42, 104, 72, 70), "tim": (2, 47, 96, 64, 40)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4; tb = beat * spb
        twist = tw0 - .3 <= tb < tw1; alarm = al0 - .3 <= tb < al1
        if twist:
            for i in iv: s.add("pno", beat, 4, r - 12 + i, 100)            # held low chord + timpani roll
            for k in range(8): s.add("tim", beat + k * .25, .25, M.n("C2"), 60 + 6 * k)
            s.add("vc", beat, 4, r - 12, 96)
            continue
        for k in range(8):                                                  # rolling piano arpeggio (eighths)
            st = (0, 7, 12, 12 + iv[1], 24, 12 + iv[1], 12, 7)[k]
            s.add("pno", beat + k * .5, .55, r + st, 70 if k % 4 else 82)
        if alarm:
            for k in range(8): s.add("vc", beat + k * .5, .3, r - 12 + (0 if k % 2 == 0 else 7), 98)
        else:
            for o, st in MEL[b % 4]: s.add("vc", beat + o, 1.0 if o < 3 else .9, r + st - 12, 88)
        if b % 4 == 0: s.add("tim", beat, .5, M.n("C2"), 70)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising notes (piano + cello) C-Eb-G landing on a bright C-major chord + timpani."""
    s = M.Song(120, {"pno": (0, 0, 110, 64, 50), "vc": (1, 42, 110, 64, 60), "tim": (2, 47, 110, 64, 40)})
    for i, nn in enumerate(["C4", "D#4", "G4"]):
        s.add("pno", i * .3, .28, M.n(nn) + 12, 110); s.add("vc", i * .3, .28, M.n(nn) - 12, 100)
    for nn in ("C5", "E5", "G5", "C6"): s.add("pno", .9, 1.4, M.n(nn), 108)
    s.add("vc", .9, 1.4, M.n("C3"), 104); s.add("tim", .9, 1.0, M.n("C2"), 120)
    return M.render(s, 2.4, loop=False, gain=.7).mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000; g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L5", "breathing") - .05, wf("L5", "safe"), .35)              # the breath pause: music holds its breath too
    c = wf("L9", "cough"); dip(c - .15, c + .25, .3)
    gp = wf("L10", "gulp"); dip(gp - .05, gp + 1.2, .25)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    pre = (L["L12"] - .1) - END
    # loop run-up: crumb rolls in (rumble/whoosh), the flap swings
    add(END + pre + .1, "whoosh", -14, 0, d=1.2, up=False)
    add(END - .35, "ep13_switch", -10, -.3)
    add(.02, "pop", -14, .3, f=500)
    add(wf("L1", "tunnels"), "ding", -16, -.5, f=1047); add(wf("L1", "tunnels") + .2, "ding", -16, .5, f=1319)   # two signals light
    add(wf("L1", "trapdoor") + .1, "ep13_switch", -4, -.3)                         # signature: brass switch
    add(wf("L1", "trapdoor") + .2, "marker", -14, -.3, d=.35)                      # red ring
    add(wf("L1", "which"), "pop", -12, 0, f=900)
    add(L["L2"] - .06, "whoosh", -10, 0, d=.4)
    add(wf("L2", "air"), "pop", -12, -.4, f=1100); add(wf("L2", "food"), "pop", -12, -.4, f=700)
    add(wf("L2", "hallway"), "marker", -12, 0, d=.35)
    add(L["L3"] - .25, "whoosh", -8, 0, d=.45, up=True)                            # zoom-through into the throat
    add(wf("L3", "epiglottis"), "pop", -10, 0, f=820); add(wf("L3", "epiglottis") + .1, "marker", -14, .3, d=.3)
    add(wf("L3", "flap"), "boing", -16, -.3, f=380)
    add(L["L4"] - .05, "xray", -10, 0, d=.6)                                       # GULP-CAM on
    add(wf("L4", "swallow") + .02, "ep13_switch", -3, -.3)
    add(wf("L4", "swings") + .1, "whoosh", -16, .1, d=.5, up=False)
    add(wf("L5", "breathing"), "freeze", -12)
    add(wf("L5", "safe"), "ding", -8, .3, f=1568)
    add(wf("L6", "tonight") - .05, "slam", -10)                                    # melodrama thunder
    add(wf("L6", "joke") + .05, "ep13_laugh", -10, .3, n=4)
    add(wf("L7", "laugh"), "ep13_laugh", -14, -.3, n=3)
    add(wf("L7", "late") - .05, "ep13_switch", -10, -.3)                           # the flap swings - too late
    add(L["L8"] - .1, "whoosh", -10, -.3, d=.8, up=False)                          # rolling down the wrong tunnel
    add(wf("L8", "wrong"), "marker", -12, -.3, d=.35); add(wf("L8", "wrong") + .05, "boing", -14, -.3, f=220)
    add(wf("L9", "alarm") - .1, "ep13_bell", -6, .4, d=1.4)                        # signature: signal-box alarm bell
    c = wf("L9", "cough"); add(c - .03, "ep13_cough", -2, -.2); add(c, "slam", -12)
    add(wf("L9", "shoots"), "whoosh", -10, 0, d=.5, up=True)
    add(wf("L10", "track") - .1, "ep13_switch", -6, -.3)
    gp = wf("L10", "gulp"); add(gp - .03, "gulp", -4); add(gp - .03, sting(), -6.5)
    add(wf("L11", "hundreds"), "slam", -10); add(wf("L11", "hundreds") + .02, "pop", -8, 0, f=600)
    return C

"""EP10 sound: original music (G major 124 bpm 'beach race': steel drums + nylon-string strum + shaker; the salty-trouble section
(L5-L9) thins to a minor-leaning guitar pulse), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, -1.0, 8.0

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("G", [0, 4, 7]), ("D", [0, 4, 7]), ("E", [0, 3, 7]), ("C", [0, 4, 7])]          # I V vi IV (sunny)
CH_T = [("E", [0, 3, 7]), ("C", [0, 4, 7]), ("A", [0, 3, 7]), ("B", [0, 4, 7])]         # trouble: Em C Am B
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 124; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    ts, te = L["L5"], L["L10"]                         # salty-trouble section
    s = M.Song(bpm, {"st": (0, 114, 92, 70, 50), "gt": (1, 24, 96, 54, 40), "bs": (2, 32, 96, 64, 20), "sh": (9, 0, 70, 64, 20)})
    for b in range(bars):
        beat = b * 4; tb = beat * spb; trouble = ts - .2 <= tb < te
        root, iv = (CH_T if trouble else CH)[b % 4]; r = M.n(root + "3")
        for k, o in enumerate((0, 1, 1.5, 2.5, 3)):                        # nylon strum pattern
            for j, i in enumerate(iv): s.add("gt", beat + o + j * .02, .45, r + i + (12 if j == 0 else 0), 78 if k == 0 else 62)
        s.add("bs", beat, .9, r - 12, 88); s.add("bs", beat + 2, .9, r - 12 + 7, 76)
        for k in range(8):                                                 # shaker eighths
            if trouble and k % 2: continue
            s.add("sh", beat + k * .5, .1, 82, 58 + (10 if k % 2 == 0 else 0))
        if not trouble:                                                    # steel-drum hook
            mel = [(0, 12 + iv[2]), (.5, 24), (1.5, 12 + iv[2]), (2, 12 + iv[1]), (3, 12 + iv[2])] if b % 2 == 0 else [(0, 24), (1, 24 + 2), (1.5, 12 + iv[2]), (2.5, 12 + iv[1])]
            for o, st in mel: s.add("st", beat + o, .4, r + 12 + st, 74)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting: 3 rising steel-drum + brass notes in G (G A B) landing on a bright G chord."""
    s = M.Song(120, {"br": (0, 61, 110, 64, 40), "st": (1, 114, 110, 64, 60)})
    for i, nn in enumerate(["G5", "A5", "B5"]):
        s.add("br", i * .26, .24, M.n(nn), 108); s.add("st", i * .26, .4, M.n(nn) + 12, 100)
    for nn in ("G4", "B4", "D5", "G5"): s.add("br", .52, 1.2, M.n(nn), 100)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Hard stop before the 3.5% slam, a dip on SQUEEZE and on the OUT>IN twist, and room for the GULP sting."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    th = wf("L4", "three"); dip(th - .35, th + .02, .2)
    sq = wf("L5", "squeeze"); dip(sq - .05, sq + .4, .35)
    dr = wf("L8", "drank"); dip(dr - .3, dr + .05, .25)
    gp = wf("L10", "gulp"); dip(gp - .05, gp + 1.1, .25)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    pre = (L["L11"] - .1) - END                                           # loop run-up (negative times wrap to the end)
    add(END + pre + .02, "rewind", -8, 0, d=.8)                            # back to the start
    add(END - .9, "sparkle", -10, .4)                                     # salt reaches the right cell
    add(END - .85, "deflate", -6, .4, d=1.6)                              # signature: the cell shrivels (across the seam)
    add(0.05, "glug", -12, -.4, n=2)
    add(wf("L1", "how") - .05, "marker", -12, .3, d=.35)                  # red ring on the shrinking cell
    add(wf("L2", "race"), "beep", -6); add(wf("L2", "fresh") + .1, "beep", -6); add(wf("L2", "versus"), "beep", -6)   # signature: start lights
    add(wf("L2", "fresh"), "pop", -12, -.4, f=700); add(wf("L2", "seawater"), "pop", -12, .4, f=520)
    add(wf("L2", "versus") - .1, "whoosh", -12, 0, d=.4, up=True)
    add(wf("L2", "cell"), "boing", -14, -.3, f=420); add(wf("L2", "cell") + .12, "boing", -14, .3, f=380)
    add(wf("L2", "each") + .1, "beep", -4, 0, go=True)
    add(L["L3"] - .1, "xray", -7, 0, d=.8)                                # match cut into GULP-CAM
    add(L["L3"] + .1, "glug", -6, 0, n=3)
    add(wf("L3", "cell") - .3, "whoosh", -12, 0, d=.4, up=False)
    add(wf("L3", "plumps") - .15, "inflate", -4, 0)                       # signature: cell inflates
    add(wf("L3", "plumps") + .15, "ding", -12, .3, f=1568)                # tick mark
    add(L["L4"] - .05, "sparkle", -10, -.3)
    th = wf("L4", "three"); add(th - .03, "slam", -4); add(th, "pop", -10, 0, f=900)
    add(wf("L4", "salt"), "marker", -12, -.3, d=.35); add(wf("L4", "salt") + .05, "pop", -12, .3, f=640)
    add(L["L5"], "sparkle", -9, .2, n=8)
    add(wf("L5", "pulls"), "whoosh", -11, .3, d=.6, up=True)
    add(wf("L5", "out"), "pop", -12, .4, f=1100); add(wf("L5", "out") + .08, "pop", -12, -.4, f=1000)
    sq = wf("L5", "squeeze"); add(sq - .15, "deflate", -2, 0, d=.7); add(sq, "slam", -10)
    add(L["L6"] - .05, "pop", -10, 0, f=360)                              # kidney pops in
    add(wf("L6", "kidneys") + .1, "sparkle", -12, -.5)
    add(wf("L6", "flush"), "pour", -9, -.2, d=.9)
    add(L["L7"] - .1, "whoosh", -12, 0, d=.4)
    add(wf("L7", "urine"), "pop", -11, -.2, f=760)
    add(wf("L7", "salty"), "marker", -12, 0, d=.4)
    add(wf("L7", "seawater"), "pop", -11, .2, f=540); add(wf("L7", "seawater") + .2, "marker", -11, -.2, d=.35)
    add(wf("L7", "seawater") + .35, "boing", -10, -.4, f=160)            # red X
    add(L["L8"], "pop", -12, -.3, f=800); add(wf("L8", "spend"), "pop", -12, .3, f=600)
    add(wf("L8", "extra") - .1, "pour", -10, .3, d=1.0)
    dr = wf("L8", "drank"); add(dr - .03, "slam", -3); add(dr + .05, "pop", -10, 0, f=500)
    add(L["L9"] - .15, "whoosh", -11, 0, d=.45)
    add(wf("L9", "drier"), "deflate", -9, 0, d=.6); add(wf("L9", "drier") + .1, "marker", -12, 0, d=.3)
    add(L["L10"] - .1, "whoosh", -6, 0, d=.45, up=True)                   # whip-pan to the finish
    add(wf("L10", "finish") - .05, "bell", -6, 0)                            # signature: finish bell
    gp = wf("L10", "gulp"); add(gp - .03, "gulp", -1); add(gp - .03, sting(), -4)
    add(wf("L10", "winner"), "ding", -10, .3, f=1975); add(wf("L10", "winner"), "marker", -12, 0, d=.35)
    return C

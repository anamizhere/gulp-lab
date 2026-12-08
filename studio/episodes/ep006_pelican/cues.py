"""EP06 sound: original music (F major, bouncy 'sports replay'), GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, -15.0, 9.0

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]
    return L, wf

CH = [("F", [0, 4, 7]), ("D", [0, 3, 7]), ("Bb", [0, 4, 7]), ("C", [0, 4, 7])]
def music(TL, END):
    bpm0 = 116; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END
    s = M.Song(bpm, {"pizz": (0, 45, 92, 44, 30), "bass": (1, 32, 105, 64, 20), "mar": (2, 12, 84, 84, 50), "dr": (9, 0, 70, 64, 30), "pad": (3, 89, 50, 64, 60)})
    mel = [(0, 7), (.5, 9), (1, 12), (2, 9), (2.5, 7), (3, 5)]          # marimba motif (scale degrees in semitones from root F5)
    mel2 = [(0, 12), (.75, 10), (1.5, 9), (2, 7), (3, 4), (3.5, 5)]
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3"); beat = b * 4
        for k in range(4):   # pizzicato chord stabs on 1 and the "and" of 2, 4
            for off in (0, 1.5, 3) if k == 0 else ():
                for i in iv: s.add("pizz", beat + off, .4, r + 12 + i, 78 + (8 if off == 0 else 0))
        for k, (o, iv_) in enumerate([(0, 0), (1, 7), (2, 12), (3, 7)]):   # bouncy bass
            s.add("bass", beat + o, .45, r - 12 + iv_, 96 if k == 0 else 80)
        for i in iv: s.add("pad", beat, 4, r + i + 12, 40)
        m = mel if b % 2 == 0 else mel2
        if b % 8 not in (6, 7):
            for o, st in m: s.add("mar", beat + o, .35, M.n("F5") + st - (0 if b % 4 < 2 else 2), 70)
        for k in range(8):   # light hats + brushy kick/snare
            s.add("dr", beat + k * .5, .1, 42, 38 + (10 if k % 2 == 0 else 0))
        s.add("dr", beat, .2, 36, 70); s.add("dr", beat + 2, .2, 38, 48); s.add("dr", beat + 2.75, .1, 36, 40)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    s = M.Song(120, {"br": (0, 61, 110, 64, 40), "tp": (1, 47, 110, 64, 40), "gl": (2, 9, 90, 64, 70)})
    for i, nn in enumerate(["F4", "A4", "C5"]):
        s.add("br", i * .3, .28 if i < 2 else 1.2, M.n(nn), 112); s.add("gl", i * .3, .5, M.n(nn) + 12, 90)
    s.add("br", .6, 1.2, M.n("F4"), 100); s.add("tp", .6, 1.0, M.n("F2"), 120)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Replay = the music rewinds (reversed + pitched), freeze = music drops out, then returns."""
    L, wf = _t(TL); SR = 48000
    a, b = int(L["L2"] * SR), int(L["L3"] * SR)
    seg = mus[a:b][::-1].copy()
    fade = np.minimum(1, np.minimum(np.arange(len(seg)), np.arange(len(seg))[::-1]) / (0.05 * SR))[:, None]
    mus[a:b] = seg * fade * 0.8
    f0, f1 = int(L["L6"] * SR), int(L["L7"] * SR)
    g = np.ones(len(mus)); ramp = int(.08 * SR)
    g[f0:f1] = 0.12; g[f0:f0 + ramp] = np.linspace(1, .12, ramp); g[f1 - ramp:f1] = np.linspace(.12, 1, ramp)
    gp = wf("L10", "gulp"); i0 = int((gp - .05) * SR); i1 = int((gp + 1.1) * SR)
    g[i0:i1] = np.minimum(g[i0:i1], 0.25)     # make room for the sting
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    add(-0.75 + TL["end"], "whoosh", -6, .3, up=True)                     # whip into the loop
    add(0.02, "pour", -12, .2); add(0.0, "pop", -14, -.3, f=520)         # frame 0: water pouring, hook text pop
    add(0.9, "tick", -10); add(1.8, "tick", -10)                          # GULP IN 3..2..
    add(L["L2"] - .1, "rewind", -6, 0.0, d=max(.6, L["L3"] - L["L2"]))   # signature: tape rewind
    add(L["L2"] + .1, "whoosh", -10, -.4, up=False)
    add(L["L3"], "whoosh", -6, .2, d=max(.5, wf("L3", "splash") - L["L3"]), up=False)
    add(wf("L3", "sixty") , "pop", -12, .5, f=700)
    add(L["L3"] + .1, "marker", -12, -.3, d=.8)
    add(wf("L3", "splash") - .02, "splash", -2)
    add(L["L4"] + .2, "pour", -14, 0, d=1.2)
    add(wf("L4", "three") - .02, "slam", -5)
    add(L["L5"], "whoosh", -10, -.2); add(L["L5"] + .15, "marker", -12, -.4, d=.35)
    for i in range(3): add(wf("L5", "three") + i * .18, "pop", -9, -.4 + .4 * i, f=500 + 120 * i)
    add(wf("L5", "three") + .1, "slam", -8)
    add(L["L6"] - .02, "freeze", -4)
    add(L["L6"] + .35, "marker", -10, .2, d=.5); add(L["L6"] + .5, "pop", -14, f=800)
    add(L["L6"] + 1.2, "marker", -10, -.2, d=.45); add(L["L6"] + 1.4, "pop", -14, f=650)
    add(L["L7"] + .25, "pour", -6, 0, d=max(1.0, L["L8"] - L["L7"] - .2))
    for i in range(3): add(L["L7"] + .5 + i * .12, "pop", -16, -.3 + .3 * i, f=900)
    add(L["L8"] + .05, "whoosh", -8, .5, up=False); add(L["L8"] + .2, "pop", -12, f=400)
    add(L["L8"] + .4, "flap", -8, .5)
    add(wf("L9", "gull") - .05, "gull", -5, .35)                          # signature: gull call
    add(wf("L9", "gull") + .5, "pop", -12, .5, f=760)
    add(L["L10"] + .1, "pop", -12, f=600)
    add(wf("L10", "back") - .1, "whoosh", -8, -.2, up=True)
    add(wf("L10", "back") + .1, "gull", -9, .6); add(wf("L10", "back") + .15, "flap", -8, .6, n=6)
    add(wf("L10", "gulp") - .03, "gulp", -1)
    add(wf("L10", "gulp") - .03, sting(), -4)
    add(L["L11"] + .05, "pop", -12, f=500)
    add(wf("L11", "chew"), "boing", -10, 0, f=260)
    add(L["L12"] + .3, "pop", -14, -.5, f=900); add(L["L12"] + .6, "pop", -14, .5, f=1000)
    return C

"""EP20 sound: original music (F major 84 bpm 'gentle courtroom-jazz shuffle': walking acoustic upright bass + celesta + brushed
snare; the dark-mouth line drops to bass + celesta, the sperm-whale twist drops the drums for a bar), new GULP sting at the payoff
(the sperm whale gulps the giant squid), signature SFX (wooden gavel knocks, rubber ink-stamp thunk, whale 'ptoo' spit burble)."""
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

CH = [("F", [0, 4, 7, 11]), ("D", [0, 3, 7, 10]), ("G", [0, 3, 7, 10]), ("C", [0, 4, 7, 10])]     # Fmaj7 Dm7 Gm7 C7
WALK = [[0, 4, 7, 9], [0, 3, 7, 5], [0, 3, 5, 6], [0, 4, 7, -1]]
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 84; bars = max(4, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    s = M.Song(bpm, {"bass": (0, 32, 112, 64, 30), "cel": (1, 8, 78, 74, 70), "dr": (9, 0, 66, 60, 25)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "2"); beat = b * 4; tb = beat * spb
        dark = L["L3"] - .1 <= tb < L["L4"]; twist = L["L7"] - .1 <= tb < L["L8"]
        for k, st in enumerate(WALK[b % 4]): s.add("bass", beat + k, .9, r + st, 98 if k == 0 else 82)      # walking upright bass
        for o, st in ((.66, iv[1]), (2.66, iv[2]), (3.33, iv[3])):                                           # celesta answers (swung)
            s.add("cel", beat + o, .5, r + 24 + st, 60 if dark else 68)
        if b % 2 == 0: s.add("cel", beat + 1.33, .6, r + 36 + iv[2], 56)
        if not dark and not twist:
            for k in range(4):
                s.add("dr", beat + k, .3, 40 if k % 2 else 38, 40 if k % 2 else 34)        # brushed snare (soft) on every beat
                s.add("dr", beat + k + .66, .2, 42, 34)                                       # swung closed hat
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting (EP20): 3 descending-then-up celesta notes (C6, A5, F5) landing on a low upright-bass F + celesta F major chord."""
    s = M.Song(120, {"cel": (0, 8, 112, 64, 70), "bass": (1, 32, 110, 64, 40)})
    for i, nn in enumerate(["C6", "A5", "F5"]): s.add("cel", i * .24, .3 if i < 2 else 1.2, M.n(nn), 108)
    for nn in ["F4", "A4", "C5", "F5"]: s.add("cel", .5, 1.2, M.n(nn), 96)
    s.add("bass", .5, 1.4, M.n("F2"), 120); s.add("bass", .5, 1.4, M.n("F1"), 100)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    tg = wf("L8", "squid") + .3
    dip(tg - .05, tg + 1.2, .25)                                     # room for the sting
    tm = wf("L10", "myth"); dip(tm - .05, tm + .6, .45)             # the verdict lands
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    sw = wf("L11", "swim"); loop = sw - .05; pre = loop - END
    # shot A (time relative to the loop): the humpback rises, opens up and engulfs the diver around frame 0
    for ta in (-1.4, -.55):
        t = ta if ta >= 0 else END + ta
        if t >= loop: add(t, "whoosh", -13 if ta < -1 else -10, 0, d=.7, up=ta < -1)
    add(END - .6, "suction", -14); add(END - .55, "ep14_burble", -18, .2, n=6, d=.8)
    add(.02, "glug", -16, 0, n=2); add(.15, "pop", -12, 0, f=620); add(.3, "pop", -13, 0, f=780)       # hook pops
    add(.4, "slurp", -18, 0, d=.6)
    tc = wf("L1", "court"); ts = wf("L1", "session")
    add(tc - .1, "whoosh", -14, 0, d=.35)
    add(ts - .2, "ep20_gavel", -6, -.15)                                       # signature: two gavel raps
    add(L["L2"] - .08, "whoosh", -14, 0, d=.4)
    add(wf("L2", "exhibit") - .05, "ep20_inkstamp", -11, .2)                  # evidence tag slaps in
    add(wf("L2", "exhibit") + .1, "pop", -13, 0, f=520)
    add(wf("L2", "humpback"), "glide", -16, 0, d=.9)
    add(wf("L2", "scoop") - .1, "suction", -11); add(wf("L2", "scoop"), "splash", -14)
    add(wf("L2", "diver") - .05, "marker", -13, .2, d=.35)                   # red ring
    add(L["L3"] - .08, "whoosh", -13, 0, d=.4, up=False)                     # inside the dark mouth
    add(L["L3"] + .05, "ep14_burble", -17, 0, n=6, d=1.2)
    add(L["L3"] + .05, "ticktock", -16, 0, n=4, bpm=150)                     # timer runs
    add(wf("L3", "thirty"), "pop", -10, 0, f=900); add(wf("L3", "thirty"), "slam", -15)   # 30 s
    add(L["L4"] - .08, "whoosh", -12, 0, d=.35)
    add(wf("L4", "spat") - .05, "ep20_ptoo", -6)                               # signature: whale spit
    add(wf("L4", "spat") + .05, "pop", -12, .2, f=700); add(wf("L4", "spat") + .1, "splash", -12, -.2)
    add(L["L5"] - .1, "xray", -11, 0, d=.9)                                # cut into GULP-CAM
    add(wf("L5", "throat"), "marker", -13, 0, d=.35); add(wf("L5", "throat") + .05, "ding", -18, 0, f=1320)
    add(wf("L5", "fist") - .05, "pop", -10, 0, f=640); add(wf("L5", "fist"), "marker", -15, 0, d=.3)
    add(L["L6"] - .08, "whoosh", -13, 0, d=.6)
    add(L["L6"] + .1, "sonar", -19, -.2, f=990, d=1.2)                   # far whale call (synthetic)
    add(wf("L6", "narrow") - .1, "xray", -15, 0, d=.6)
    add(wf("L6", "narrow"), "marker", -13, .2, d=.35); add(wf("L6", "narrow") + .02, "pop", -11, 0, f=820)
    add(wf("L7", "but"), "ep20_gavel", -8, -.15, n=1)                         # twist: a single knock
    add(wf("L7", "exhibit") - .05, "ep20_inkstamp", -11, .2); add(wf("L7", "exhibit") + .1, "pop", -13, 0, f=480)
    add(wf("L7", "sperm") - .15, "whoosh", -9, 0, d=.5)                        # whip to the deep
    add(wf("L7", "sperm") + .05, "ep14_burble", -15, 0, n=8, d=1.0)
    add(L["L8"] - .08, "xray", -12, 0, d=.8)
    add(wf("L8", "throat"), "marker", -13, 0, d=.35)
    add(wf("L8", "giant") - .05, "stretch", -14, 0, d=.6)
    tg = wf("L8", "squid") + .3
    add(tg - .02, "gulp", -3); add(tg, sting(), -6.5); add(tg, "slam", -14); add(tg, "pop", -11, 0, f=600)   # payoff GULP!
    add(wf("L8", "person") - .05, "sparkle", -15, 0, n=5); add(wf("L8", "person"), "pop", -12, 0, f=540)
    add(wf("L8", "person") + .05, "marker", -15, -.2, d=.35)
    add(L["L9"] - .08, "whoosh", -14, 0, d=.4)
    add(wf("L9", "ever") - .15, "flap", -14, 0, n=2)                          # case file opens
    for i in range(3): add(wf("L9", "ever") + .15 * i, "marker", -19, -.2 + .2 * i, d=.25)
    add(wf("L9", "anyone"), "pop", -12, 0, f=760)                              # ?
    to = wf("L10", "once"); add(to, "slam", -9); add(to, "pop", -10, 0, f=980); add(to + .05, "marker", -14, 0, d=.35)   # 0 CASES
    tm = wf("L10", "myth")
    add(tm - .25, "ep20_gavel", -8, -.2, n=1); add(tm - .02, "ep20_inkstamp", -4); add(tm, "slam", -12)   # MYTH stamp
    add(L["L11"] + .2, "whoosh", -16, 0, d=.6)
    return C

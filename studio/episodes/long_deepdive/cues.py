"""LONG sound: original music per chapter (MIDI -> FluidSynth/FluidR3_GM), a recurring 'night hall' theme, new signature SFX
(marble footsteps in a big hall, glass-case chime), a new GULP sting played at every exhibit's payoff, SFX synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 5.0, 9.0
PEAK_CEIL_DB = -1.5
SR = 48000

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

# ------------------------------------------------------------------ music
# (bpm, key root, chord degrees per bar as (semitones, quality), instruments {name: (ch, prog, vol, pan, rev)}, style)
MAJ, MIN, M7, m7 = [0, 4, 7], [0, 3, 7], [0, 4, 7, 11], [0, 3, 7, 10]
SPEC = {
 "hall":  (72, "D3", [(0, m7), (-4, M7), (-2, M7), (-5, m7)], {"cel": (0, 8, 96, 70, 100), "str": (1, 49, 84, 58, 100), "bs": (2, 32, 90, 64, 40)}, "hall"),
 "ch1":   (96, "E3", [(0, MAJ), (5, MAJ), (-3, MIN), (7, MAJ)], {"gtr": (0, 24, 100, 50, 50), "fl": (1, 73, 86, 80, 70), "bs": (2, 32, 92, 64, 30)}, "breezy"),
 "ch2":   (88, "G3", [(0, m7), (-4, M7), (-7, m7), (-2, M7)], {"mar": (0, 12, 104, 54, 40), "cl": (1, 71, 84, 76, 60), "bs": (2, 32, 92, 64, 30)}, "bouncy"),
 "ch3":   (100, "C3", [(0, MIN), (-4, MAJ), (-2, MAJ), (-5, MIN)], {"piz": (0, 45, 104, 50, 40), "vib": (1, 11, 86, 80, 80), "bs": (2, 33, 92, 64, 20)}, "sneaky"),
 "ch4":   (104, "A2", [(0, MAJ), (-2, MAJ), (5, MAJ), (0, MAJ)], {"kal": (0, 108, 100, 50, 50), "bs": (1, 32, 96, 64, 30), "sh": (9, 0, 70, 70, 20)}, "groove"),
 "ch5":   (66, "F#3", [(0, m7), (-4, M7), (-7, m7), (-5, [0, 4, 7, 10])], {"pad": (0, 89, 92, 64, 90), "pno": (1, 0, 100, 58, 70), "gls": (2, 92, 70, 80, 110)}, "deep"),
 "ch6":   (84, "D3", [(0, m7), (5, [0, 4, 7, 10]), (0, m7), (3, M7)], {"mar": (0, 12, 96, 50, 50), "vc": (1, 42, 88, 74, 70), "bs": (2, 38, 92, 64, 30)}, "pulse"),
}

def compose(key, dur):
    bpm0, root, prog, tracks, style = SPEC[key]
    bars = max(2, round(dur * bpm0 / 240)); bpm = bars * 240 / dur
    s = M.Song(bpm, tracks); r0 = M.n(root); names = list(tracks)
    for b in range(bars):
        st, q = prog[b % len(prog)]; r = r0 + st; beat = b * 4
        a, bb = names[0], names[1]
        if style == "hall":
            for i, nn in enumerate([q[0], q[2], q[1] + 12, q[-1] + 12]): s.add("cel", beat + i * .75, 1.2, r + 12 + nn, 70 - 6 * i)
            for nn in q: s.add("str", beat, 4, r + nn, 58)
            s.add("bs", beat, 3.5, r - 12, 70)
        elif style == "breezy":
            for i in range(8): s.add("gtr", beat + i * .5, .45, r + q[i % len(q)] + (12 if i % 4 == 3 else 0), 72 if i % 2 == 0 else 58)
            if b % 2 == 0: s.add("fl", beat + 1, 1.5, r + 24 + q[1], 66); s.add("fl", beat + 2.5, 1.2, r + 24 + q[2], 60)
            s.add("bs", beat, 1.5, r - 12, 80); s.add("bs", beat + 2, 1.5, r - 12 + 7, 70)
        elif style == "bouncy":
            for i, o in enumerate((0, .75, 1.5, 2.5, 3.25)): s.add("mar", beat + o, .4, r + 12 + q[i % len(q)], 80 - 6 * (i % 2))
            if b % 2 == 1: s.add("cl", beat, 2, r + 12 + q[2], 60); s.add("cl", beat + 2, 2, r + 12 + q[1], 56)
            for o in (0, 1.5, 2.5): s.add("bs", beat + o, .5, r - 12, 78)
        elif style == "sneaky":
            for i in range(8): s.add("piz", beat + i * .5, .3, r + (q[i % 3] if i % 2 else 0) - (12 if i % 4 == 0 else 0), 84 if i % 2 == 0 else 66)
            if b % 2 == 1: s.add("vib", beat + 3, 1.0, r + 24 + q[1], 64)
            for o in (0, 2): s.add("bs", beat + o, 1.0, r - 12, 82)
        elif style == "groove":
            for i, o in enumerate((0, .5, 1.5, 2, 3)): s.add("kal", beat + o, .4, r + 12 + q[i % 3] + (12 if i == 4 else 0), 78)
            for o in (0, .75, 2, 2.75): s.add("bs", beat + o, .4, r - 12 + (7 if o == 2 else 0), 82)
            for i in range(8): s.add("sh", beat + i * .5, .1, 70, 50 if i % 2 else 64)          # GM 70 = maracas
        elif style == "deep":
            for nn in q: s.add("pad", beat, 4, r + nn, 60)
            s.add("pno", beat, 2.5, r - 12, 80); s.add("pno", beat + 2.5, 1.4, r - 5, 62)
            if b % 2 == 1: s.add("gls", beat + 3, 1.5, r + 24 + q[1], 48)
        elif style == "pulse":
            for i in range(8): s.add("mar", beat + i * .5, .35, r + 12 + q[(i * 2) % len(q)], 70 if i % 2 == 0 else 54)
            s.add("vc", beat, 4, r + q[1], 60)
            for o in (0, .5, 2, 2.5): s.add("bs", beat + o, .4, r - 12, 80 if o in (0, 2) else 60)     # a heartbeat bass
    return M.render(s, dur + 1.5, loop=False, gain=.55)

def music(TL, END):
    N = int(round(END * SR)); out = np.zeros((N, 2), np.float32)
    segs = []
    for cc in TL["chapters"]:
        key = cc["id"] if cc["id"] in SPEC else "hall"
        if cc["id"] in ("ch1", "ch2", "ch3", "ch4", "ch5", "ch6"):
            segs.append(("hall", cc["start"], cc["vo"]))      # exhibit card: the hall theme
            segs.append((key, cc["vo"], cc["end"]))
        elif cc["id"] == "ch0": segs.append(("ch5", 0.0, cc["end"]))      # cold open in the abyss
        else: segs.append(("hall", cc["start"], cc["end"] if cc["id"] != "ch7" else END))
    # extend each to the next segment start, crossfade 0.35 s
    segs.sort(key=lambda x: x[1])
    for i, (k, a, b) in enumerate(segs):
        b = segs[i + 1][1] if i + 1 < len(segs) else END
        x = compose(k, max(1.0, b - a)); s0 = int(a * SR)
        fade = int(.35 * SR); x = x.copy(); x[:fade] *= np.linspace(0, 1, fade)[:, None]
        e = min(N, s0 + len(x)); seg = x[:e - s0]
        tail_from = int((b - a) * SR)
        if tail_from < len(seg): seg[tail_from:] *= np.linspace(1, 0, len(seg) - tail_from)[:, None]
        out[s0:e] += seg
    return out

def music_fx(mus, TL):
    L, wf = _t(TL); g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = max(0, int(t0 * SR)), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl)
        g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    for t in payoffs(TL): dip(t - .05, t + 1.3, .25)      # room for each GULP sting
    return mus * g[:, None]

# ------------------------------------------------------------------ new SFX
def footstep(seed=0, hall=1.0):
    """signature (LONG): a soft shoe on marble in a big hall: heel click + low body + long stone reverb."""
    x = S.hp(S.noise(.05, seed), 1800) * S.env(int(.05 * SR), .001, .015) * .7
    t = np.arange(int(.12 * SR)) / SR
    body = (np.sin(2 * np.pi * 140 * t) * np.exp(-t * 40)).astype(np.float32) * .5
    y = np.zeros(int(.2 * SR), np.float32); y[:len(x)] += x; y[:len(body)] += body
    return S.norm(S.reverb(y, wet=.45 * hall, d=1.8, decay=2.6, bright=4000), .6)

def chime():
    """signature (LONG): glass display-case chime: two inharmonic glassy partials + shimmer + hall reverb."""
    t = np.arange(int(1.6 * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((1568, .6, 3), (2349, .35, 4), (3951, .2, 6), (4699, .12, 7)))
    return S.norm(S.reverb(x.astype(np.float32), wet=.35, d=1.6, decay=3, bright=7000), .5)

def sting():
    """GULP sting (LONG): celesta 3-note rise (the hall motif) landing on a warm low string + piano chord."""
    s = M.Song(120, {"cel": (0, 8, 116, 64, 70), "pno": (1, 0, 112, 64, 50), "str": (2, 49, 100, 64, 80)})
    for i, nn in enumerate(["A5", "D6", "F6"]):
        s.add("cel", i * .26, .3 if i < 2 else 1.4, M.n(nn), 112)
    for nn in ("D2", "A2", "D3"): s.add("pno", .52, 1.5, M.n(nn), 112)
    s.add("str", .52, 1.7, M.n("F4"), 92)
    return M.render(s, 2.4, loop=False, gain=.7).mean(1).astype(np.float32)

def payoffs(TL):
    L, wf = _t(TL)
    return [wf("P9", "gulp"), wf("F9", "swallow"), wf("S9", "back"), wf("A8", "muscular") - .2, L["W6"], wf("Y5", "forty")]

# ------------------------------------------------------------------ cues
def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]; CH = {c["id"]: c for c in TL["chapters"]}
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((max(0.0, t), name, gdb, kw, pan))
    ST = sting(); FS = [footstep(i) for i in range(4)]; CHM = chime()
    # cold open
    add(0.0, "ep14_beam", -12, .2, d=1.6)
    add(wf("C1", "four") - .05, "slam", -9); add(wf("C1", "four"), "pop", -10, 0, f=560)
    add(L["C2"] - .2, "whoosh", -12, 0, d=.8, up=False)
    for i in range(6): add(wf("C2", "six") - .2 + i * .12, "ding", -22, -.5 + .2 * i, f=1320 + 110 * i)
    add(wf("C3", "heart") - .05, "marker", -14, .4, d=.35); add(wf("C3", "grow"), "ep16_heartpump", -10, .4, n=2)
    t = CH["title"]; add(t["start"] + .1, CHM, -10)
    for i in range(6): add(t["start"] + .25 + i * .3, "pop", -18, -.6 + .24 * i, f=500 + 60 * i)
    add(t["start"] + 2.2, "slam", -10); add(t["start"] + 2.2, "sparkle", -14, 0, n=6)
    # exhibit cards: footsteps, plaque, chime, push into the glass
    for cid in ("ch1", "ch2", "ch3", "ch4", "ch5", "ch6"):
        c = CH[cid]; t0, t1 = c["start"], c["vo"]
        for k in range(3): add(t0 + .1 + k * .42, FS[(k + int(cid[-1])) % 4], -10, -.3 + .3 * k)
        add(t0 + .35, "pop", -12, 0, f=420); add(t0 + .9, CHM, -11, .1)
        add(t1 - .55, "whoosh", -12, 0, d=.55); add(t1 - .12, "glide", -18, 0, d=.4)
    # ch1 pelican
    add(wf("P1", "sixty"), "marker", -15, .3, d=.4); add(wf("P1", "fish"), "marker", -15, .2, d=.35)
    for i in range(2): add(L["P1"] + .5 + i * 1.6, "gull", -24, .6, seed=13 + i)
    add(L["P2"] - .05, "whoosh", -7, 0, d=1.6, up=False)
    add(L["P3"] - .15, "splash", -11); add(L["P3"], "xray", -9, 0, d=.8); add(wf("P3", "sacs"), "inflate", -14) if "inflate" in S.LIB else None
    add(L["P4"] - .05, "splash", -10, -.2, seed=4); add(L["P4"] + .1, "pop", -12, .5, f=760)
    th = wf("P5", "three", 0)
    for i in range(3): add(th + i * .25, "glug", -14, .3, n=2)
    add(th + .4, "pop", -10, .4, f=640); add(wf("P5", "stomach"), "pop", -12, .4, f=480)
    add(wf("P7", "tips"), "pour", -10, .2) if "pour" in S.LIB else None
    add(L["P8"], "flap", -12, .4); add(wf("P8", "head"), "gull", -14, .3, seed=19); add(wf("P8", "steal"), "marker", -15, 0, d=.35)
    tg = wf("P9", "gulp"); add(wf("P9", "back"), "whoosh", -12, 0, d=.4); add(tg - .03, "gulp", -4); add(tg - .03, ST, -6.5); add(tg, "slam", -12)
    # ch2 frog
    ts = wf("F2", "strikes"); add(ts - .2, "tongue", -6); add(ts, "pop", -9, .2, f=900); add(ts - .3, "tick", -12, .4)
    add(wf("F2", "blink"), "ding", -16, .4, f=1760)
    add(wf("F3", "ten"), "pop", -12, -.3, f=600); add(L["F4"], "squelch", -10, .1, d=.5); add(wf("F4", "thick"), "stretch", -12, 0, d=.6)
    add(wf("F5", "chew"), "clunk", -12, .3); add(wf("F5", "push"), "pop", -12, -.3, f=520)
    add(L["F6"], "xray", -7, 0, d=.9); add(wf("F6", "eyes"), "marker", -14, 0, d=.35)
    add(wf("F7", "sink"), "squelch", -8, 0, d=.6); add(wf("F7", "throat"), "slurp", -10, -.1, d=.6)
    add(L["F8"], "whoosh", -12, 0, d=.4)
    for i in range(2): add(L["F8"] + .9 + i * .6, "pop", -12, 0, f=420 + 120 * i)
    add(wf("F8", "seventy") - .05, "slam", -8); add(wf("F8", "seventy"), "pop", -10, 0, f=640)
    tw = wf("F9", "swallow"); add(tw - .03, "gulp", -4); add(tw - .03, ST, -6.5)
    # ch3 sea star
    add(wf("S1", "locked"), "clamp", -8, .3) if "clamp" in S.LIB else None
    for i in range(6): add(L["S2"] + .3 + i * .18, "suction", -18, -.5 + .2 * i) if "suction" in S.LIB else None
    add(wf("S2", "hundreds"), "pop", -11, .4, f=700)
    add(wf("S3", "blood"), "marker", -14, .4, d=.35); add(wf("S3", "pumps") - .1, "xray", -9, 0, d=.8); add(wf("S3", "seawater"), "trickle", -12, 0) if "trickle" in S.LIB else None
    for i in range(3): add(wf("S4", "pulls") + i * .7, "stretch", -12, 0, d=.6)
    add(wf("S5", "crack"), "slam", -9); add(wf("S5", "crack") + .02, "pop", -10, .2, f=300)
    add(wf("S6", "millimetre"), "pop", -9, 0, f=880)
    add(L["S7"] - .05, "xray", -8, 0, d=.8); add(wf("S7", "slides"), "slurp", -8, .3, d=.8)
    add(wf("S8", "digests"), "squelch", -10, 0, d=.6); add(wf("S8", "digests") + .1, "slurp", -12, 0, d=.6)
    tb = wf("S9", "back"); add(tb - .03, "gulp", -4); add(tb - .03, ST, -6.5); add(wf("S9", "empty"), "marker", -14, .3, d=.35)
    # ch4 anteater
    for i in range(4): add(L["A1"] + .2 + i * .5, FS[i % 4], -20, -.3)
    add(wf("A1", "teeth"), "clunk", -12, -.2)
    for i in range(3): add(wf("A2", "smell") - .3 + i * .18, "whoosh", -20, .3, d=.2, seed=4 + i)
    add(wf("A2", "forty"), "slam", -9); add(wf("A2", "forty"), "pop", -10, 0, f=600)
    add(wf("A3", "tongue"), "ep12_flick", -8) if "ep12_flick" in S.LIB else None; add(wf("A3", "feet"), "pop", -11, .2, f=700)
    for i in range(6): add(L["A4"] + .2 + i * .4, "ep12_flick", -12, .2)
    add(wf("A5", "bite"), "ep12_bite", -6, -.2); add(wf("A5", "minute"), "ticktock", -12, .4) if "ticktock" in S.LIB else None
    add(wf("A6", "standing"), "marker", -14, .3, d=.35)
    add(wf("A7", "thirty"), "slam", -8); add(wf("A7", "thirty"), "ep12_cheer", -14) if "ep12_cheer" in S.LIB else None
    tm = wf("A8", "muscular") - .2; add(L["A8"] - .05, "xray", -9, 0, d=.8); add(tm - .03, "gulp", -4); add(tm - .03, ST, -6.5)
    add(wf("A8", "grinds"), "squelch", -10, 0, d=.8)
    add(L["A9"] + .1, "pop", -10, 0, f=640)
    # ch5 swallower
    add(L["W2"] - .1, "ep14_beam", -10, 0, d=1.4); add(wf("W2", "ruler"), "marker", -14, 0, d=.3); add(wf("W2", "dark"), "pop", -12, .4, f=380)
    add(wf("W3", "swing") - .05, "ep14_creak", -3, 0, d=.8); add(wf("W3", "wide"), "pop", -12, 0, f=900)
    add(wf("W4", "fold"), "tick", -8, .1); add(wf("W4", "fold") + .12, "tick", -9, .1); add(wf("W4", "lock"), "clunk", -10, .2)
    add(L["W5"] - .1, "xray", -6, 0, d=.8)
    for i, w in enumerate(("walks", "meal", "side", "other")): add(wf("W5", w) - .05, "squelch", -11, -.2 + .1 * i, d=.35)
    add(wf("W6", "stretches") - .1, "ep14_stretch", -3, 0, d=1.1); add(L["W6"] - .03, "gulp", -4); add(L["W6"] - .03, ST, -6.5)
    add(wf("W7", "twice"), "pop", -10, 0, f=640); add(wf("W7", "ten") - .05, "slam", -8); add(wf("W7", "weight"), "clunk", -10, .4)
    add(wf("W8", "big"), "deflate", -16, 0, d=.6) if "deflate" in S.LIB else None
    add(wf("W9", "rot"), "ep14_burble", -7, -.2, d=1.4); add(wf("W9", "floats") - .1, "whoosh", -15, 0, d=1.1)
    add(L["W10"] - .05, "stamp", -7, .3); add(wf("W10", "nineteen"), "pop", -11, .3, f=600); add(wf("W10", "eighty"), "slam", -8)
    # ch6 python
    for i in range(3): add(L["Y1"] + .4 + i * .9, "glide", -18, -.4 + .4 * i, d=.9)
    add(wf("Y1", "new"), "sparkle", -14, -.4, n=6)
    add(wf("Y2", "whole") + .35, "slurp", -16, 0, d=.6); add(wf("Y2", "months"), "ticktock", -14, .4) if "ticktock" in S.LIB else None
    add(wf("Y4", "shoots") - .1, "whoosh", -10, .3, d=.8); add(wf("Y4", "forty"), "slam", -8); add(wf("Y4", "forty"), "pop", -10, .3, f=640)
    add(L["Y5"] - .05, "xray", -7, 0, d=.9)
    for i in range(4): add(wf("Y5", "heart") + i * .9, "ep16_heartpump", -9, 0, n=2, big=1.0 + .1 * i)
    fo = wf("Y5", "forty"); add(fo - .03, "gulp", -6); add(fo - .03, ST, -6.5)
    add(wf("Y6", "shrinks"), "deflate", -12, 0, d=.8) if "deflate" in S.LIB else None
    add(L["Y7"], "ding", -16, 0, f=1320); add(wf("Y7", "blood"), "marker", -14, 0, d=.35)
    add(wf("Y8", "fats"), "glug", -12, -.3, n=3)
    for i in range(3): add(wf("Y8", "three") + i * .2, "pop", -12, .2 * i, f=600 + 80 * i)
    add(wf("Y8", "grow"), "ep16_heartpump", -9, .3, n=2)
    add(wf("Y9", "mice"), "chirp", -16, .2) if "chirp" in S.LIB else None; add(wf("Y9", "grew"), "ep16_heartpump", -11, 0, n=2)
    add(L["Y10"] - .05, "whoosh", -12, 0, d=.8, up=False); add(wf("Y10", "hearts"), CHM, -10)
    # outro
    for i, w in enumerate(("net", "eyeball", "stomach", "tongue", "balloon", "heart")): add(wf("O2", w) - .05, "ding", -18, -.6 + .24 * i, f=1046 + 90 * i)
    add(wf("O3", "most"), "pop", -11, 0, f=700)
    add(END - 3.4, CHM, -12)
    return [x for x in C if x[0] < END - .05]

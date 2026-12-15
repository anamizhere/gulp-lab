"""EP17 sound: original music (D major 84 bpm 'woodland walk': fingerpicked nylon guitar + soft flute + pizzicato bass;
the night/GULP-CAM stretch drops to guitar harmonics + low pizz pulse), new GULP sting, SFX cues synced to words."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, 2.0, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("D", [0, 4, 7, 11]), ("B", [0, 3, 7, 10]), ("G", [0, 4, 7, 11]), ("A", [0, 4, 7, 9])]   # Dmaj7 Bm7 Gmaj7 A6
def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 84; bars = max(4, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    ns, ne = wf("L3", "barn") - .2, L["L7"]                         # night + inside the owl: thinner, hushed texture
    s = M.Song(bpm, {"gtr": (0, 24, 96, 64, 50), "fl": (1, 73, 80, 64, 70), "bs": (2, 45, 92, 64, 30), "hm": (3, 11, 70, 64, 80)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "3") if root in ("D", "B") else M.n(root + "2") + 12; beat = b * 4; tb = beat * spb
        night = ns - .1 <= tb < ne
        pat = [0, 2, 1, 3, 2, 1, 3, 2]                                  # fingerpicking: 8th notes over the chord
        for k in range(8):
            nt = r + iv[pat[k] % 4] + (12 if k in (3, 6) else 0)
            s.add("gtr", beat + k * .5, .9, nt, (64 if k % 2 else 78) - (18 if night else 0))
        s.add("bs", beat, 1.0, r - 12, 82 if not night else 70); s.add("bs", beat + 2.5, .8, r - 12 + 7, 64)
        if night:
            s.add("hm", beat + 1, 1.5, r + 24 + iv[2], 46)
        elif b % 2 == 0:                                                 # flute: a short airy phrase every other bar
            for o, st, d in ((1, 12 + iv[2], 1), (2, 12 + iv[1], .5), (2.5, 12 + iv[3], 1.5)):
                s.add("fl", beat + o, d, r + st, 58)
    return M.render(s, END, loop=True, gain=.6)

def sting():
    """GULP sting (EP17): 3 rising flute + vibes notes in D major landing on a warm guitar strum and low pizz."""
    s = M.Song(120, {"fl": (0, 73, 108, 64, 60), "vib": (1, 11, 100, 64, 50), "gtr": (2, 24, 110, 64, 50), "bs": (3, 45, 110, 64, 40)})
    for i, nn in enumerate(["A5", "D6", "F#6"]):
        s.add("fl", i * .26, .3 if i < 2 else 1.2, M.n(nn), 104); s.add("vib", i * .26, .3 if i < 2 else 1.2, M.n(nn), 90)
    for k, nn in enumerate(["D3", "A3", "D4", "F#4", "A4"]): s.add("gtr", .52 + k * .03, 1.6, M.n(nn), 110)
    s.add("bs", .52, 1.0, M.n("D2"), 118)
    a = M.render(s, 2.4, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    gp = wf("L4", "gulp"); dip(gp - .05, gp + 1.2, .25)              # room for the sting
    dip(L["L8"] - .05, L["L8"] + .5, .35)                             # twist: the music takes a breath
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    loop = wf("L10", "^like") - .05
    add(loop + .05, "whoosh", -16, .4, d=.5)                            # magnifier slides in (loop run-up)
    add(END - .2, "ding", -20, .3, f=1760)                              # lens glint on the seam
    add(.25, "marker", -15, 0, d=.35)                                   # red ring on the lump
    add(.3, "pop", -12, 0, f=620)                                       # hook pops
    add(wf("L1", "why"), "ding", -18, 0, f=1320)
    add(L["L2"] - .08, "whoosh", -13, 0, d=.4)                          # lens pushes in
    add(wf("L2", "poop") - .15, "pop", -11, -.2, f=520)                  # POOP?
    add(wf("L2", "poop") + .05, "marker", -12, .1, d=.4)                 # red X
    add(wf("L2", "fur") - .05, "pop", -11, -.4, f=700)                   # FUR
    add(wf("L2", "bones") - .25, "xray", -14, 0, d=.6)                   # lens X-rays the lump
    add(wf("L2", "bones"), "pop", -10, .4, f=860)                        # BONES
    add(L["L3"] - .1, "ep17_rewind", -4, 0, d=1.5)                       # signature: clock-hands rewind
    add(wf("L3", "six") - .05, "slam", -10)                              # -6 H
    add(wf("L3", "barn") - .15, "whoosh", -12, -.2, d=.4)                # whip to the night meadow
    add(wf("L3", "barn"), "chirp", -26, .5, n=2)                         # night crickets
    add(wf("L3", "spots") - .1, "marker", -14, .3, d=.35)                # ring on the mouse
    add(wf("L3", "mouse"), "pop", -16, .3, f=1500, d=.08)                # tiny squeak-pop
    add(L["L4"] - .5, "ep17_swoop", -3, -.2, d=.8)                       # signature: silent owl swoop
    add(wf("L4", "chew") - .05, "pop", -12, 0, f=560)                    # NO CHEWING
    gp = wf("L4", "gulp"); add(gp - .03, "gulp", -4); add(gp - .03, sting(), -6.5); add(gp, "slam", -13)
    add(wf("L4", "whole") - .05, "pop", -10, 0, f=760)                   # WHOLE!
    add(L["L5"] - .1, "xray", -6, 0, d=.8)                               # match cut into GULP-CAM
    add(wf("L5", "soft"), "glug", -18, -.2, n=3)                         # acid at work
    add(wf("L5", "digest"), "squelch", -14, .2, d=.45)
    add(wf("L5", "bones") - .15, "marker", -14, 0, d=.35)
    add(wf("L5", "bones"), "pop", -11, 0, f=820)                         # BONES + FUR
    add(wf("L6", "gizzard") - .05, "pop", -11, 0, f=600)                 # GIZZARD
    add(wf("L6", "packs") - .1, "ep17_squeeze", -3, 0, n=3)              # signature: gizzard compactor
    add(wf("L6", "tight") - .1, "marker", -15, .2, d=.3)
    add(wf("L6", "pellet") - .05, "slam", -9); add(wf("L6", "pellet"), "pop", -10, 0, f=700)   # PELLET
    add(L["L7"] - .1, "whoosh", -13, .2, d=.4)
    add(L["L7"], "ticktock", -16, .4, n=3, bpm=220)                       # clock runs forward
    add(wf("L7", "hours"), "pop", -13, .4, f=900)                        # +6 H
    hk = wf("L7", "cough"); add(hk, "ep17_hack", -4, 0)                 # HACK!
    add(hk + .02, "pop", -11, .2, f=980)
    add(hk + .45, "whoosh", -17, 0, d=.4, up=False)                      # pellet falls
    add(L["L8"] - .1, "whoosh", -11, 0, d=.45)                           # slide into the lab
    add(wf("L8", "twist") - .05, "slam", -10); add(wf("L8", "twist"), "pop", -11, 0, f=640)
    add(wf("L8", "love"), "tick", -12, .3); add(wf("L8", "love") + .15, "tick", -13, .3)    # tweezers
    add(wf("L8", "love") + .2, "stretch", -18, 0, d=.5)                  # pellet teased apart
    add(wf("L9", "skull") - .1, "marker", -14, 0, d=.35)
    add(wf("L9", "skull"), "sparkle", -13, 0, n=5)                        # the skull shines
    add(wf("L9", "ate") - .05, "ding", -16, -.2, f=1180)                  # ghost mouse appears
    add(wf("L10", "^one") - .2, "whoosh", -16, .2, d=.35, up=False)       # pellet 1 drops
    add(wf("L10", "^one") + .05, "clunk", -12, -.2)                       # lands on the log
    add(wf("L10", "^one") - .05, "slam", -10)                             # 1-2
    add(wf("L10", "^two") - .2, "whoosh", -17, .3, d=.35, up=False)
    add(wf("L10", "^two") + .05, "clunk", -13, .3)
    add(wf("L10", "day") - .05, "pop", -12, 0, f=820)                     # A DAY
    return C

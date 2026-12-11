"""EP16 sound: original music (A minor 140 bpm arcade chiptune: square-wave lead + synth bass + drum kit, GM synth programs),
GULP sting (3 rising square notes + brass hit), SFX cues synced to words (8-bit power-up, coin chime, heart pump-up = new signatures)."""
import re, numpy as np
from engine import music as M, sfx as S
VO_DB, MUSIC_DB, DUCK_DB = 0.0, -8.2, 8.0
PEAK_CEIL_DB = -1.5

def _t(TL):
    L = {k: v["s"] for k, v in TL["lines"].items()}; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]
    return L, wf

CH = [("A", [0, 3, 7]), ("F", [0, 4, 7]), ("C", [0, 4, 7]), ("G", [0, 4, 7])]   # Am F C G
LEAD = [[(0, 12), (.5, 15), (1, 19), (1.5, 15), (2, 24), (3, 19)], [(0, 16), (1, 19), (1.5, 21), (2, 24), (3, 21)],
        [(0, 19), (.5, 16), (1, 12), (2, 16), (2.5, 19), (3, 24)], [(0, 23), (1, 19), (2, 14), (2.5, 19), (3, 17)]]

def music(TL, END):
    L, wf = _t(TL)
    bpm0 = 140; bars = max(8, round(END * bpm0 / 240)); bpm = bars * 240 / END; spb = 60 / bpm
    tw0, tw1 = L["L8"], L["L10"]                     # twist: lead drops out, bass goes half-time
    s = M.Song(bpm, {"lead": (0, 80, 84, 70, 30), "bass": (1, 38, 104, 60, 10), "arp": (2, 81, 60, 84, 40), "dr": (9, 0, 92, 64, 10)})
    for b in range(bars):
        root, iv = CH[b % 4]; r = M.n(root + "2"); beat = b * 4; tb = beat * spb
        tw = tw0 - .1 <= tb < tw1
        for k in range(8 if not tw else 4):           # synth bass: driving octave eighths (half-time in the twist)
            st = (0, 12, 0, 12, 0, 12, 7, 12)[k] if not tw else 0
            s.add("bass", beat + k * (.5 if not tw else 1), .4 if not tw else .9, r + st, 96 if k % 2 == 0 else 80)
        if not tw:
            for o, st in LEAD[b % 4]: s.add("lead", beat + o, .42, r + 24 + st - (0 if root in "A" else 0), 78)
            for k in range(8):                        # quiet chip arpeggio
                s.add("arp", beat + k * .5, .2, r + 36 + iv[k % 3], 50)
            for k in range(4): s.add("dr", beat + k, .1, 36 if k % 2 == 0 else 38, 96 if k % 2 == 0 else 82)
            for k in range(8): s.add("dr", beat + k * .5, .05, 42, 52)
        else:
            s.add("dr", beat, .1, 36, 80); s.add("dr", beat + 2, .1, 36, 70)
            for i in iv: s.add("arp", beat, 3.5, r + 24 + i, 40)
    return M.render(s, END, loop=True, gain=.55)

def sting():
    """GULP sting: 3 rising square notes (A, C#, E: the minor key lifts to major) landing on a brass + timpani hit."""
    s = M.Song(120, {"sq": (0, 80, 110, 64, 30), "br": (1, 61, 110, 64, 40), "tim": (2, 47, 110, 64, 40)})
    for i, nn in enumerate(["A4", "C#5", "E5"]):
        s.add("sq", i * .26, .24 if i < 2 else 1.0, M.n(nn), 110)
    s.add("br", .52, 1.1, M.n("A4"), 108); s.add("br", .52, 1.1, M.n("E5"), 96); s.add("tim", .52, 1.0, M.n("A2"), 120)
    a = M.render(s, 2.2, loop=False, gain=.7)
    return a.mean(1).astype(np.float32)

def music_fx(mus, TL):
    """Twist: music thins; room for the GULP sting and the verdict stamp."""
    L, wf = _t(TL); SR = 48000
    g = np.ones(len(mus))
    def dip(t0, t1, lvl, ramp=.08):
        a, b, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
        g[a:b] = np.minimum(g[a:b], lvl); g[max(0, a - r):a] = np.minimum(g[max(0, a - r):a], np.linspace(1, lvl, a - max(0, a - r)))
        g[b:b + r] = np.minimum(g[b:b + r], np.linspace(lvl, 1, len(g[b:b + r])))
    dip(wf("L8", "wait") - .05, wf("L8", "wait") + .5, .25)
    gp = wf("L11", "gulp"); dip(gp - .05, gp + 1.2, .3)
    return mus * g[:, None]

def cues(TL):
    L, wf = _t(TL); C = []; END = TL["end"]
    def add(t, name, gdb=0, pan=0.0, **kw): C.append((t, name, gdb, kw, pan))
    pre = (L["L12"] - .1) - END
    # loop run-up (negative times wrap to the end): X-ray on, heart powers up across the seam
    add(END + pre + .02, "xray", -10, 0, d=.6)
    add(END + pre + .35, "ep16_heartpump", -6, -.1, n=3, big=.9)
    add(END - .32, "pop", -12, .2, f=900)                                   # hook pops across the seam
    add(0.25, "ep16_heartpump", -7, -.1, n=2)
    add(wf("L1", "true") - .1, "ep16_coin", -12, -.3)                       # TRUE / FALSE buttons rise
    add(wf("L1", "false"), "pop", -12, .3, f=500)
    add(L["L2"] - .08, "ep16_coin", -6, 0)                                  # coin insert
    add(wf("L2", "player"), "ep16_powerup", -11, -.2, n=4, root=880.0)      # PLAYER 1
    add(wf("L2", "python") - .3, "whoosh", -14, -.4, d=.6, up=True)         # python slithers in
    add(wf("L2", "mission") - .1, "pop", -12, .4, f=700)                    # the meal appears
    add(wf("L2", "meal") - .05, "marker", -14, .4, d=.35)                   # target brackets
    add(wf("L3", "chewing") - .05, "pop", -10, .3, f=420)                   # no-chewing icon
    add(wf("L3", "down") - .1, "slurp", -6, 0, d=.7)                        # swallow
    add(wf("L3", "whole"), "whoosh", -12, -.3, d=.5, up=False)
    add(wf("L4", "level") - .05, "ep16_powerup", -12, 0, n=5, root=660.0)   # LEVEL 2
    add(wf("L4", "power") - .1, "ep14_burble", -12, -.2, n=6, d=1.2)        # digestion rumble
    add(wf("L5", "blasts") - .05, "whoosh", -8, .2, d=.6, up=True)          # meter shoots up
    add(wf("L5", "forty") - .03, "slam", -6)                                 # x40
    add(L["L6"] - .02, "ep16_powerup", -6, -.2)                             # POWER-UP 1 (signature)
    add(wf("L6", "gut"), "inflate", -10, .2, d=.5)
    add(L["L7"] - .02, "ep16_powerup", -5, .2, root=523.25)                 # POWER-UP 2
    add(wf("L7", "heart") - .1, "marker", -14, -.3, d=.35)                  # red ring on the heart
    add(wf("L7", "heart"), "ep16_heartpump", -4, 0, n=3, big=1.0)           # heart pump-up (signature)
    add(wf("L7", "forty") - .03, "slam", -7)
    add(wf("L7", "days") - .1, "pop", -10, .2, f=1100)                      # DAY 2
    add(wf("L8", "wait") - .08, "ep16_glitch", -6, 0)                        # twist glitch
    add(wf("L8", "last") - .05, "ep16_powerdown", -7, 0)
    add(wf("L9", "shrinks") - .05, "deflate", -8, 0, d=.7)
    add(L["L10"] - .05, "timelapse", -12, 0, d=1.6)                         # calendar pages
    add(wf("L10", "months"), "pop", -12, .2, f=800)
    add(L["L11"] + .1, "ep16_coin", -12, .4)                                # the next meal wanders in
    gp = wf("L11", "gulp"); add(gp - .25, "whoosh", -10, 0, d=.3, up=True)
    add(gp - .03, "gulp", -4); add(gp - .03, sting(), -6.5)                 # GULP + sting
    add(wf("L11", "true") - .06, "stamp", -5)                                # verdict stamp
    return C

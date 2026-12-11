"""EP12 Giant anteater: eating contest with a live game-show scoreboard. Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.55

# a new palette per scene (savanna night stage: indigo + ochre + termite-mound orange)
def _pal(top, mid, low, glow, far, grass, ground, mound, s1, s2, moon=(820, 430)):
    return dict(top=hexc(top), mid=hexc(mid), low=hexc(low), glow=hexc(glow), far=hexc(far), grass=hexc(grass), ground=hexc(ground),
                mound=hexc(mound), spot1=hexc(s1), spot2=hexc(s2), moon=moon)
PAL_A = _pal("#120e34", "#33286a", "#2a1a10", "#ffcf7a", "#0c0822", "#8a6a2a", "#5a3e1a", "#d9762a", "#ff4fa8", "#ffd86a")
PAL_B = _pal("#1a0a30", "#5a1a5a", "#2a1408", "#ff9ad0", "#140820", "#9a6a22", "#6a4416", "#e0802a", "#ff4fa8", "#7a6aff", (260, 400))
PAL_C = _pal("#0a1430", "#1e3a6a", "#1a1a12", "#9ad8ff", "#081226", "#7a7a30", "#4a4418", "#d9762a", "#4fe3ff", "#ffd86a", (860, 380))
PAL_D = _pal("#1c0c22", "#6a2a2a", "#2a1206", "#ffb06a", "#160a14", "#a8742a", "#6a3a12", "#ee8a30", "#ff6a3a", "#ffd86a", (200, 520))
PAL_E = _pal("#0e0a2a", "#2a2460", "#22160c", "#c8b8ff", "#0a0820", "#7a6a3a", "#4e3a1c", "#c86a26", "#b45aff", "#ff4fa8", (540, 360))
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); WHITE = skia.ColorWHITE; MINT = hexc("#5aff7a")
FLICK_HZ = 2.5                                   # 150 flicks a minute = 2.5 per second: the tongue really moves at this rate

TM = {}
def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["thirty1"] = wfind("L1", "thirty"); TM["ants1"] = wfind("L1", "ants"); TM["how"] = wfind("L1", "how")
    TM["welcome"] = wfind("L2", "welcome"); TM["contest"] = wfind("L2", "contest")
    TM["champ"] = wfind("L2", "giant"); TM["anteater"] = wfind("L2", "anteater"); TM["weapon"] = wfind("L3", "weapon")
    TM["sticky"] = wfind("L3", "sticky"); TM["tongue"] = wfind("L3", "tongue"); TM["long"] = wfind("L3", "long")
    TM["flicks"] = wfind("L4", "flicks"); TM["hundred"] = wfind("L4", "hundred"); TM["fifty"] = wfind("L4", "fifty"); TM["minute5"] = wfind("L4", "minute")
    TM["every"] = wfind("L5", "every"); TM["loaded"] = wfind("L5", "loaded")
    TM["wait"] = wfind("L6", "wait"); TM["bite"] = wfind("L6", "bite")
    TM["minute8"] = wfind("L7", "minute"); TM["moves"] = wfind("L7", "leaves"); TM["standing"] = wfind("L7", "standing")
    TM["next2"] = wfind("L8", "next", 1); TM["score"] = wfind("L8", "score"); TM["climbing"] = wfind("L8", "climbing")
    TM["noteeth"] = wfind("L9", "teeth"); TM["stomach"] = wfind("L9", "stomach"); TM["chewing"] = wfind("L9", "chewing")
    TM["grind1"] = wfind("L10", "grind", 0); TM["grind2"] = wfind("L10", "grind", 1); TM["thousand"] = wfind("L10", "thousand"); TM["gulp"] = wfind("L10", "gulp")
    TM["tomorrow"] = wfind("L11", "tomorrow"); TM["zero"] = wfind("L11", "zero")
    import vo_onsets                                         # Whisper glues 'Gulp!' to 'Tomorrow?': measure both from the VO
    TM["gulp"], TM["tomorrow"] = vo_onsets.gulp_tomorrow(ctx["d"], TM["thousand"])
    # shot boundaries (named, so the shots read the story, not line numbers)
    TM["sB"] = TM["L2"]; TM["sC"] = TM["sticky"] - .1; TM["sD"] = TM["L4"]; TM["sE"] = TM["L6"]; TM["sF"] = TM["L8"]; TM["sG"] = TM["L9"]; TM["sH"] = TM["tomorrow"] - .1
    TM["loop"] = min(TM["zero"] + .45, END - .35)        # the closing shot IS shot A at negative time -> seamless loop
    MBLUR[:] = [(TM["sD"] + .1, TM["sE"] - .1, 3), (TM["sF"] - .05, TM["sF"] + .25, 4), (TM["sG"] - .12, TM["sG"] + .1, 4)]

def flick(T, phase=2 * math.pi / 3):
    """Tongue extension 0..1 at 2.5 flicks/s. At T=0: 0.75 and moving out (mid-flick)."""
    return .5 - .5 * math.cos(2 * math.pi * FLICK_HZ * T + phase)

# ---------------------------------------------------------------- the score (a pure function of T)
def score(T):
    """Returns (value, t_change, counting)."""
    if T < 0: return 0, -9, False
    if T < TM["thirty1"]: return 0, -9, False
    if T < TM["L2"] - .05:                                   # a whole day rolls by in a second
        k = ease_io(seg(T, TM["thirty1"], TM["ants1"] + .25))
        return int(30000 * k), (T - .05 if k < 1 else TM["ants1"] + .25), k < 1
    if T < TM["sD"]: return 0, TM["L2"] - .05, False          # "welcome back": the board resets for the contest
    if T < TM["bite"]:                                       # first nest: about 2.5 flicks/s x a mouthful each
        v = int(420 * (T - TM["sD"])); return v, T - .05, True
    t_stop = TM["moves"]
    v1 = int(420 * (TM["bite"] - TM["sD"]))
    if T < t_stop: return v1 + int(160 * (T - TM["bite"])), T - .05, True
    v2 = v1 + int(160 * (t_stop - TM["bite"]))
    if T < TM["sF"]: return v2, t_stop, False
    if T < TM["sG"]:                                         # next nest, next minute: the score keeps climbing
        k = seg(T, TM["sF"], TM["sG"]); return int(lerp(v2, 21480, k)), T - .05, True
    if T < TM["thousand"]:
        k = ease_out(seg(T, TM["sG"], TM["thousand"])); return int(lerp(21480, 29999, k)), T - .05, True
    if T < TM["zero"]: return 30000, TM["thousand"], False
    return 0, TM["zero"], False

def board(c, T, x=W / 2, y=370, s=.82, a=1.0):
    v, tc, _ = score(T)
    gold = TM["thousand"] <= T < TM["zero"]
    props.ep12_scoreboard(c, x, y, s, T, v, t_change=tc, a=a, gold=gold)

def hook(c, T, t0=-0.3):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    if a <= 0: return
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "NO TEETH!", W / 2, 470, 170, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-5)

def tongue_to(c, T, tip, target, ext, ants=5, w=34, wig=1.0, seed=0, ant_s=.55):
    """Tongue from the snout tip toward target, extended by ext (0..1), with a travelling wiggle."""
    if ext <= .02: return
    tx, ty = tip; gx, gy = target
    n = 9; pts = []
    dx, dy = gx - tx, gy - ty; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    for i in range(n + 1):
        u = i / n * ext
        wv = math.sin(u * 7 - T * 18) * 18 * wig * u
        pts.append((tx + dx * u + nx * wv, ty + dy * u + ny * wv))
    chars.ep12_tongue(c, pts, T, w=w, ants=int(ants * min(1, ext * 1.4)), seed=seed, ant_s=ant_s)

# ---------------------------------------------------------------- A: cold open, the tongue mid-flick (also the loop shot for T<0)
def shot_A(c, T):
    """Close-up: snout diagonal from the lower left, tongue flicking into the mound hole upper right, ants stuck on it. The board shows 0,
    then rolls a whole day (0 -> 30,000) on 'thirty thousand'; 'How?' pops a big question mark."""
    props.ep12_savanna_bg(c, T, PAL_A, blur=12, spots=.7, mounds=False)
    z = 1.15 if T < 0 else 1.15 + .06 * smooth(seg(T, 0, TM["L2"]))
    ax, ay, s = -300, 1730, 1.55
    with camera(c, z, 560, 1170, 0, 0, 0):
        props.ep12_mound(c, 860, 1500, 1.7, T, col=PAL_A["mound"], hole=1.0, ants=5, seed=1, crumbs=.4)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-22, look=(.9, -.3), squint=.15, seed=1)
        tip = chars.ep12_snout_tip(ax, ay, s, head_rot=-22)
        tongue_to(c, T, tip, (962, 1211), flick(T), ants=7, w=48, seed=1, ant_s=.72)
    board(c, T, y=1360 if T < TM["L2"] or T < 0 else 370, s=.78)
    if T >= 0 and T >= TM["how"] - .05:
        text(c, "?", 900, 760, 330, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["how"] - .05, .25, out_t=TM["L2"] - .15), rot=10)
    if T < 2.4: hook(c, T)

# ---------------------------------------------------------------- B: the contest stage (welcome, our champion, secret weapon)
def shot_B(c, T):
    t0 = TM["sB"]; t1 = TM["sC"]
    pan = smooth(seg(T, t0 - .1, t0 + .45))                  # whip-pan in from the right
    cam_x = 600 * (1 - pan)
    z = lerp(1.0, 1.5, ease_io(seg(T, TM["champ"] - .1, TM["weapon"] + .2)))
    fx, fy = lerp(W / 2, 640, seg(T, TM["champ"], TM["weapon"])), lerp(1150, 1060, seg(T, TM["champ"], TM["weapon"]))
    props.ep12_savanna_bg(c, T, PAL_B, blur=11, cam_x=cam_x, spots=1.0)
    with camera(c, z, fx, fy, 0, -cam_x * .0, 0):
        c.save(); c.translate(-cam_x, 0)
        props.ep12_mound(c, 930, 1420, 1.2, T, col=PAL_B["mound"], hole=0, ants=0, seed=2)
        walk = 1 - seg(T, TM["champ"], TM["anteater"])
        chars.ep12_anteater(c, lerp(80, 220, seg(T, t0, TM["anteater"])), 1420, 1.05, T, walk=walk, look=(.6, .2) if T < TM["weapon"] else (-.2, -.2),
                            squint=.35 * (T > TM["weapon"]), seed=2)
        c.restore()
    if T > TM["champ"] - .1:                                 # champion spotlight ring on the floor
        k = pop(T, TM["champ"] - .1, .3)
        c.drawOval(skia.Rect.MakeXYWH(W / 2 - 520 * k, 1360, 1040 * k, 150 * k), P(alpha(hexc("#fff3c4"), .18), blur=12))
    board(c, T, y=370, s=.82)
    if T >= TM["weapon"] - .1:                               # secret weapon: what is it? (a sealed mouth, a question)
        text(c, "?", 300, 760, 240, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["weapon"] - .1, .25), rot=-10)
    flash(c, T, t0 - .02, .12, peak=.35)

# ---------------------------------------------------------------- C: the tongue unrolls along a measuring tape: 60 cm
def shot_C(c, T):
    t0 = TM["sC"]; t1 = TM["sD"]
    props.ep12_savanna_bg(c, T, PAL_C, blur=13, spots=.6)
    s, hr = 1.5, -38
    tx0, ty0 = chars.ep12_snout_tip(0, 0, s, head_rot=hr); ax, ay = 330 - tx0, 1450 - ty0
    end = (930, 800)
    with camera(c, 1.0 + .04 * seg(T, t0, t1), W / 2, 1000, 0, *shake(T, TM["long"], .3, 12)):
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=hr, look=(1, -.6), seed=3)
        tip = chars.ep12_snout_tip(ax, ay, s, head_rot=hr)
        ext = ease_out(seg(T, t0 + .05, TM["long"]))
        nx, ny = .62, .78    # offset the tape below the tongue (perpendicular)
        props.ep12_tape(c, tip[0] + 70 * nx, tip[1] + 70 * ny, end[0] + 70 * nx, end[1] + 70 * ny, ease_out(seg(T, t0 - .1, t0 + .35)), T)
        tongue_to(c, T, tip, end, ext, ants=0, w=42, wig=.4, seed=3)
    if T >= TM["long"] - .05:
        red_ring(c, end[0], end[1], 110, T, TM["long"] - .05)
        red_arrow(c, 700, 520, 840, 700, T, TM["long"])
    props.number_slam(c, T, TM["long"], "60 cm", y=1240, size=230, t_out=t1 + .2, color=YEL, rot=-8)
    board(c, T, y=370, s=.82, a=1 - seg(T, TM["long"] - .2, TM["long"]))
    flash(c, T, TM["long"], .12, peak=.3)

# ---------------------------------------------------------------- D: the flick round (meter to 150), every flick loaded with ants
def shot_D(c, T):
    t0 = TM["sD"]; t1 = TM["sE"]
    props.ep12_savanna_bg(c, T, PAL_D, blur=12, spots=.9)
    z = lerp(1.0, 1.2, ease_io(seg(T, TM["every"] - .2, TM["loaded"] + .3)))
    ax, ay, s = -260, 1560, 1.35
    with camera(c, z, 720, 1180, 0, 0, 0):
        props.ep12_mound(c, 870, 1560, 1.35, T, col=PAL_D["mound"], hole=1.0, ants=6, seed=4, crumbs=.8)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-12, look=(1, -.2), squint=.2, seed=4)
        tip = chars.ep12_snout_tip(ax, ay, s, head_rot=-12)
        tongue_to(c, T, tip, (950, 1335), flick(T), ants=8, w=32, seed=4, ant_s=.5)
    v = 150 * ease_out(seg(T, TM["flicks"], TM["fifty"] + .2))
    props.ep12_flick_meter(c, 300, 790, 160, T, v, a=pop(T, TM["flicks"] - .15, .25) and 1.0)
    board(c, T, y=370, s=.82)
    if T >= TM["loaded"] - .1:
        red_ring(c, 560, 1180, 110, T, TM["loaded"] - .1)
        red_arrow(c, 300, 900, 470, 1100, T, TM["loaded"])

# ---------------------------------------------------------------- E: the twist: the ants bite back -> 1:00 clock -> walks away, nest left standing
def shot_E(c, T):
    t0 = TM["sE"]; t1 = TM["sF"]
    props.ep12_savanna_bg(c, T, PAL_E, blur=12, spots=.8)
    sh = shake(T, TM["bite"], .4, 22)
    ouch = smooth(seg(T, TM["bite"] - .05, TM["bite"] + .1)) * (1 - smooth(seg(T, TM["minute8"], TM["moves"])))
    leave = ease_io(seg(T, TM["moves"] - .1, TM["standing"] + .3))
    z = lerp(1.3, 1.0, ease_io(seg(T, TM["L7"] - .1, TM["moves"])))
    with camera(c, z, 520, 1250, 0, *sh):
        props.ep12_mound(c, 860, 1480, 1.15, T, col=PAL_E["mound"], hole=1.0, ants=10, seed=5, angry=1.0)
        facing = 1 if leave < .25 else -1
        ax = lerp(60, 20, leave) if facing > 0 else lerp(380, -500, (leave - .25) / .75)
        chars.ep12_anteater(c, ax, 1480, 1.0, T, facing=facing, walk=1.0 if facing < 0 else 0, ouch=ouch, head_rot=-8 * (1 - leave),
                            look=(1, 0) if facing > 0 else (1, .1), seed=5)
        if facing > 0:
            tip = chars.ep12_snout_tip(ax, 1480, 1.0, head_rot=-8 * (1 - leave))
            for i in range(5):   # biters climb the snout
                u = (i / 5 + T * .25) % 1
                bx, by = lerp(tip[0], tip[0] - 280, u * smooth(seg(T, t0, TM["bite"]))), lerp(tip[1], tip[1] - 70, u) - 30
                chars.ep12_ant(c, bx, by, .42, T, rot=180 + 10 * math.sin(T * 9 + i), walk=1, angry=1, bite=pulse(T, TM["bite"] + i * .08, .12), seed=10 + i)
    props.sound_word(c, T, TM["bite"], "OUCH!", 700, 760, 190, color=RED, t_out=TM["L7"], rot=-8)
    flash(c, T, TM["bite"], .14, color=hexc("#ff4a4a"), peak=.3)
    if T >= TM["L7"] - .1:                                    # the game clock: about a minute per nest
        frac = seg(T, TM["L7"], TM["moves"])
        props.ep12_clock(c, 540, 700, 140, T, frac, a=pop(T, TM["L7"] - .1, .25) and (1 - seg(T, t1 - .3, t1)), label="1:00",
                         hot=seg(T, TM["moves"] - .4, TM["moves"]))
    if T >= TM["standing"] - .1:                              # the nest is left standing
        props.ep12_check(c, 860, 1000, 1.6, ease_out(seg(T, TM["standing"] - .1, TM["standing"] + .25)), col=MINT)
    board(c, T, y=370, s=.82)

# ---------------------------------------------------------------- F: next nest, next minute (whip-pan montage)
def shot_F(c, T):
    t0 = TM["sF"]; t1 = TM["sG"]
    k = seg(T, t0, t1)
    cam_x = 1400 * k + 260 * math.sin(k * math.pi * 2)
    pal = {kk: (mixc(v, PAL_D[kk], .5 + .5 * math.sin(k * 6)) if not isinstance(v, tuple) else v) for kk, v in PAL_B.items()}
    props.ep12_savanna_bg(c, T, pal, blur=10, cam_x=cam_x, spots=1.0)
    with camera(c, 1.0, W / 2, 1100, 0, 0, 0):
        c.save(); c.translate(-cam_x, 0)
        for i in range(4):
            mx = 760 + i * 640
            props.ep12_mound(c, mx, 1450, .9 + .1 * (i % 2), T, col=PAL_D["mound"], hole=1.0 if mx < cam_x + 900 else 0, ants=4, seed=20 + i)
        c.restore()
        ax = 200 + 60 * math.sin(T * 3)
        chars.ep12_anteater(c, ax, 1450, .8, T, walk=1.0, look=(1, .2), seed=6)
    for i, tt in enumerate((t0 + .05, TM["next2"], TM["score"] - .05)):   # each nest: its own minute (mini clocks tick by)
        if T >= tt:
            props.ep12_clock(c, 240 + i * 300, 820, 90, T, min(1, (T - tt) * 1.6), a=pop(T, tt, .2), label="1:00")
    board(c, T, y=370, s=.86)
    if T >= TM["climbing"] - .05:
        props.arrow_glyph(c, 930, 300, 110, color=MINT, a=pop(T, TM["climbing"] - .05, .2)) if hasattr(props, "arrow_glyph") else None

# ---------------------------------------------------------------- G: GULP-CAM: the stomach does the chewing -> 30,000 -> GULP
def shot_G(c, T):
    t0 = TM["sG"]; t1 = TM["sH"]; gp = TM["gulp"]
    xr = smooth(seg(T, t0 - .05, t0 + .3))                   # match cut into GULP-CAM
    props.xray_bg(c, T, hexc("#140a2a"))
    props.scanlines(c, a=.07, off=int(T * 60) % 8)
    squeeze = max(pulse(T, TM["grind1"] + .1, .35), pulse(T, TM["grind2"] + .1, .35), .45 * smooth(seg(T, TM["stomach"], TM["chewing"])))
    z = 1.0 + .05 * seg(T, t0, t1) + .04 * pulse(T, gp, .4)
    with camera(c, z, W / 2, 1060, 0, *shake(T, gp, .35, 18)):
        props.ep12_stomach(c, W / 2, 1060, 1.55, T, squeeze=squeeze, fill=1.0, seed=1)
        # incoming ants slide down the gullet into the stomach
        for i in range(6):
            u = (T * 1.4 + i / 6) % 1
            chars.ep12_ant(c, lerp(180, 360, u), lerp(560, 820, u), .38, T, rot=40 + 20 * math.sin(T * 8 + i), stuck=1, seed=30 + i)
        c.drawPath(smooth_path([(120, 470), (250, 640), (380, 850)], closed=False), P(alpha(hexc("#ff8ab0"), .5), stroke=90))
    props.gulpcam_frame(c, T, a=xr)
    props.tooth_no(c, 800, 1330, .7, T, TM["noteeth"] - .05) if T < TM["stomach"] + .2 else None
    for i, tg in enumerate((TM["grind1"], TM["grind2"])):
        props.sound_word(c, T, tg, "GRIND", 300 + 480 * i, 1500 - 40 * i, 130, color=hexc("#ff8ab0"), t_out=tg + .55, rot=-8 + 14 * i)
    if T >= TM["stomach"] - .1 and T < TM["grind1"]:
        red_ring(c, W / 2, 1060, 360, T, TM["stomach"] - .1)
    board(c, T, y=560, s=.8)
    props.sound_word(c, T, gp, "GULP!", W / 2, 1460, 250, color=YEL, t_out=t1 + .1, rot=-6)
    props.ep12_confetti(c, T, TM["thousand"], n=80, a=1 - seg(T, t1, t1 + .3))
    flash(c, T, TM["thousand"], .16, peak=.45)

# ---------------------------------------------------------------- H: and tomorrow? back to zero (lights dim, board flips to 0)
def shot_H(c, T):
    t0 = TM["sH"]; t1 = TM["loop"]
    k = seg(T, t0, t1)
    pal = {kk: (mixc(v, hexc("#05040e"), .45 * math.sin(math.pi * k)) if not isinstance(v, tuple) else v) for kk, v in PAL_A.items()}
    props.ep12_savanna_bg(c, T, pal, blur=12, spots=.7 - .5 * math.sin(math.pi * k), mounds=False)
    z = lerp(.95, 1.15, ease_io(k))
    ax, ay, s = -300, 1730, 1.55
    with camera(c, z, lerp(W / 2, 560, ease_io(k)), lerp(1080, 1170, ease_io(k)), 0, 0, 0):
        props.ep12_mound(c, 860, 1500, 1.7, T, col=PAL_A["mound"], hole=1.0, ants=5, seed=1, crumbs=.4)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-22, look=(.9, -.3), squint=.15 + .5 * math.sin(math.pi * seg(T, t0, TM["zero"])), seed=1)
        tip = chars.ep12_snout_tip(ax, ay, s, head_rot=-22)
        tongue_to(c, T, tip, (962, 1211), flick(T - TM["END"]) * smooth(seg(T, TM["zero"] - .2, t1)), ants=7, w=48, seed=1, ant_s=.72)
    board(c, T, y=lerp(370, 1360, ease_io(seg(T, t0 + .1, TM["zero"]))), s=lerp(.86, .78, seg(T, t0, TM["zero"])))

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["sB"] - .05: shot_A(c, T)
    elif T < TM["sC"]: shot_B(c, T)
    elif T < TM["sD"]: shot_C(c, T)
    elif T < TM["sE"]: shot_D(c, T)
    elif T < TM["sF"]: shot_E(c, T)
    elif T < TM["sG"] - .05: shot_F(c, T)
    elif T < TM["sH"]: shot_G(c, T)
    else: shot_H(c, T)

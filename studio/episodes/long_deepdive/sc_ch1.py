"""Exhibit 1, pelican (new 16:9 staging; EP06 helpers re-framed): sky -> dive -> X-ray air sacs -> splash -> 3 gallons -> drain -> gull -> GULP."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
MBLUR = []
SKY = dict(top=hexc("#1b2a5e"), mid=hexc("#e8785a"), low=hexc("#f6b26b"), sea=hexc("#2a6f97"), sea2=hexc("#0b2545"), glow=hexc("#ffd6a5"))
GOLDEN = dict(top=hexc("#14325a"), mid=hexc("#f29e4c"), low=hexc("#ffd08a"), sea=hexc("#1f6a8a"), sea2=hexc("#08263a"), glow=hexc("#ffe8c2"))
DUSK = dict(top=hexc("#2b2d52"), mid=hexc("#a05a8f"), low=hexc("#f2a65a"), sea=hexc("#355c7d"), sea2=hexc("#14213d"), glow=hexc("#ffd3a1"))

def setup(TL):
    MBLUR[:] = [(TM["P2"] - .05, TM["P3"] - .05, 4)]

def sky_shot(c, T, t0, t1):
    props.sky_sea(c, T, SKY, horizon=860, blur=9, sun=(1500, 620))
    gx = lerp(380, 820, seg(T, t0, t1)); gy = 260 + 14 * math.sin(T * 1.7)
    with blurred(c, 3):
        for i in range(3): chars.gull(c, 1500 + 120 * i - 30 * T % 400, 200 + 40 * i, .35, T, flap=.5 + .5 * math.sin(T * 9 + i))
    chars.pelican(c, gx, gy + 200, .42, T, wing="swept", flap=.5 + .5 * math.sin(T * 3), neck=.4, look=(.6, .9))
    fx, fy = 1180, 940
    chars.fish(c, fx + 20 * math.sin(T * 2), fy, 90, T, seed=2)
    c.drawCircle(fx, fy - 8, 40, P(alpha(hexc("#fff3c4"), .25 + .2 * math.sin(T * 8)), blur=14))
    red_ring(c, fx, fy, 90, T, wf("P1", "fish"))
    altitude(c, gx + 160, gy + 210, 860, T, wf("P1", "sixty"))

def draw(c, T, cc, t_next):
    E6 = K.legacy("ep006_pelican")
    if T < TM["P2"] - .05:
        sky_shot(c, T, cc["vo"], TM["P2"])
    elif T < TM["P3"] - .05:                                   # the dive (EP06 dive world, new framing)
        u = ease_in(seg(T, TM["P2"] - .05, TM["P3"] - .2))
        E6.dive_world(c, T, u, GOLDEN)
        if u >= .98: props.splash(c, T, TM["P3"] - .2, W / 2, 700, 1.2)
    elif T < TM["P4"] - .05:                                   # X-ray freeze: air sacs cushion the crash
        props.xray_bg(c, T, hexc("#061a33"))
        k = seg(T, TM["P3"] - .05, TM["P4"])
        with camera(c, .95 + .1 * k, 0, -120, -8):
            chars.pelican_dive(c, 0, 0, 1.0, T, angle=66, xray=True)
            for i, (ax, ay, r) in enumerate([(-30, -60, 70), (40, 30, 80), (-80, 80, 60), (90, -120, 50)]):
                br = r * (1 + .12 * math.sin(T * 5 + i))
                c.drawCircle(ax, ay, br, P(alpha(hexc("#7ff6ff"), .35), blur=10)); c.drawCircle(ax, ay, br * .8, P(alpha(hexc("#bffcff"), .5), stroke=6))
        sacs = wf("P3", "sacs")
        leader(c, W / 2 - 10, H / 2 - 120, 1420, 300, T, sacs); tag(c, "AIR SACS", 1560, 300, 70, T, sacs + .2)
        props.gulpcam_frame(c, T)
    elif T < TM["P5"] - .05:                                   # splash, pouch full
        t0 = TM["P4"]; k = seg(T, t0, TM["P5"])
        pel = dict(neck=.9, head_rot=-3 + 2 * math.sin(T * 2), pouch=lerp(.3, 1.0, ease_out(seg(T, t0, t0 + .8))), water=.9,
                   fish_u=.35, fish_wig=1.6, look=(.6, .5), fish_scale=1.15)
        E6.water_scene(c, T, GOLDEN, (.62 + .05 * k, 330, -380, 0, -260, 60), pel)
        props.splash(c, T, t0 - .05, W / 2 - 200, 760, 1.5)
        props.sound_word(c, T, t0, "SPLASH!", 1450, 330, 170, color=hexc("#7fd7ff"), t_out=t0 + 1.4)
    elif T < TM["P6"] - .05:                                   # 3 gallons vs the stomach
        t0 = TM["P5"]
        pel = dict(neck=.9, head_rot=-2, pouch=1.0, water=.95, fish_u=.4, fish_wig=1.2, look=(.9, .2), fish_scale=1.15)
        E6.water_scene(c, T, GOLDEN, (.5, 330, -380, 0, -460, 120), pel)
        th = wf("P5", "three", 0); th2 = wf("P5", "three", 1); st = wf("P5", "stomach")
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1080, 180, 780, 720), 40, 40), P(alpha(hexc("#0b1a30"), .55 * seg(T, t0, t0 + .3))))
        for i in range(3):
            K.jug(c, 1230 + i * 230, 560, 1.0, T, fill=ease_out(seg(T, th + i * .25, th + .5 + i * .25)), a=seg(T, t0, t0 + .3))
        number = pop(T, th + .4, .25)
        if number: text(c, "3 GAL", 1460, 280, 110, fill=YEL, scale=number)
        if T > st - .2:
            K.jug(c, 1460, 840, .7, T, fill=1.0, a=seg(T, st - .2, st + .1), col=hexc("#e8a07a"))
            K.label(c, "STOMACH", 1460, 900, 46, T, st)
            K.label(c, "x3", 1700, 820, 120, T, st + .3, col=YEL)
    elif T < TM["P8"] - .05:                                   # tip and drain
        t0 = TM["P6"]; tip = ease_io(seg(T, TM["P7"] - .2, TM["P7"] + 1.0)); dr = seg(T, TM["P7"], TM["P7"] + .6) * (1 - seg(T, TM["P8"] - .6, TM["P8"]))
        pel = E6.pelican_full_pose(T, tip=tip, drain=dr, pouch=lerp(1, .55, seg(T, TM["P7"] + .4, TM["P8"])), water=lerp(.9, .15, seg(T, TM["P7"] + .3, TM["P8"])))
        E6.water_scene(c, T, GOLDEN, (.58, 330, -400, 0, -120, 80), pel)
        red_arrow(c, 1520, 330, 1170, 610, T, wf("P7", "tips"))
        K.label(c, "DRAIN", 1560, 220, 90, T, wf("P6", "drain"), col=hexc("#7fd7ff"), t_out=t_next - 1)
    elif T < TM["P9"] - .05:                                   # the gull lands on its head
        gl = seg(T, TM["P8"], wf("P8", "head") + .2)
        E6.gull_scene(c, T, DUSK, tip=24, pouch=.5, gull_state="land" if T < wf("P8", "head") + .2 else "sit", gl=gl if gl < 1 else seg(T, wf("P8", "head"), TM["P9"]))
        red_ring(c, 960, 300, 170, T, wf("P8", "steal"))
    else:                                                     # too late: head back, GULP-CAM swallow
        tb = wf("P9", "back"); tg = wf("P9", "gulp")
        if T < tg - .02:
            tip = lerp(24, -58, back(seg(T, tb - .1, tg - .05), 1.2))
            E6.gull_scene(c, T, DUSK, tip=tip, pouch=lerp(.5, .25, seg(T, tb, tg)), gull_state="fall" if T > TM["P9"] else "sit", gl=seg(T, TM["P9"], TM["P9"] + 1.3))
        else:
            su = seg(T, tg - .05, tg + 1.1)
            props.xray_bg(c, T, hexc("#061a33")); dx, dy = shake(T, tg, .4, 26)
            with camera(c, .62, 160, -430, 0, dx - 200, dy + 40):
                chars.pelican(c, 0, 0, 1.0, T, xray=True, neck=.85, head_rot=-58, pouch=.2, water=0, swallow={"u": su, "scale": 1.15})
            props.gulpcam_frame(c, T)
            props.sound_word(c, T, tg, "GULP!", 1450, 420, 230, color=YEL, t_out=tg + 1.2)
            K.label(c, "0 CHEWS", 1450, 760, 90, T, wf("P9", "chewing"), t_out=t_next - .4)
            flash(c, T, tg, .1, peak=.4)

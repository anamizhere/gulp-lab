"""Exhibit 2, frog (new 16:9 staging; EP07 helpers re-framed): pond -> strike + stopwatch -> soft tongue -> spit -> 'no chewing?' ->
GULP-CAM eyes sink -> bar chart 2.3 vs 4.0 -> blink = swallow."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
MBLUR = []
DUSK = dict(top=hexc("#141040"), mid=hexc("#3b2a73"), low=hexc("#10263a"), glow=hexc("#ffe6a8"), reed=hexc("#2b4a2f"), water=hexc("#1a2f55"))
MOSS = dict(top=hexc("#0b1d3a"), mid=hexc("#134e4a"), low=hexc("#0a2a22"), glow=hexc("#bdf5ff"), reed=hexc("#1f5a3a"), water=hexc("#0e3b45"))
CHART = dict(top=hexc("#05232e"), mid=hexc("#0e5a4f"), low=hexc("#081a14"))

def setup(TL):
    ts = wf("F2", "strikes")
    MBLUR[:] = [(ts - .25, ts + .05, 4)]

def tongue_state(T, ts, hold_until):
    ext = ease_out(seg(T, ts - .22, ts - .02)); ret = ease_io(seg(T, hold_until, hold_until + .5))
    return ext * (1 - ret)

def draw(c, T, cc, t_next):
    E7 = K.legacy("ep007_frog"); CW = E7.CRK_W
    ts = wf("F2", "strikes")
    if T < TM["F3"] - .05:                                      # pond, strike, stopwatch
        e = tongue_state(T, ts, TM["F3"] + 5)
        hit = T >= ts - .02
        tongue = dict(tx=CW[0] + 150, ty=CW[1] + 40, ext=e, arc=.5)
        ck = dict(x=CW[0] if not hit else lerp(330, tongue["tx"], e) - 90, y=CW[1] if not hit else lerp(-130, tongue["ty"], e) - 30,
                  s=.9, T=T, rot=-8 if not hit else -20 + 30 * math.sin(T * 20), kick=.2 if not hit else 1.0, look=(1, 0) if not hit else (-1, .3))
        z = lerp(.62, .7, seg(T, cc["vo"], ts))
        E7.pond_side(c, T, DUSK, (z, 140, -390, -330, 90), dict(mouth=.8 * smooth(seg(T, ts - .3, ts - .15)), tongue=tongue, look=(1, -.2), throat=.2), ck, fg=False)
        for i, x in enumerate((60, 1860)): props.reed_fg(c, T, x, 500 + 120 * i, seed=3 + i)
        props.sound_word(c, T, ts, "SNAP!", 900, 250, 170, color=YEL, t_out=ts + .7)
        if T > ts - .4:
            sk = seg(T, ts - .3, ts + .05)
            K.stopwatch(c, 1500, 420, 150, T, .07 * sk, a=seg(T, ts - .4, ts - .2), readout="0.07 s" if T > ts + .05 else None)
            bl = wf("F2", "blink")
            if T > bl - .1:
                chars.frog_eye(c, 1720, 760, 46, T, lid=.9 * pulse(T, bl + .25, .3), seed=4)   # a blinking eye for scale
                K.label(c, "5x FASTER", 1500, 860, 72, T, bl + .1, col=YEL)
        flash(c, T, ts, .12, peak=.35)
    elif T < TM["F5"] - .05:                                    # soft tongue wraps the bug, spit runny -> sticky
        t0 = TM["F3"]; sp = TM["F4"]
        tongue = dict(tx=CW[0] + 150, ty=CW[1] + 40, ext=.92, arc=.5)
        ck = dict(x=330 + .92 * (tongue["tx"] - 330) - 90, y=-130 + .92 * (tongue["ty"] + 130) - 30, s=.9, T=T, rot=-16 + 8 * math.sin(T * 9), kick=1.0, look=(-1, .3))
        z = lerp(1.25, 1.45, seg(T, t0, TM["F5"]))
        E7.pond_side(c, T, MOSS, (z, 360, -540, 0, 40), dict(mouth=.8, tongue=tongue, look=(1, -.3), throat=.2), ck, fg=False)
        tx, ty = W / 2 + 140, H / 2 - 20
        K.tag(c, "10x SOFTER", 520, 230, 76, T, wf("F3", "ten"), t_out=sp - .1)
        if T > sp - .1:
            runny = seg(T, sp, wf("F4", "thick")); 
            K.goo(c, tx - 120, ty + 40, tx + 80, ty + 150, T, 1.0, thick=runny, seed=2)
            K.tag(c, "RUNNY", 520, 230, 76, T, wf("F4", "runny"), t_out=wf("F4", "thick") - .05, col=hexc("#7fd7ff"))
            K.tag(c, "STICKY", 520, 230, 76, T, wf("F4", "thick"), col=YEL)
    elif T < TM["F6"] - .05:                                    # but frogs don't chew: how does it go down?
        t0 = TM["F5"]
        props.pond_bg(c, T, DUSK, blur=12, horizon=820)
        chars.frog_front(c, W / 2, 880, .72, T, legs_out=1.0, mouth=.15 * (1 + math.sin(T * 7)) * seg(T, t0, t0 + .3), throat=.3, look=(.0, -.3), cheeks=1)
        props.tooth_no(c, 1500, 330, 1.2, T, wf("F5", "chew"))
        K.label(c, "?", 420, 400, 260, T, wf("F5", "push"), col=YEL, rot=-8)
    elif T < TM["F8"] - .05:                                    # GULP-CAM: the eyes sink and push the food down
        t0 = TM["F6"]; t7 = TM["F7"]
        cam = (1.35, 40, -300, -120, 80)
        sink = ease_io(seg(T, wf("F7", "sink"), wf("F7", "head") + .2))
        pu = lerp(.08, .85, ease_io(seg(T, wf("F7", "press"), TM["F8"] - .3)))
        props.xray_bg(c, T)
        E7.xray_world(c, T, sink, pu, cam)
        if T < t0 + .6:       # scanner wipe from the normal frog
            sx = W * ease_io(seg(T, t0, t0 + .6))
            c.save(); c.clipRect(skia.Rect.MakeLTRB(sx, 0, W, H)); props.pond_bg(c, T, DUSK, blur=12, horizon=1150)
            with camera(c, cam[0], cam[1], cam[2], 0, cam[3], cam[4]): chars.frog_side(c, -150, 0, 1.0, T, look=(1, 0), throat=.3)
            c.restore(); c.drawRect(skia.Rect.MakeXYWH(sx - 14, 0, 28, H), P(alpha(hexc("#7ff0ff"), .9), blur=6))
        props.gulpcam_frame(c, T, a=seg(T, t0 + .1, t0 + .3))
        ex, ey = E7.eye_screen(cam[0], cam[1], cam[2], sink, cam[3], cam[4])
        red_ring(c, ex, ey, 110, T, wf("F6", "eyes"))
        red_arrow(c, ex + 260, ey - 260, ex + 60, ey - 60, T, wf("F7", "sink"))
        if T > wf("F7", "press"): red_arrow(c, ex + 200, ey + 170, ex - 260, ey + 200, T, wf("F7", "throat"), color=YEL)
    elif T < TM["F9"] - .05:                                    # the experiment: 2.3 vs 4.0 swallows per cricket
        t0 = TM["F8"]; tn = wf("F8", "seventy")
        c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [CHART["top"], CHART["mid"], CHART["low"]], [0, .5, 1]))
        props.dust(c, T, n=30, a=.2)
        base, unit = 300, 260
        for i, (val, y, col, lock) in enumerate(((2.3, 470, hexc("#7ff0ff"), False), (4.0, 760, hexc("#ff9f1c"), True))):
            k = ease_out(seg(T, t0 + .2 + i * .5, t0 + .9 + i * .6)); w = unit * val * k
            bar = skia.Path(); bar.addRoundRect(skia.Rect.MakeXYWH(base, y - 90, max(w, 1), 180), 30, 30)
            if w > 2: shaded(c, bar, col, outline=INK, ow=8)
            for g in range(int(val * k + .999)):
                gx = base + unit * (g + .5)
                if gx < base + w: props.gulp_icon(c, gx, y, 1.3, 1)
            text(c, f"{val:.1f}", base + w + 110, y + 40, 120, scale=pop(T, t0 + .7 + i * .6, .2), name="Bangers-Regular.ttf")
            chars.frog_eye(c, base - 110, y, 60, T, seed=i)
            if lock: props.padlock(c, base - 60, y - 40, .7, T, t0 + .9)
        chars.cricket(c, 1600, 280, .8, T, rot=-8, kick=.3)
        props.number_slam(c, T, tn, "+74%", None, y=620, size=240, t_out=t_next - .3) if hasattr(props, "number_slam") else None
        flash(c, T, tn, .12, peak=.3)
    else:                                                        # that blink at dinner? it's a swallow
        t0 = TM["F9"]; tb = wf("F9", "blink"); tw = wf("F9", "swallow")
        props.pond_bg(c, T, MOSS, blur=12, horizon=840)
        sink = pulse(T, tw + .1, .9)
        chars.frog_front(c, W / 2, 1020, .8, T, sink=sink, legs_out=1.0, throat=.25 + .35 * sink, look=(.1, .4), cheeks=.5)
        props.sound_word(c, T, tw, "GULP!", 1480, 330, 200, color=YEL, t_out=tw + 1.1)
        red_ring(c, W / 2, 460, 260, T, tb)

"""Exhibit 3, sea star (new 16:9 staging; EP09 helpers re-framed): locked clam -> tube feet -> NEW: seawater 'blood' X-ray ->
tug of war + fatigue -> 1 mm crack -> GULP-CAM stomach inside the shell -> empty shell."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
MBLUR = []
SEA = dict(top=hexc("#061430"), mid=hexc("#0c3358"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
TEAL = dict(top=hexc("#041c22"), mid=hexc("#0a4048"), low=hexc("#021014"), far=hexc("#08303a"), sand=hexc("#2e4a48"), glow=hexc("#9fffe0"))
NIGHT = dict(top=hexc("#0a1036"), mid=hexc("#16306a"), low=hexc("#050a1e"), far=hexc("#10204a"), sand=hexc("#3c3a60"), glow=hexc("#ffe39f"))
PINK = hexc("#ff8fa3"); LIME = hexc("#c8ff7a"); CYAN = hexc("#7fe8ff")

def setup(TL): pass

def canals(c, x, y, s, T, k=1.0, rot=0.0):
    """New prop: the water vascular system: seawater pumped from the sieve plate round a ring canal and down each arm."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ring = 70
    c.drawCircle(0, 0, ring, P(alpha(CYAN, .8 * k), stroke=14))
    for i in range(5):
        a = math.radians(-90 + i * 72); ex, ey = math.cos(a) * 330, math.sin(a) * 330
        c.drawLine(math.cos(a) * ring, math.sin(a) * ring, ex, ey, P(alpha(CYAN, .75 * k), stroke=12))
        for j in range(7):   # ampullae / tube-feet bulbs along each canal
            u = .3 + j * .1; px, py = math.cos(a) * 330 * u, math.sin(a) * 330 * u
            for sd in (-1, 1):
                c.drawCircle(px - sd * math.sin(a) * 26, py + sd * math.cos(a) * 26, 9 + 3 * math.sin(T * 6 + j + i), P(alpha(CYAN, .6 * k)))
        for j in range(6):   # flowing water dots
            u = ((T * .45 + j / 6) % 1)
            c.drawCircle(math.cos(a) * (ring + (330 - ring) * u), math.sin(a) * (ring + (330 - ring) * u), 10, P(alpha(hexc("#e8fdff"), .9 * k)))
    c.drawCircle(60, -60, 26, P(alpha(hexc("#ffe39f"), k)))   # sieve plate (madreporite), where seawater comes in
    c.restore()

def no_blood(c, x, y, s, T, t0):
    k = pop(T, t0, .25)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k * s, k * s)
    props.drop_icon(c, 0, 0, 70, hexc("#e0253a"))
    c.drawLine(-80, -80, 80, 80, P(INK, stroke=30)); c.drawLine(-80, -80, 80, 80, P(RED, stroke=18))
    c.restore()

def wide(c, T, gap=0.0, pull=0.0, fear=0.0, strain=0.0, zoom=1.0, star_x=None):
    """16:9 seabed: star (left) hunched over the locked clam (centre right)."""
    props.seabed_bg(c, T, NIGHT, blur=12, floor=820)
    with camera(c, zoom, 960, 640):
        sx = 760 if star_x is None else star_x
        chars.clam(c, 1180, 820, 1.25, T, gap=gap, strain=strain, fear=fear, look=(-.5, -.3))
        chars.starfish(c, sx, 600 - 20 * pull * math.sin(T * 6), .95, T, rot=-10 + 6 * pull * math.sin(T * 3), look=(1, .3), squint=.4 * pull)
    bubbles(c, T, (0, 0, W, H), n=14, seed=3, a=.35)

def draw(c, T, cc, t_next):
    E9 = K.legacy("ep009_starfish")
    if T < TM["S2"] - .05:                                       # the locked clam
        k = seg(T, cc["vo"], TM["S2"])
        wide(c, T, zoom=lerp(1.0, 1.08, k), star_x=lerp(420, 640, ease_out(k)))
        props.padlock(c, 1180, 600, 1.0, T, wf("S1", "locked"), shake_amp=3)
    elif T < TM["S3"] - .05:                                     # tube feet (underside), re-staged wide
        t0 = TM["S2"]; tp = wf("S2", "tube")
        c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 400), 1300, [hexc("#2a1240"), hexc("#12062a"), hexc("#06020e")], [0, .5, 1]))
        arm = skia.Path(); arm.addRoundRect(skia.Rect.MakeXYWH(-160, 160, W + 320, 260), 130, 130)
        shaded(c, arm, chars.STAR_COL, light=(-.2, -.6), rim=chars.STAR_RIM, rim_w=12, outline=chars.STAR_OUT, ow=9)
        shell_y = 900
        for row in range(2):
            for i in range(12):
                n_i = row * 12 + i; ti = t0 + .3 + .05 * n_i; reach = ease_out(seg(T, ti, ti + .35))
                bx = 60 + i * 160 + row * 80; by = 410 + row * 26
                ex = bx + 24 * math.sin(T * 4 + n_i); ey = lerp(by + 60, shell_y, reach) - 26 * abs(math.sin(T * 5 + n_i)) * reach
                chars.tube_foot(c, bx, by, ex, ey, T, w=56 - 10 * row, seed=n_i)
        sh_p = skia.Path(); sh_p.moveTo(-60, shell_y + 20); sh_p.cubicTo(600, shell_y - 40, 1300, shell_y - 40, W + 60, shell_y + 20)
        sh_p.lineTo(W + 60, H + 40); sh_p.lineTo(-60, H + 40); sh_p.close()
        shaded(c, sh_p, hexc("#efe2c8"), light=(-.2, -.8), outline=hexc("#2a1d14"), ow=7)
        K.tag(c, "TUBE FEET", W / 2, 110, 76, T, tp)
        n = int(seg(T, wf("S2", "hundreds"), wf("S2", "hundreds") + 1.2) * 600)
        if n: K.label(c, f"x{max(n, 1)}", 1700, 620, 110, T, wf("S2", "hundreds"), col=YEL)
    elif T < TM["S4"] - .05:                                     # NEW: no blood, seawater pumps the feet
        t0 = TM["S3"]
        props.seabed_bg(c, T, TEAL, blur=14, floor=900)
        if T > wf("S3", "pumps") - .2:
            with layer_alpha(c, seg(T, wf("S3", "pumps") - .2, wf("S3", "pumps") + .3)): props.xray_bg(c, T, hexc("#03202a"))
        xk = seg(T, wf("S3", "pumps") - .2, wf("S3", "pumps") + .3)
        rot = 8 * math.sin(T * .5)
        with layer_alpha(c, 1 - .65 * xk): chars.starfish(c, 820, 560, 1.35, T, rot=rot, look=(.3, .2))
        canals(c, 820, 560, 1.2, T, k=xk, rot=rot)
        no_blood(c, 1500, 330, 1.0, T, wf("S3", "blood"))
        K.tag(c, "SEAWATER", 1500, 640, 80, T, wf("S3", "seawater"), col=CYAN)
        if T > wf("S3", "pumps"): props.gulpcam_frame(c, T, a=xk)
    elif T < TM["S6"] - .05:                                     # tug of war: the clam's muscle tires, a crack opens
        t0 = TM["S4"]; crack = wf("S5", "crack")
        pull = 1.0; tired = seg(T, t0, crack)
        gap = .22 * ease_out(seg(T, crack - .2, crack + .3))
        dx, dy = shake(T, crack, .3, 12)
        with camera(c, 1.0, W / 2, H / 2, 0, dx, dy): wide(c, T, gap=gap, pull=pull, fear=tired, strain=1 - tired * .3, zoom=1.1)
        props.fatigue_meter(c, 1640, 240, 1.0, T, 1 - tired)
        K.label(c, "PULL!", 420, 220, 130, T, wf("S4", "pulls"), col=YEL, t_out=crack - .3, rot=-6)
        props.sound_word(c, T, crack, "CRACK!", 1180, 330, 150, color=skia.ColorWHITE, t_out=t_next - .3)
    elif T < TM["S7"] - .05:                                     # one millimetre macro
        t0 = TM["S6"]
        props.seabed_bg(c, T, NIGHT, blur=16, floor=900)
        with camera(c, 4.2, 1180, 760): chars.clam(c, 1180, 820, 1.25, T, gap=.22, strain=.8, fear=1.0, look=(0, -.6))
        y = 560
        for sd in (-1, 1): red_arrow(c, 960 + sd * 420, y + sd * 0, 960 + sd * 60, y, T, t0 + .1)
        K.label(c, "1 mm", 960, 360, 170, T, wf("S6", "millimetre"), col=YEL)
    elif T < TM["S9"] - .05:                                     # GULP-CAM: stomach out of the mouth, into the shell
        t0 = TM["S7"]; tdig = TM["S8"]
        c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 600), 1300, [hexc("#3a0c2a"), hexc("#14061e"), hexc("#06020c")], [0, .5, 1]))
        props.scanlines(c, a=.08, off=int(T * 60) % 8)
        spread = ease_out(seg(T, wf("S7", "slides"), TM["S8"] + .3)); meat = 1 - .82 * smooth(seg(T, tdig, TM["S9"]))
        x, y, s = 800, 760, 1.0
        chars.clam_side(c, x, y, s, T, gap=.75, meat=meat, muscle=.35, seed=1, thick=True)
        with layer_alpha(c, .9): chars.starfish(c, W - 160, y - 560, 1.0, T, rot=20, xray=True, cardiac_out=1.0)
        E9.stomach_in(c, T, x, y, s, spread)
        if T > tdig - .2:
            props.drip_drops(c, T, x - 40, y - 140, n=9, col=LIME, a=.9 * seg(T, tdig - .2, tdig + .2), spread=300)
            red_arrow(c, x + 380, y - 360, x + 60, y - 120, T, tdig, color=LIME)
        props.gulpcam_frame(c, T, a=smooth(seg(T, t0, t0 + .25)))
        K.tag(c, "STOMACH", 560, 220, 80, T, wf("S7", "stomach"), col=PINK)
        props.sound_word(c, T, wf("S8", "digests"), "SLURP!", 1350, 230, 160, color=PINK, t_out=t_next - .3)
    else:                                                        # the stomach slides back: an empty shell
        t0 = TM["S9"]; te = wf("S9", "empty")
        props.seabed_bg(c, T, SEA, blur=12, floor=820)
        sx = lerp(820, 300, ease_io(seg(T, te, te + 2.0)))
        chars.clam(c, 1220, 860, 1.25, T, gap=1.0, empty=True, seed=5)
        sq = 1 + .1 * pulse(T, wf("S9", "back"), .4)
        c.save(); c.translate(sx, 620); c.scale(sq, 2 - sq); chars.starfish(c, 0, 0, 1.0, T, look=(-1, .2), mouth="grin"); c.restore()
        props.sound_word(c, T, wf("S9", "back"), "GULP!", 560, 230, 170, color=YEL, t_out=te + .4)
        red_ring(c, 1220, 830, 230, T, te)
        K.label(c, "EMPTY", 1220, 560, 110, T, te + .2, col=skia.ColorWHITE)

"""Props + backgrounds. Add new ones; never rewrite existing ones.
EP06: sky_sea, underwater, xray_bg, waves, splash, replay_banner, rewind_icon, pause_icon, gulpcam_frame, sun_glow."""
from engine.lib import *

def sky_sea(c, T, pal, horizon=1150, cam_y=0.0, blur=8, sun=(760, 760)):
    """Layered sky + distant sea. pal: dict(top, mid, low, sea, sea2, glow). cam_y shifts parallax."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, horizon), [pal["top"], pal["mid"], pal["low"]], [0, .6, 1]))
    with blurred(c, blur):
        sx, sy = sun[0], sun[1] + cam_y * 0.1
        c.drawCircle(sx, sy, 420, rad((sx, sy), 420, [alpha(pal["glow"], .55), alpha(pal["glow"], 0)]))
        c.drawCircle(sx, sy, 110, P(alpha(pal["glow"], .9)))
        r = rng(4)
        for i in range(6):  # soft clouds, slow drift
            cx = (r.random() * 1600 + T * (8 + 6 * r.random())) % 1600 - 260; cy = 220 + r.random() * 600 + cam_y * 0.15
            for k in range(4):
                c.drawOval(skia.Rect.MakeXYWH(cx + k * 70, cy - 20 * (k % 2), 240, 80), P(alpha(skia.ColorWHITE, .10)))
        hy = horizon + cam_y * 0.3
        c.drawRect(skia.Rect.MakeLTRB(0, hy, W, H), lin((0, hy), (0, H), [pal["sea"], pal["sea2"]]))
        for k in range(10):
            y = hy + 20 + k * k * 9
            c.drawLine(0, y + 4 * math.sin(T * 1.5 + k), W, y + 4 * math.sin(T * 1.5 + k + 1), P(alpha(pal["glow"], .10), stroke=3 + k))
        # sun path sparkle on the water
        for k in range(18):
            y = hy + 15 + k * 22; w = 40 + k * 14
            c.drawLine(sx - w / 2 + 20 * math.sin(T * 3 + k), y, sx + w / 2 + 20 * math.sin(T * 3 + k), y, P(alpha(pal["glow"], .35 - k * .015), stroke=5))

def waves(c, T, y, color, amp=26, wl=260, speed=1.0, a=1.0, foam=True, h=900, x0=-50, x1=W + 60):
    p = skia.Path(); p.moveTo(x0, y)
    for x in range(int(x0), int(x1), 20):
        p.lineTo(x, y + amp * math.sin(x / wl * 2 * math.pi + T * 2.2 * speed) + amp * .4 * math.sin(x / (wl * .43) - T * 3 * speed))
    p.lineTo(x1, y + h); p.lineTo(x0, y + h); p.close()
    c.drawPath(p, lin((0, y - amp), (0, y + h), [alpha(shade(color, .15), a), alpha(shade(color, -.45), a)]))
    if foam:
        c.drawPath(p, P(alpha(skia.ColorWHITE, .5 * a), stroke=6))

def underwater(c, T, pal, blur=10):
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    with blurred(c, blur):
        for i in range(7):  # god rays
            x = 100 + i * 150 + 40 * math.sin(T * .4 + i)
            p = skia.Path(); p.moveTo(x - 30, 0); p.lineTo(x + 30, 0); p.lineTo(x + 220, H); p.lineTo(x + 80, H); p.close()
            c.drawPath(p, P(alpha(skia.ColorWHITE, .05 + .03 * math.sin(T + i))))
        r = rng(9)
        for i in range(14):  # distant fish school silhouettes
            x = (r.random() * 1400 - T * 40 * (1 + r.random())) % 1400 - 160; y = 900 + r.random() * 700
            c.drawOval(skia.Rect.MakeXYWH(x, y, 46, 16), P(alpha(pal["low"], .9)))
    bubbles(c, T, (0, 200, W, H), n=16, seed=21, a=.45)

def xray_bg(c, T, base=None):
    base = base or hexc("#04182b")
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .8, [shade(base, .12), base]))
    g = P(alpha(hexc("#3fd8ff"), .09), stroke=2)
    off = (T * 30) % 90
    for x in range(0, W + 90, 90): c.drawLine(x, 0, x, H, g)
    for y in range(-90, H + 90, 90): c.drawLine(0, y + off, W, y + off, g)
    sy = (T * 600) % (H + 400) - 200
    c.drawRect(skia.Rect.MakeLTRB(0, sy, W, sy + 160), lin((0, sy), (0, sy + 160), [alpha(hexc("#3fd8ff"), 0), alpha(hexc("#3fd8ff"), .10), alpha(hexc("#3fd8ff"), 0)]))

def gulpcam_frame(c, T, a=1.0, label="GULP-CAM"):
    """Signature device: viewfinder corners + REC dot + label (top inside safe zone)."""
    if a <= 0: return
    col = alpha(hexc("#7ff0ff"), a); m, L = 90, 110
    for (x, y, dx, dy) in [(m, 220, 1, 1), (W - m, 220, -1, 1), (m, H - 470, 1, -1), (W - m, H - 470, -1, -1)]:
        c.drawLine(x, y, x + dx * L, y, P(col, stroke=10)); c.drawLine(x, y, x, y + dy * L, P(col, stroke=10))
    if (T * 2) % 1 < .6: c.drawCircle(150, 300, 16, P(alpha(hexc("#ff3b3b"), a)))
    text(c, label, 182, 316, 50, fill=col, align="l", a=a)

def splash(c, T, t0, x, y, scale=1.0, seed=2):
    """Crown splash + droplets, physically thrown (pure function of T-t0)."""
    dt = T - t0
    if dt < 0 or dt > 1.6: return
    r = rng(seed)
    k = ease_out(seg(dt, 0, .35)); fade = 1 - seg(dt, .7, 1.6)
    # crown
    crown = skia.Path(); n = 9; R = 240 * scale * k
    crown.moveTo(x - R, y)
    for i in range(n + 1):
        u = i / n; xx = x - R + 2 * R * u
        hh = (180 + 140 * r.random()) * scale * math.sin(math.pi * seg(dt, 0, .9)) * (0.6 + 0.4 * math.sin(math.pi * u))
        crown.lineTo(xx, y - hh); crown.lineTo(xx + R / n, y - hh * .4)
    crown.lineTo(x + R, y); crown.close()
    c.drawPath(crown, P(alpha(hexc("#d9f5ff"), .85 * fade)))
    c.drawPath(crown, P(alpha(skia.ColorWHITE, fade), stroke=5))
    for i in range(34):
        ang = -math.pi / 2 + (r.random() - .5) * 2.4; sp = (700 + 900 * r.random()) * scale
        px = x + math.cos(ang) * sp * dt; py = y + math.sin(ang) * sp * dt + 0.5 * 2600 * dt * dt
        if py > y + 40: continue
        c.drawCircle(px, py, (8 + 14 * r.random()) * scale, P(alpha(hexc("#e6f8ff"), fade)))
    # ring ripple
    rr = 80 + 700 * ease_out(seg(dt, 0, 1.4))
    c.drawOval(skia.Rect.MakeXYWH(x - rr, y - rr * .12, 2 * rr, rr * .24), P(alpha(skia.ColorWHITE, .6 * fade), stroke=6))

def replay_banner(c, T, t0, t1, label="REPLAY", y=420):
    """Sports-TV replay wipe: angled colour bands sweep across, label pops."""
    if T < t0 or T > t1 + .4: return
    k_in = ease_io(seg(T, t0, t0 + .35)); k_out = ease_io(seg(T, t1, t1 + .35))
    x0 = lerp(-W * 1.4, 0, k_in) + lerp(0, W * 1.4, k_out)
    c.save(); c.translate(x0, 0); c.skew(-0.25, 0)
    for i, col in enumerate([hexc("#ffd83a"), hexc("#ff3b4e"), hexc("#14121c")]):
        c.drawRect(skia.Rect.MakeXYWH(-100 + i * 40, y - 110 + i * 26, W + 400, 200 - i * 52), P(col))
    c.restore()
    s = pop(T, t0 + .2, .25, out_t=t1, out_dur=.2)
    text(c, label, W / 2 + x0 * .3, y + 30, 120, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", scale=s, rot=-4)

def rewind_icon(c, x, y, s, a=1.0, col=None):
    col = alpha(col or skia.ColorWHITE, a)
    for k in range(2):
        p = skia.Path(); ox = x - k * 52 * s
        p.moveTo(ox, y - 40 * s); p.lineTo(ox, y + 40 * s); p.lineTo(ox - 60 * s, y); p.close()
        c.drawPath(p, P(alpha(skia.ColorBLACK, .4 * a), stroke=12 * s)); c.drawPath(p, P(col))

def pause_icon(c, x, y, s, a=1.0):
    for dx in (-26, 26):
        r = skia.Rect.MakeXYWH(x + dx * s - 15 * s, y - 50 * s, 30 * s, 100 * s)
        c.drawRoundRect(r, 6, 6, P(alpha(skia.ColorBLACK, .5 * a), stroke=12 * s)); c.drawRoundRect(r, 6, 6, P(alpha(skia.ColorWHITE, a)))

def scanlines(c, a=0.15, off=0):
    p = P(alpha(skia.ColorBLACK, a))
    for y in range(int(off) % 6, H, 6): c.drawRect(skia.Rect.MakeXYWH(0, y, W, 2), p)

def number_slam(c, T, t0, big, small=None, y=620, color=None, t_out=None, size=230, rot=-5):
    """Big number with overshoot + optional sub label. Returns active bool."""
    if T < t0 or (t_out and T > t_out + .25): return False
    s = pop(T, t0, .26, out_t=t_out, out_dur=.2)
    text(c, big, W / 2, y, size, fill=color or hexc("#ffd83a"), name="Bangers-Regular.ttf", scale=s, rot=rot, sw=size * .09)
    if small: text(c, small, W / 2, y + size * .62, size * .38, scale=pop(T, t0 + .12, .22, out_t=t_out), rot=rot)
    return True

def sound_word(c, T, t0, word, x, y, size=200, color=None, rot=-8, t_out=None):
    s = pop(T, t0, .2, out_t=t_out or t0 + 1.0, out_dur=.2)
    text(c, word, x, y, size, fill=color or skia.ColorWHITE, name="Bangers-Regular.ttf", scale=s, rot=rot + 3 * math.sin(T * 20) * (1 - seg(T, t0, t0 + .3)), sw=size * .1)

# ------------------------------------------------------------------ EP07 props (pond at night, icons)
def pond_bg(c, T, pal, cam_x=0.0, blur=10, horizon=1100):
    """Night pond: sky gradient, moon glow, blurred reeds + bokeh fireflies (bg layer), water plane."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .55, 1]))
    c.drawCircle(780 - cam_x * .05, 430, 420, rad((780 - cam_x * .05, 430), 420, [alpha(pal["glow"], .35), alpha(pal["glow"], 0)]))
    with blurred(c, blur):
        r = rng(21)
        for i in range(26):   # reeds (far)
            x = (r.random() * 1600 - 260 - cam_x * .25) ; hgt = 500 + 600 * r.random(); sway = 18 * math.sin(T * .9 + i)
            c.drawPath(smooth_path([(x, horizon + 40), (x + sway * .5, horizon - hgt * .5), (x + sway, horizon - hgt)], closed=False),
                       P(alpha(pal["reed"], .85), stroke=10 + 10 * r.random()))
            if i % 3 == 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(x + sway - 14, horizon - hgt - 10, 28, 110), 14, 14, P(alpha(shade(pal["reed"], -.2), .9)))
        c.drawRect(skia.Rect.MakeLTRB(-50, horizon, W + 50, H + 50), lin((0, horizon), (0, H), [pal["water"], shade(pal["water"], -.5)]))
        for i in range(14):   # moon glints on water
            y = horizon + 30 + i * 30; w = 200 - i * 10 + 30 * math.sin(T * 2 + i)
            c.drawRect(skia.Rect.MakeXYWH(780 - cam_x * .1 - w / 2 + 20 * math.sin(T + i), y, w, 6), P(alpha(pal["glow"], .25)))
    r = rng(23)
    for i in range(16):   # fireflies (bokeh)
        x = (r.random() * W + 25 * math.sin(T * .7 + i * 2) - cam_x * .4) % W; y = 250 + r.random() * 900 + 30 * math.sin(T * .9 + i)
        a = .35 + .35 * math.sin(T * 3 + i * 1.7)
        c.drawCircle(x, y, 10 + 10 * r.random(), P(alpha(hexc("#fff3a0"), a * .5), blur=8))
        c.drawCircle(x, y, 3, P(alpha(hexc("#fffbe0"), a)))

def lily_pad(c, x, y, rx, T, col=None, seed=0, flower=False):
    col = col or hexc("#2f8f46"); ry = rx * .34; bob = 4 * math.sin(T * 1.4 + seed)
    contact_shadow(c, x, y + ry * .6 + bob, rx * 2.1, ry * .7, .4)
    p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(x - rx, y - ry + bob, 2 * rx, 2 * ry))
    notch = skia.Path(); notch.moveTo(x, y + bob); notch.lineTo(x + rx * .2, y + ry * 1.2 + bob); notch.lineTo(x - rx * .2, y + ry * 1.2 + bob); notch.close()
    p = skia.Op(p, notch, skia.PathOp.kDifference_PathOp) or p
    shaded(c, p, col, light=(-.3, -.8), rim=hexc("#b8ff9e"), rim_w=6, outline=hexc("#0f2a18"), ow=5, gloss=False)
    for k in range(6):
        a = math.pi * (.15 + k * .14); c.drawLine(x, y + bob, x + math.cos(a + math.pi) * rx * .8, y + bob + math.sin(a + math.pi) * ry * .8, P(alpha(hexc("#b8ff9e"), .3), stroke=3))
    if flower:
        for k in range(7):
            a = k / 7 * 2 * math.pi
            c.drawPath(blob(x - rx * .4 + math.cos(a) * 28, y - 20 + bob + math.sin(a) * 12, 30, 14, n=8, rot=a), P(hexc("#ffc8dd")))
        c.drawCircle(x - rx * .4, y - 24 + bob, 14, P(hexc("#ffd83a")))

def reed_fg(c, T, x, h, col=None, seed=0):
    col = col or hexc("#0d2418"); sway = 14 * math.sin(T * 1.1 + seed)
    c.drawPath(smooth_path([(x, H + 40), (x + sway * .4, H - h * .5), (x + sway, H - h)], closed=False), P(col, stroke=22))

def tooth_no(c, x, y, s, T, t0):
    """Molar icon with a red cross (language-neutral 'no chewing')."""
    k = pop(T, t0, .25)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k); c.rotate(-6)
    tooth = smooth_path([(-70, -60), (-30, -80), (0, -66), (30, -80), (70, -60), (66, 10), (40, 90), (12, 30), (-12, 30), (-40, 90), (-66, 10)], tension=.45)
    c.drawPath(tooth, P(alpha(skia.ColorBLACK, .4), blur=10))
    shaded(c, tooth, hexc("#fbfbf2"), light=(-.4, -.7), outline=hexc("#14121c"), ow=9)
    kx = ease_out(seg(T, t0 + .2, t0 + .45))
    if kx > 0:
        for d in (-1, 1):
            c.drawLine(-110 * kx, -110 * kx * d, 110 * kx, 110 * kx * d, P(hexc("#14121c"), stroke=40))
            c.drawLine(-110 * kx, -110 * kx * d, 110 * kx, 110 * kx * d, P(hexc("#ff2d3b"), stroke=26))
    c.restore()

def padlock(c, x, y, s, T, t0, shake_amp=0.0):
    k = pop(T, t0, .25)
    if k <= 0: return
    c.save(); c.translate(x + shake_amp * math.sin(T * 50), y); c.scale(s * k, s * k)
    c.drawPath(smooth_path([(-40, 0), (-40, -60), (0, -92), (40, -60), (40, 0)], closed=False, tension=.6), P(hexc("#14121c"), stroke=30))
    c.drawPath(smooth_path([(-40, 0), (-40, -60), (0, -92), (40, -60), (40, 0)], closed=False, tension=.6), P(hexc("#c9ccd6"), stroke=18))
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeXYWH(-70, -10, 140, 110), 18, 18)
    shaded(c, body, hexc("#ffc43a"), outline=hexc("#14121c"), ow=8)
    c.drawCircle(0, 35, 14, P(hexc("#14121c"))); c.drawRect(skia.Rect.MakeXYWH(-6, 40, 12, 30), P(hexc("#14121c")))
    c.restore()

def arrow_glyph(c, x, y, size, color=None, a=1.0):
    """'→' drawn as a path (Lilita One lacks it)."""
    color = alpha(color or skia.ColorWHITE, a); L = size * .8; t = size * .14
    p = skia.Path(); p.moveTo(x - L / 2, y - t / 2); p.lineTo(x + L / 2 - size * .3, y - t / 2); p.lineTo(x + L / 2 - size * .3, y - size * .3)
    p.lineTo(x + L / 2, y); p.lineTo(x + L / 2 - size * .3, y + size * .3); p.lineTo(x + L / 2 - size * .3, y + t / 2); p.lineTo(x - L / 2, y + t / 2); p.close()
    c.drawPath(p, P(alpha(hexc("#14121c"), a), stroke=size * .1)); c.drawPath(p, P(color))

def drop_icon(c, x, y, r, col, thick=0.0):
    """Liquid drop; thick>0 adds a honey-like drip string."""
    p = skia.Path(); p.moveTo(x, y - r * 1.6); p.cubicTo(x + r * .4, y - r * .9, x + r, y - r * .3, x + r, y + r * .1)
    p.arcTo(skia.Rect.MakeXYWH(x - r, y - r * .9, 2 * r, 2 * r), 0, 180, False); p.cubicTo(x - r, y - r * .3, x - r * .4, y - r * .9, x, y - r * 1.6); p.close()
    shaded(c, p, col, outline=hexc("#14121c"), ow=6)
    if thick > 0: c.drawLine(x, y + r, x, y + r + 60 * thick, P(col, stroke=r * .35))

def gauge(c, x, y, R, k, T):
    """Half-dial from a thin drop (left) to a thick drop (right); needle at k 0..1."""
    arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R), 180, 180)
    c.drawPath(arc, P(hexc("#14121c"), stroke=46))
    p = lin((x - R, y), (x + R, y), [hexc("#7fe3ff"), hexc("#ffd166"), hexc("#ff8c1a")]); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(30)
    c.drawPath(arc, p)
    drop_icon(c, x - R - 10, y + 80, 36, hexc("#9fe8ff"))
    drop_icon(c, x + R + 10, y + 80, 36, hexc("#ffb02e"), thick=.6)
    a = math.pi + math.pi * clamp(k) + .05 * math.sin(T * 30) * (0 < k < 1)
    c.drawLine(x, y, x + math.cos(a) * R * .85, y + math.sin(a) * R * .85, P(hexc("#14121c"), stroke=22))
    c.drawLine(x, y, x + math.cos(a) * R * .85, y + math.sin(a) * R * .85, P(hexc("#ff2d3b"), stroke=12))
    c.drawCircle(x, y, 22, P(hexc("#14121c"))); c.drawCircle(x, y, 14, P(hexc("#ffd83a")))

def gulp_icon(c, x, y, s, k, col=None):
    """Tiny throat-gulp badge used as a counter unit."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.drawCircle(0, 0, 34, P(hexc("#14121c"))); c.drawCircle(0, 0, 27, P(col or hexc("#7ff0ff")))
    c.drawPath(smooth_path([(-12, -10), (0, 4), (12, -10)], closed=False), P(hexc("#14121c"), stroke=7))
    c.restore()

# ------------------------------------------------------------------ EP08 props (Carolina bog at dusk, LED counter, timers)
def bog_bg(c, T, pal, cam_x=0.0, blur=12, horizon=1180, sun=None):
    """Dusky bog: amber sky, longleaf-pine silhouettes, blurred grasses + pitcher-ish stalks (bg/mid layers), mossy ground."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    sx, sy = sun or (300, 820)
    c.drawCircle(sx - cam_x * .04, sy, 520, rad((sx - cam_x * .04, sy), 520, [alpha(pal["glow"], .55), alpha(pal["glow"], 0)]))
    c.drawCircle(sx - cam_x * .04, sy, 90, P(alpha(pal["glow"], .9), blur=10))
    with blurred(c, blur):
        r = rng(81)
        for i in range(9):    # pine silhouettes
            x = (r.random() * 1500 - 200 - cam_x * .12); top = horizon - 700 - 400 * r.random()
            c.drawLine(x, horizon + 20, x, top, P(pal["far"], stroke=18))
            for k in range(5):
                yy = top + k * 90; w = 120 - k * 6 + 40 * r.random()
                c.drawOval(skia.Rect.MakeXYWH(x - w / 2 + 20 * math.sin(i + k), yy - 30, w, 70), P(pal["far"]))
        for i in range(40):   # grasses
            x = (r.random() * 1700 - 300 - cam_x * .3); hgt = 220 + 420 * r.random(); sway = 16 * math.sin(T * 1.1 + i)
            c.drawPath(smooth_path([(x, horizon + 80), (x + sway * .5, horizon - hgt * .5), (x + sway, horizon - hgt)], closed=False),
                       P(alpha(pal["grass"], .9), stroke=6 + 6 * r.random()))
        c.drawRect(skia.Rect.MakeLTRB(-50, horizon, W + 50, H + 50), lin((0, horizon), (0, H), [pal["ground"], shade(pal["ground"], -.55)]))
        for i in range(30):   # moss tufts
            x = (r.random() * 1500 - 200 - cam_x * .5); yy = horizon + 40 + 600 * r.random()
            c.drawOval(skia.Rect.MakeXYWH(x, yy, 160 + 120 * r.random(), 50), P(alpha(shade(pal["ground"], .25), .7)))
    r = rng(83)
    for i in range(22):   # pollen / dust motes (fg particles)
        x = (r.random() * W + 20 * math.sin(T * .6 + i) - cam_x * .5) % W; y = (200 + r.random() * 1400 - T * 14 * (1 + r.random())) % 1700 + 100
        a = .3 + .3 * math.sin(T * 2.3 + i * 1.3)
        c.drawCircle(x, y, 7 + 7 * r.random(), P(alpha(pal["glow"], a * .45), blur=6)); c.drawCircle(x, y, 2.5, P(alpha(hexc("#fff8dc"), a)))

_SEG = {0: "abcfed", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc", 5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg"}
def seg_digit(c, x, y, h, d, on, off):
    """One 7-segment digit, top-left at (x,y), height h. Drawn as bevelled paths (no font glyphs)."""
    w = h * .55; t = h * .12
    segs = {"a": ((x + t, y), (x + w - t, y)), "g": ((x + t, y + h / 2), (x + w - t, y + h / 2)), "d": ((x + t, y + h), (x + w - t, y + h)),
            "f": ((x, y + t), (x, y + h / 2 - t)), "b": ((x + w, y + t), (x + w, y + h / 2 - t)),
            "e": ((x, y + h / 2 + t), (x, y + h - t)), "c": ((x + w, y + h / 2 + t), (x + w, y + h - t))}
    lit = _SEG.get(d, "")
    for k, (p0, p1) in segs.items():
        col = on if k in lit else off
        if k in lit: c.drawLine(*p0, *p1, P(alpha(col, .6), stroke=t * 2.2, blur=t * .9))
        c.drawLine(*p0, *p1, P(col, stroke=t))

def led_counter(c, x, y, s, T, n, t_change=-9.0, label=None, a=1.0, col=None, tilt=-4):
    """Thriller touch counter: dark rounded panel, one big glowing lime 7-segment digit; pops + flashes when n changes at t_change."""
    if a <= 0.01: return
    col = col or hexc("#c8ff3a"); off = alpha(hexc("#2a3a18"), .9)
    k = pop(T, t_change, .25) if T < t_change + .25 else 1.0
    sc = s * (1 + .25 * (1 - k) * (T >= t_change)) if T >= t_change else s
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(tilt); c.scale(sc, sc)
        r = skia.Rect.MakeXYWH(-120, -160, 240, 320)
        c.drawRoundRect(r.makeOffset(8, 14), 40, 40, P(alpha(skia.ColorBLACK, .45), blur=14))
        c.drawRoundRect(r, 40, 40, lin((0, -160), (0, 160), [hexc("#262a30"), hexc("#0d0f12")]))
        c.drawRoundRect(r, 40, 40, P(hexc("#05060a"), stroke=10)); c.drawRoundRect(r.makeInset(10, 10), 32, 32, P(alpha(col, .25), stroke=3))
        fl = 1 - seg(T, t_change, t_change + .35) if T >= t_change else 0
        if fl > 0: c.drawRoundRect(r, 40, 40, P(alpha(col, .5 * fl), blur=30))
        seg_digit(c, -60, -110, 220, n, mixc(col, skia.ColorWHITE, .5 * fl), off)
        c.restore()
        if label: text(c, label, x, y + 210 * s, 54 * s, fill=col)

def window_ring(c, x, y, r, T, t0, dur, col=None, a=1.0):
    """'Memory window' timer ring: a full ring that drains clockwise from t0 over dur (no number, just tension)."""
    if T < t0 or a <= 0.01: return
    col = col or hexc("#c8ff3a"); k = 1 - clamp((T - t0) / dur)
    rect = skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r)
    c.drawOval(rect, P(alpha(skia.ColorBLACK, .45 * a), stroke=22))
    c.drawArc(rect, -90, 360 * k, False, P(alpha(col, .5 * a), stroke=20, blur=8))
    c.drawArc(rect, -90, 360 * k, False, P(alpha(col, a), stroke=14))
    for i in range(12):
        an = math.radians(-90 + i * 30)
        c.drawLine(x + math.cos(an) * (r - 30), y + math.sin(an) * (r - 30), x + math.cos(an) * (r - 18), y + math.sin(an) * (r - 18), P(alpha(skia.ColorWHITE, .5 * a), stroke=4))

def twig(c, x, y, L, T, rot=0.0, col=None):
    col = col or hexc("#7a5132"); c.save(); c.translate(x, y); c.rotate(rot)
    pth = smooth_path([(-L / 2, 0), (-L / 6, -6), (L / 6, 4), (L / 2, -2)], closed=False)
    c.drawPath(pth, P(hexc("#1d140c"), stroke=34)); c.drawPath(pth, P(col, stroke=24)); c.drawPath(pth, P(alpha(shade(col, .4), .8), stroke=6))
    for bx, by, a in ((-L * .2, -6, -40), (L * .25, 2, 35)):
        c.save(); c.translate(bx, by); c.rotate(a)
        c.drawLine(0, 0, 0, -L * .22, P(hexc("#1d140c"), stroke=20)); c.drawLine(0, 0, 0, -L * .22, P(col, stroke=12)); c.restore()
    for k in range(4): c.drawLine(-L * .4 + k * L * .22, -4, -L * .33 + k * L * .22, 6, P(alpha(hexc("#3a2414"), .7), stroke=3))
    c.restore()

def raindrop(c, x, y, r, T, a=1.0):
    p = skia.Path(); p.moveTo(x, y - r * 1.9); p.cubicTo(x + r * .4, y - r * 1.1, x + r, y - r * .4, x + r, y + r * .2)
    p.cubicTo(x + r, y + r * .8, x + r * .55, y + r, x, y + r); p.cubicTo(x - r * .55, y + r, x - r, y + r * .8, x - r, y + r * .2)
    p.cubicTo(x - r, y - r * .4, x - r * .4, y - r * 1.1, x, y - r * 1.9); p.close()
    with layer_alpha(c, a):
        c.drawPath(p, rad((x - r * .3, y - r * .2), r * 1.6, [hexc("#e8fbff"), hexc("#7fd2ff"), hexc("#2a7fc0")], [0, .5, 1]))
        c.drawPath(p, P(hexc("#0d2a45"), stroke=5)); c.drawOval(skia.Rect.MakeXYWH(x - r * .55, y - r * .4, r * .35, r * .55), P(alpha(skia.ColorWHITE, .8)))

def day_dial(c, x, y, R, T, k, days_label=None, a=1.0):
    """Time-lapse dial: a half-circle sky arc where sun and moon chase each other; k = progress (0..1) through the day cycles."""
    if a <= .01: return
    with layer_alpha(c, a):
        rect = skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R)
        c.drawArc(rect, 180, 180, False, P(alpha(skia.ColorWHITE, .35), stroke=8))
        for i in range(2):
            ph = (k + i * .5) % 1; an = math.pi * (1 + ph)
            px, py = x + math.cos(an) * R, y + math.sin(an) * R
            if i == 0:
                c.drawCircle(px, py, 60, P(alpha(hexc("#ffd36a"), .6), blur=20)); c.drawCircle(px, py, 40, rad((px - 10, py - 10), 50, [hexc("#fff3b0"), hexc("#ffb02e")]))
                for j in range(8):
                    aa = j * math.pi / 4 + T; c.drawLine(px + math.cos(aa) * 52, py + math.sin(aa) * 52, px + math.cos(aa) * 70, py + math.sin(aa) * 70, P(hexc("#ffd36a"), stroke=7))
            else:
                c.drawCircle(px, py, 36, P(hexc("#eef3ff"))); c.drawCircle(px + 16, py - 10, 32, P(hexc("#1a2140")))
                c.drawCircle(px, py, 36, P(alpha(hexc("#ffffff"), .5), stroke=4))
        if days_label: text(c, days_label, x, y + 40, 110, fill=hexc("#ffd83a"), name="Bangers-Regular.ttf", scale=pop(T, 0, .01))


# ------------------------------------------------------------------ EP09 props (midnight harbour heist)
def seabed_bg(c, T, pal, blur=10, cam_x=0.0, floor=1380, kelp=True):
    """Night seabed: gradient water, moon rays, far rocks + kelp (blurred), sand floor with ripples. pal: top, mid, low, far, sand, glow."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    with blurred(c, blur):
        for i in range(6):
            x = 80 + i * 190 + 50 * math.sin(T * .35 + i) - cam_x * .2
            p = skia.Path(); p.moveTo(x - 40, -10); p.lineTo(x + 40, -10); p.lineTo(x + 260, H); p.lineTo(x + 60, H); p.close()
            c.drawPath(p, P(alpha(pal["glow"], .06 + .03 * math.sin(T * .9 + i))))
        r = rng(19)
        for i in range(7):    # far rocks
            rx = (i * 200 - cam_x * .35) % 1500 - 200
            c.drawPath(blob(rx, floor - 40, 150 + 60 * r.random(), 110 + 60 * r.random(), n=9, seed=i), P(pal["far"]))
        if kelp:
            for i in range(6):
                kx = (i * 230 + 90 - cam_x * .5) % 1400 - 150
                pts = [(kx + 40 * math.sin(T * .9 + i + j * .6) * j / 6, floor - j * 150) for j in range(8)]
                c.drawPath(smooth_path(pts, closed=False), P(shade(pal["far"], .12), stroke=34))
    sand = skia.Path(); sand.moveTo(0, floor)
    for i in range(13): sand.lineTo(i * 90, floor + 14 * math.sin(i * 1.3 + cam_x * .004))
    sand.lineTo(W, H); sand.lineTo(0, H); sand.close()
    c.drawPath(sand, lin((0, floor), (0, H), [pal["sand"], shade(pal["sand"], -.55)]))
    for j in range(6):
        yy = floor + 60 + j * 80
        c.drawPath(smooth_path([(x_, yy + 8 * math.sin(x_ * .02 + j - cam_x * .01)) for x_ in range(-40, W + 80, 120)], closed=False),
                   P(alpha(shade(pal["sand"], .2), .35), stroke=5))
    bubbles(c, T, (0, 200, W, floor), n=12, seed=23, a=.35)

def blueprint_bg(c, T, base=None, grid=None):
    """Blueprint paper: deep blue, fine + bold cyan grid, light wear."""
    base = base or hexc("#0d2a5c"); grid = grid or hexc("#7fd8ff")
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 900), 1300, [shade(base, .15), base, shade(base, -.45)], [0, .5, 1]))
    for i in range(0, W + 60, 60): c.drawLine(i, 0, i, H, P(alpha(grid, .10 if i % 240 else .22), stroke=2 if i % 240 else 3))
    for j in range(0, H + 60, 60): c.drawLine(0, j, W, j, P(alpha(grid, .10 if j % 240 else .22), stroke=2 if j % 240 else 3))

def sketch_line(c, pts, T, t0, dur=.5, col=None, sw=6, closed=False):
    """Blueprint chalk line drawn on over dur seconds."""
    k = seg(T, t0, t0 + dur)
    if k <= 0: return
    p = smooth_path(pts, closed=closed, tension=.5)
    meas = skia.PathMeasure(p, False); L = meas.getLength()
    seg_ = skia.Path(); meas.getSegment(0, L * k, seg_, True)
    c.drawPath(seg_, P(col or hexc("#bff0ff"), stroke=sw))

def target_stamp(c, x, y, s, T, t0, word="TARGET", col=None):
    """Rubber-stamp box that slams in (rotated, red)."""
    k = pop(T, t0, .22)
    if k <= 0: return
    col = col or hexc("#ff3b4a")
    c.save(); c.translate(x, y); c.rotate(-10); c.scale(s * (1 + .6 * (1 - min(1, k))), s * (1 + .6 * (1 - min(1, k))))
    w = measure(word, 110, "Bangers-Regular.ttf") + 60
    box = skia.Path(); box.addRoundRect(skia.Rect.MakeXYWH(-w / 2, -95, w, 120), 14, 14)
    c.drawPath(box, P(alpha(col, .9 * min(1, k)), stroke=12))
    text(c, word, 0, 0, 110, fill=col, stroke=None, name="Bangers-Regular.ttf", shadow=False, a=min(1, k))
    c.restore()

def fatigue_meter(c, x, y, s, T, level, label=None, a=1.0):
    """Battery-style strength meter (level 1 full green -> 0 empty red), blinking when low."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        body = skia.Path(); body.addRoundRect(skia.Rect.MakeXYWH(-150, -60, 300, 120), 22, 22)
        c.drawPath(body, P(hexc("#14121c"))); c.drawRoundRect(skia.Rect.MakeXYWH(150, -26, 26, 52), 8, 8, P(hexc("#14121c")))
        c.drawPath(body, P(hexc("#e8eef5"), stroke=10))
        lv = clamp(level); col = mixc(hexc("#ff3b4a"), hexc("#5cff7a"), clamp(lv * 1.6 - .2))
        blink = 1.0 if lv > .25 else .55 + .45 * (math.sin(T * 18) > 0)
        n = 5
        for i in range(n):
            on = lv * n > i
            c.drawRoundRect(skia.Rect.MakeXYWH(-134 + i * 54, -44, 46, 88), 8, 8, P(alpha(col, (.95 if on else .12) * blink)))
        if label: text(c, label, 0, -88, 64)
        c.restore()

def safe_dial(c, x, y, R, T, ang, a=1.0, col=None):
    """Combination dial (drawn ticks, no glyphs) turned to angle ang (degrees)."""
    if a <= 0: return
    col = col or hexc("#c9ccd6")
    with layer_alpha(c, a):
        c.drawCircle(x, y, R + 18, P(hexc("#14121c")))
        c.drawCircle(x, y, R, rad((x - R * .3, y - R * .4), R * 1.6, [hexc("#ffffff"), col, shade(col, -.45)]))
        c.save(); c.translate(x, y); c.rotate(ang)
        for i in range(40):
            L = 26 if i % 5 == 0 else 12
            c.drawLine(0, -R + 8, 0, -R + 8 + L, P(hexc("#14121c"), stroke=6 if i % 5 == 0 else 3)); c.rotate(9)
        c.restore()
        c.drawCircle(x, y, R * .45, rad((x - 10, y - 14), R * .6, [hexc("#f4f6fa"), shade(col, -.2)]))
        c.drawCircle(x, y, R * .45, P(hexc("#14121c"), stroke=6))
        tri = skia.Path(); tri.moveTo(x - 18, y - R - 40); tri.lineTo(x + 18, y - R - 40); tri.lineTo(x, y - R - 10); tri.close()
        c.drawPath(tri, P(hexc("#ff3b4a"))); c.drawPath(tri, P(hexc("#14121c"), stroke=5))

def caliper(c, x, y, s, T, open_mm_px, a=1.0, col=None):
    """Measuring caliper (jaws open by open_mm_px pixels at the tip), pointing down at (x, y)."""
    if a <= 0: return
    col = col or hexc("#d8dde8"); out = hexc("#14121c")
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        bar = skia.Path(); bar.addRoundRect(skia.Rect.MakeXYWH(-40, -520, 80, 380), 12, 12)
        shaded(c, bar, col, outline=out, ow=6)
        for i in range(16): c.drawLine(-40, -500 + i * 22, -40 + (24 if i % 5 == 0 else 12), -500 + i * 22, P(out, stroke=3))
        for d, off in ((-1, -open_mm_px / 2), (1, open_mm_px / 2)):
            jaw = skia.Path(); jaw.moveTo(off - 26 * (d < 0), -150); jaw.lineTo(off + 26 * (d > 0), -150); jaw.lineTo(off, 0); jaw.close()
            shaded(c, jaw, shade(col, -.05), outline=out, ow=5)
        c.restore()

def laser_grid(c, T, t0, t1, a=1.0, col=None):
    """Heist laser beams sweeping across the frame (on between t0..t1)."""
    k = seg(T, t0, t0 + .25) * (1 - seg(T, t1 - .25, t1)) * a
    if k <= 0: return
    col = col or hexc("#ff2d3b")
    for i in range(5):
        y0 = 300 + i * 260 + 120 * math.sin(T * 1.3 + i * 1.7); y1 = y0 + 260 * math.sin(T * .8 + i)
        c.drawLine(-20, y0, W + 20, y1, P(alpha(col, .35 * k), stroke=18, blur=10))
        c.drawLine(-20, y0, W + 20, y1, P(alpha(hexc("#ffd0d4"), .9 * k), stroke=4))

def drip_drops(c, T, x, y, n=6, col=None, a=1.0, seed=3, spread=120):
    """Digestive-juice droplets falling/fizzing from (x, y)."""
    col = col or hexc("#c8ff7a"); r = rng(seed)
    for i in range(n):
        ph = (T * (.9 + .4 * r.random()) + r.random()) % 1
        dx = (r.random() - .5) * spread
        c.drawPath(blob(x + dx, y + ph * 160, 9, 13, n=8), P(alpha(col, a * (1 - ph))))
# ------------------------------------------------------------------ EP10: beach race track, versus split, meters, scoreboard, body X-ray
def beach_race_bg(c, T, pal, cam_x=0.0, blur=10, horizon=820, lanes=True, lane_cols=None):
    """Dusk beach: teal sky to magenta sunset, low sun, blurred palms + sea (bg/mid parallax), sand with two race lanes in perspective.
    pal: dict(top, mid, low, glow, sea, sand, far). lane_cols: (left, right) lane tints."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, horizon), [pal["top"], pal["mid"], pal["low"]], [0, .62, 1]))
    sx = 760 - cam_x * .04
    c.drawCircle(sx, horizon - 60, 560, rad((sx, horizon - 60), 560, [alpha(pal["glow"], .6), alpha(pal["glow"], 0)]))
    c.drawCircle(sx, horizon - 40, 120, P(alpha(pal["glow"], .95), blur=8))
    with blurred(c, blur):
        r = rng(101)
        for i in range(5):   # palm silhouettes
            x = (r.random() * 1400 - 150 - cam_x * .15); hgt = 420 + 260 * r.random(); lean = (r.random() - .5) * 160
            c.drawPath(smooth_path([(x, horizon + 30), (x + lean * .4, horizon - hgt * .5), (x + lean, horizon - hgt)], closed=False), P(pal["far"], stroke=22))
            for k in range(6):
                a = -math.pi * (.05 + k * .18) + .05 * math.sin(T * 1.3 + i + k)
                ex, ey = x + lean + 190 * math.cos(a), horizon - hgt - 150 * math.sin(a) * .6 + 60
                c.drawPath(smooth_path([(x + lean, horizon - hgt), ((x + lean + ex) / 2, horizon - hgt - 60), (ex, ey)], closed=False), P(pal["far"], stroke=26))
        c.drawRect(skia.Rect.MakeLTRB(-50, horizon - 10, W + 50, horizon + 140), lin((0, horizon), (0, horizon + 140), [pal["sea"], shade(pal["sea"], -.4)]))
        for i in range(6):   # glints on the sea
            gx = (sx - 200 + i * 80 + 30 * math.sin(T * 1.5 + i)); c.drawLine(gx, horizon + 20 + i * 18, gx + 90, horizon + 20 + i * 18, P(alpha(pal["glow"], .55), stroke=6))
    c.drawRect(skia.Rect.MakeLTRB(-50, horizon + 130, W + 50, H + 50), lin((0, horizon + 130), (0, H), [pal["sand"], shade(pal["sand"], -.55)]))
    if lanes:
        lc = lane_cols or (hexc("#33c8ff"), hexc("#ff7a5a"))
        vx, vy = W / 2 - cam_x * .3, horizon + 40
        for j, col in enumerate(lc):
            p = skia.Path(); x0, x1 = (-420, W / 2) if j == 0 else (W / 2, W + 420)
            p.moveTo(vx + (x0 - vx) * .08, horizon + 140); p.lineTo(vx + (x1 - vx) * .08, horizon + 140); p.lineTo(x1, H + 20); p.lineTo(x0, H + 20); p.close()
            c.drawPath(p, P(alpha(col, .28)))
        for xb in (-420, W / 2, W + 420):   # chalk lines
            c.drawLine(vx + (xb - vx) * .08, horizon + 140, xb, H + 20, P(alpha(hexc("#fff6e6"), .75), stroke=10))
        for k in range(7):   # dashes moving toward camera (speed hint)
            u = ((k / 7) + T * .35) % 1; yy = horizon + 140 + (H - horizon - 140) * u * u
            c.drawLine(W / 2 - 300 * u * u - 60, yy, W / 2 - 300 * u * u - 20, yy, P(alpha(hexc("#fff6e6"), .25), stroke=4 + 10 * u))
    r = rng(103)
    for i in range(18):   # sea-spray / sand sparkles (fg)
        x = (r.random() * W + 30 * math.sin(T * .7 + i) - cam_x * .6) % W; y = (300 + r.random() * 1400 - T * 22 * (1 + r.random())) % 1700 + 100
        a = .3 + .3 * math.sin(T * 2.1 + i * 1.7)
        c.drawCircle(x, y, 6 + 6 * r.random(), P(alpha(pal["glow"], a * .4), blur=6)); c.drawCircle(x, y, 2.5, P(alpha(hexc("#fffbe8"), a)))

def versus_split(c, T, k=1.0, cols=None, tilt=8, x=W / 2):
    """Diagonal versus divider: tints the two halves, white lightning seam. k 0..1 = how far it has wiped in."""
    if k <= 0: return
    lc = cols or (hexc("#1ea8ff"), hexc("#ff5a3a"))
    dx = math.tan(math.radians(tilt)) * H / 2
    left = skia.Path(); left.moveTo(-10, -10); left.lineTo(x + dx, -10); left.lineTo(x - dx, H + 10); left.lineTo(-10, H + 10); left.close()
    right = skia.Path(); right.moveTo(x + dx, -10); right.lineTo(W + 10, -10); right.lineTo(W + 10, H + 10); right.lineTo(x - dx, H + 10); right.close()
    c.drawPath(left, P(alpha(lc[0], .22 * k))); c.drawPath(right, P(alpha(lc[1], .22 * k)))
    seam = skia.Path(); seam.moveTo(x + dx, -10)
    n = 14
    for i in range(1, n + 1):
        u = i / n; jx = 18 * math.sin(i * 2.7 + T * 12) * (i < n)
        seam.lineTo(lerp(x + dx, x - dx, u) + jx, lerp(-10, H + 10, u * k))
    c.drawPath(seam, P(alpha(hexc("#ffffff"), .5), stroke=26, blur=12)); c.drawPath(seam, P(hexc("#ffffff"), stroke=8))

def start_lights(c, x, y, s, T, lit=0, go=False, a=1.0):
    """Race start gantry: 3 round lights (red as they count) then all green on GO. lit = 0..3."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-230, -80, 460, 160), 40, 40)
        c.drawRRect(rr, P(alpha(skia.ColorBLACK, .5), blur=18))
        c.drawRRect(rr, lin((0, -80), (0, 80), [hexc("#3a3f4a"), hexc("#16181e")])); c.drawRRect(rr, P(hexc("#0c0d10"), stroke=8))
        for i in range(3):
            cx = -140 + i * 140; on = go or i < lit
            col = hexc("#3dff7a") if go else hexc("#ff3b3b")
            if on: c.drawCircle(cx, 0, 90, P(alpha(col, .55), blur=30))
            c.drawCircle(cx, 0, 52, P(col if on else hexc("#2a1e22"))); c.drawCircle(cx, 0, 52, P(hexc("#0c0d10"), stroke=7))
            if on: c.drawCircle(cx - 16, -18, 14, P(alpha(skia.ColorWHITE, .7)))
        c.restore()

def salt_meter(c, x, y, s, T, k, a=1.0, pct=3.5, col=None):
    """Vertical 'SALT' tube meter (no glyph text inside): fills to k (0..1 of full scale) with salty water + crystals; tick marks."""
    if a <= 0: return
    col = col or hexc("#7fd0c0")
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-70, -380, 140, 760), 70, 70)
        c.drawRRect(tube, P(alpha(skia.ColorBLACK, .45), blur=20)); c.drawRRect(tube, P(alpha(hexc("#e8fbff"), .22)))
        lvl = lerp(360, -360, clamp(k))
        c.save(); c.clipRRect(tube, doAntiAlias=True)
        wp = skia.Path(); wp.moveTo(-80, lvl)
        for i in range(1, 9): wp.lineTo(-80 + i * 20, lvl + 6 * math.sin(T * 8 + i))
        wp.lineTo(80, 400); wp.lineTo(-80, 400); wp.close()
        c.drawPath(wp, lin((0, lvl), (0, 380), [shade(col, .3), shade(col, -.35)]))
        r = rng(77)
        for i in range(10):
            by = lvl + 30 + (380 - lvl) * r.random()
            if by < 370: from engine.chars import salt_cube; salt_cube(c, -40 + 80 * r.random(), by, 10 + 6 * r.random(), T * 30 + i * 40)
        c.restore()
        for i in range(9): c.drawLine(70, -320 + i * 80, 100 - 12 * (i % 2), -320 + i * 80, P(hexc("#f4fbff"), stroke=6))
        c.drawRRect(tube, P(alpha(skia.ColorWHITE, .55), stroke=14, blur=5)); c.drawRRect(tube, P(hexc("#10202a"), stroke=9))
        c.drawLine(-40, -300, -40, 260, P(alpha(skia.ColorWHITE, .5), stroke=12))
        c.restore()

def salt_bars(c, x, y, s, T, k_sea=1.0, k_urine=1.0, a=1.0, max_line=0.0, cols=None):
    """Two side-by-side saltiness bars (left = urine, right = seawater), heights k * full; drawn icon labels (drop / wave) under them.
    max_line 0..1 shows a dashed 'kidney max' line at the urine bar's ceiling."""
    if a <= 0: return
    cu, cs = cols or (hexc("#ffd23a"), hexc("#5ad0b8"))
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        base = 300; full = 600
        card = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300, -360, 600, 760), 40, 40)
        c.drawRRect(card, P(alpha(skia.ColorBLACK, .45), blur=24)); c.drawRRect(card, P(alpha(hexc("#10162a"), .82))); c.drawRRect(card, P(alpha(hexc("#ffffff"), .7), stroke=6))
        for j, (bx, kk, col) in enumerate(((-130, k_urine, cu), (130, k_sea, cs))):
            h = full * clamp(kk) * .82; rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 80, base - h, 160, h), 22, 22)
            if h > 2:
                c.drawRRect(rr, lin((0, base - h), (0, base), [shade(col, .3), shade(col, -.35)])); c.drawRRect(rr, P(hexc("#0c0d12"), stroke=7))
                c.drawLine(bx - 50, base - h + 30, bx - 50, base - 20, P(alpha(skia.ColorWHITE, .45), stroke=10))
        if max_line > 0:
            yy = base - full * .82 * k_urine
            for i in range(9):
                x0 = -280 + i * 64
                if (i / 9) < max_line: c.drawLine(x0, yy, x0 + 36, yy, P(hexc("#ff2d3b"), stroke=10))
        from engine.chars import _drop
        _drop(c, -130, base + 52, 24, cu)
        wv = skia.Path(); wv.moveTo(80, base + 52)
        for i in range(1, 7): wv.quadTo(80 + i * 17 - 8, base + 52 + (-18 if i % 2 else 18), 80 + i * 17, base + 52)
        c.drawPath(wv, P(hexc("#0c0d12"), stroke=18)); c.drawPath(wv, P(cs, stroke=10))
        c.restore()

def water_scoreboard(c, x, y, s, T, k_in=1.0, k_out=1.0, a=1.0):
    """IN vs OUT water tally: two glass columns of drops. k_* = fill (OUT goes to 1.35 = more than drank). Labels drawn by the scene."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        card = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-360, -420, 720, 860), 44, 44)
        c.drawRRect(card, P(alpha(skia.ColorBLACK, .5), blur=26)); c.drawRRect(card, lin((0, -420), (0, 440), [hexc("#15324a"), hexc("#0a1424")])); c.drawRRect(card, P(hexc("#e8f6ff"), stroke=7))
        base, full = 330, 480
        for bx, kk, col in ((-160, k_in, hexc("#4fd6ff")), (160, k_out, hexc("#ff7a5a"))):
            tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 95, base - full * 1.4, 190, full * 1.4), 30, 30)
            c.drawRRect(tube, P(alpha(hexc("#e8fbff"), .12)))
            h = full * max(0, kk)
            c.save(); c.clipRRect(tube, doAntiAlias=True)
            wp = skia.Path(); wy = base - h; wp.moveTo(bx - 100, wy)
            for i in range(1, 11): wp.lineTo(bx - 100 + i * 20, wy + 7 * math.sin(T * 9 + i + bx))
            wp.lineTo(bx + 100, base + 10); wp.lineTo(bx - 100, base + 10); wp.close()
            c.drawPath(wp, lin((0, wy), (0, base), [shade(col, .3), shade(col, -.3)]))
            c.restore()
            c.drawRRect(tube, P(hexc("#e8f6ff"), stroke=6))
        yy = base - full    # '1 glass' reference line
        for i in range(10): c.drawLine(-300 + i * 64, yy, -270 + i * 64, yy, P(alpha(hexc("#ffffff"), .8), stroke=6))
        c.restore()

def body_xray(c, x, y, s, T, a=1.0, glow=hexc("#7ff0ff"), kidneys=True):
    """GULP-CAM: side-view head + torso silhouette in X-ray lines (throat, stomach, a kidney, blood vessels). origin = chin; s=1 ≈ 900 px tall.
    Returns key points (in canvas coords) for the drink's path: mouth, throat, stomach, vessel, kidney."""
    pts = dict(mouth=(-40, -120), throat=(10, 120), stomach=(60, 560), vessel=(-140, 520), kidney=(-150, 700))
    if a > 0:
        with layer_alpha(c, a):
            c.save(); c.translate(x, y); c.scale(s, s)
            sil = smooth_path([(-60, -520), (120, -520), (220, -380), (210, -220), (170, -120), (60, -60), (60, 60), (330, 180), (420, 420), (380, 900),
                               (-320, 900), (-360, 420), (-250, 180), (-100, 60), (-110, -40), (-200, -120), (-230, -320), (-170, -470)], tension=.45)
            c.drawPath(sil, P(alpha(hexc("#0c3048"), .8))); c.drawPath(sil, P(alpha(glow, .35), stroke=26, blur=14)); c.drawPath(sil, P(glow, stroke=7))
            for i in range(5):   # ribs
                yy = 260 + i * 80; c.drawPath(smooth_path([(-290, yy), (40, yy + 50), (360, yy)], closed=False), P(alpha(glow, .22), stroke=16))
            c.drawLine(-60, 160, -60, 900, P(alpha(glow, .18), stroke=40))   # spine
            gut = smooth_path([(-40, -120), (0, 0), (20, 200), (30, 420)], closed=False)
            c.drawPath(gut, P(alpha(glow, .5), stroke=54)); c.drawPath(gut, P(hexc("#0c3048"), stroke=38))
            st = smooth_path([(20, 430), (180, 440), (220, 560), (120, 660), (0, 620), (-10, 520)], tension=.5)
            c.drawPath(st, P(alpha(hexc("#ff8fa6"), .35))); c.drawPath(st, P(alpha(glow, .9), stroke=7))
            vp = smooth_path([(-140, 220), (-150, 450), (-150, 650), (-140, 880)], closed=False)
            c.drawPath(vp, P(alpha(hexc("#ff4a6a"), .6), stroke=26)); c.drawPath(vp, P(alpha(hexc("#ffd0d8"), .6), stroke=6))
            if kidneys:
                kp = smooth_path([(-200, 640), (-110, 630), (-90, 700), (-120, 770), (-200, 760), (-230, 700)], tension=.5)
                c.drawPath(kp, P(alpha(hexc("#c8465c"), .7))); c.drawPath(kp, P(glow, stroke=6))
            c.restore()
    return {k: (x + v[0] * s, y + v[1] * s) for k, v in pts.items()}

def finish_tape(c, x0, x1, y, T, broke=0.0, a=1.0):
    """Finish-line tape between two posts; broke 0..1 snaps it in the middle and flutters the halves away."""
    if a <= 0: return
    with layer_alpha(c, a):
        for px in (x0, x1):
            c.drawLine(px, y - 20, px, y + 380, P(hexc("#14121c"), stroke=26)); c.drawLine(px, y - 20, px, y + 380, P(hexc("#f4f4f4"), stroke=14))
        mid = (x0 + x1) / 2; b = ease_out(clamp(broke))
        for side, xa in ((-1, x0), (1, x1)):
            tip = (lerp(mid, xa + side * -60, b), y + 40 * b + 30 * b * math.sin(T * 12 + side))
            pth = smooth_path([(xa, y), (lerp(xa, tip[0], .5), y + 18 * math.sin(T * 6 + side) + 50 * b), tip], closed=False)
            c.drawPath(pth, P(hexc("#14121c"), stroke=30))
            dash = skia.Paint(AntiAlias=True, Color=hexc("#ffffff"), Style=skia.Paint.kStroke_Style, StrokeWidth=20)
            dash.setPathEffect(skia.DashPathEffect.Make([30, 30], T * 0)); c.drawPath(pth, P(hexc("#ff2d3b"), stroke=20)); c.drawPath(pth, dash)

def trophy(c, x, y, s, T, a=1.0, shine=0.0):
    """Gold cup with handles + star sparkle. origin = base centre; s=1 ≈ 300 px tall."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        gold = hexc("#ffc83a"); ln = hexc("#3a2408")
        contact_shadow(c, 0, 6, 220, 30, .35)
        base = skia.Path(); base.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90, -50, 180, 50), 12, 12))
        shaded(c, base, shade(gold, -.2), rim=hexc("#fff3c0"), rim_w=5, gloss=False, outline=ln, ow=6)
        c.drawRect(skia.Rect.MakeXYWH(-22, -110, 44, 62), P(shade(gold, -.1))); c.drawRect(skia.Rect.MakeXYWH(-22, -110, 44, 62), P(ln, stroke=6))
        for sd in (-1, 1):
            c.drawPath(smooth_path([(sd * 100, -270), (sd * 170, -250), (sd * 150, -170), (sd * 70, -150)], closed=False), P(ln, stroke=28))
            c.drawPath(smooth_path([(sd * 100, -270), (sd * 170, -250), (sd * 150, -170), (sd * 70, -150)], closed=False), P(gold, stroke=14))
        cup = skia.Path(); cup.moveTo(-130, -310); cup.lineTo(130, -310); cup.cubicTo(130, -170, 60, -110, 0, -110); cup.cubicTo(-60, -110, -130, -170, -130, -310); cup.close()
        shaded(c, cup, gold, rim=hexc("#fff6d0"), rim_w=10, outline=ln, ow=8)
        if shine > 0:
            k = (T * 1.5) % 1; sx, sy = -60 + 120 * k, -250
            for ang in range(4):
                c.save(); c.translate(sx, sy); c.rotate(ang * 45 + T * 90)
                c.drawLine(0, -40 * shine, 0, 40 * shine, P(alpha(skia.ColorWHITE, .9), stroke=6)); c.restore()
        c.restore()


# ================================================================ EP11 (water journey) props
def ep11_tunnel(c, T, pal, speed=1.0, vp=(540, 900), bend=(0.0, 0.0), n=14, a_glow=1.0, phase=None):
    """EP11 GULP-CAM throat/gut tunnel, looking down the tube. pal: far, wall, near, rib, glow.
    Ribs rush toward the camera (phase = distance travelled; default T*speed); bend shifts the far end (curving tube)."""
    c.drawRect(skia.Rect.MakeWH(W, H), rad(vp, 1500, [pal["glow"], pal["far"], pal["wall"], pal["near"]], [0, .1, .45, 1]))
    ph = (T * speed if phase is None else phase)
    sp = 1.0
    for i in range(n, 0, -1):
        z = i * sp - (ph % sp) + .35
        f = 1 / z
        k = clamp(1 - z / (n * sp))                              # 0 far .. 1 near
        cx = vp[0] + bend[0] * 900 * (1 - f) * .5; cy = vp[1] + bend[1] * 900 * (1 - f) * .5
        cx = lerp(vp[0] + bend[0] * 400, W / 2, clamp(f * 1.3)); cy = lerp(vp[1] + bend[1] * 400, 960, clamp(f * 1.3))
        rx, ry = 760 * f, 1050 * f
        if rx < 12: continue
        o = skia.Rect.MakeXYWH(cx - rx, cy - ry, 2 * rx, 2 * ry)
        sw = 70 * f + 3
        col = mixc(pal["far"], pal["rib"], k ** .7)
        c.drawOval(o, P(alpha(shade(col, -.45), .85), stroke=sw * 1.25, blur=sw * .25))
        c.drawOval(o, P(col, stroke=sw))
        hl = skia.Path(); hl.addArc(o, 200, 140)
        c.drawPath(hl, P(alpha(mixc(pal["rib"], skia.ColorWHITE, .55), .55 * k + .1), stroke=sw * .28, blur=sw * .12))
    # wet folds: long streaks from the far end outward (slow drift)
    for j in range(10):
        ang = j * 2 * math.pi / 10 + .15 * math.sin(T * .7 + j)
        r0, r1 = 120, 1500
        c.drawLine(vp[0] + math.cos(ang) * r0, vp[1] + math.sin(ang) * r0 * 1.35, vp[0] + math.cos(ang) * r1, vp[1] + math.sin(ang) * r1 * 1.35,
                   P(alpha(mixc(pal["rib"], skia.ColorWHITE, .4), .07), stroke=26, blur=10))
    c.drawCircle(*vp, 160, P(alpha(pal["glow"], .55 * a_glow), blur=70))

def ep11_stomach_bg(c, T, pal, slosh=0.0, pool_y=1240, blur=10):
    """EP11 stomach chamber: rounded cavern with wavy rugae folds and a sloshing pool. pal: top, wall, fold, pool, glow."""
    with blurred(c, blur):
        c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 700), 1400, [pal["glow"], pal["wall"], pal["top"]], [0, .45, 1]))
        for i in range(9):
            y0 = 160 + i * 150; pts = []
            for k in range(9):
                x = -80 + k * 155
                pts.append((x, y0 + 46 * math.sin(k * 1.1 + i * .8 + T * .8) + 30 * math.sin(T * .5 + i)))
            p = smooth_path(pts, closed=False)
            c.drawPath(p, P(alpha(shade(pal["fold"], -.4), .6), stroke=44, blur=6))
            c.drawPath(p, P(alpha(pal["fold"], .8), stroke=28))
            c.drawPath(p, P(alpha(mixc(pal["fold"], skia.ColorWHITE, .5), .35), stroke=8))
    pts = [(-60, H + 50)]
    for k in range(13):
        x = -60 + k * 100
        pts.append((x, pool_y + (18 + 40 * slosh) * math.sin(k * .9 + T * 4.5) + 30 * slosh * math.sin(k * .35 - T * 2)))
    pts.append((W + 60, H + 50))
    pool = smooth_path(pts, tension=.4)
    c.drawPath(pool, lin((0, pool_y - 60), (0, H), [alpha(pal["pool"], .92), shade(pal["pool"], -.5)]))
    c.drawPath(smooth_path(pts[1:-1], closed=False), P(alpha(skia.ColorWHITE, .5), stroke=7))

def ep11_vessel_bg(c, T, pal, flow=1.0, n=26, seed=21, blur=7, phase=None):
    """EP11 bloodstream: inside a vessel, plasma glow, walls top/bottom of a diagonal tube, red blood cells streaming
    left -> right in 2 depth layers (far ones blurred). phase = distance (default T*flow)."""
    from engine import chars
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 960), 1300, [pal["glow"], pal["plasma"], pal["dark"]], [0, .45, 1]))
    ph = T * flow if phase is None else phase
    r = rng(seed)
    with blurred(c, blur):
        for i in range(n):
            x = (r.random() * 1600 + ph * 520 * (.6 + .3 * r.random())) % 1600 - 260; y = 260 + r.random() * 1400
            chars.ep11_rbc(c, x, y, 50 + 30 * r.random(), T, rot=r.random() * 3, tilt=.35 + .6 * abs(math.sin(T * 1.3 + i)), a=.75,
                           col=mixc(hexc("#c8203a"), pal["dark"], .35))
    for side, yy in ((-1, 150), (1, H - 150)):
        pts = [(x, yy + side * (30 * math.sin(x / 210 + T * 2) - 60)) for x in range(-100, W + 200, 120)]
        edge = smooth_path(pts, closed=False)
        c.drawPath(edge, P(alpha(pal["wall"], .9), stroke=240))
        c.drawPath(edge, P(alpha(mixc(pal["wall"], skia.ColorWHITE, .45), .5), stroke=24, blur=6))

KST = dict(body=hexc("#8a2f78"), rim=hexc("#ffb3ea"), line=hexc("#2a0626"), mesh=hexc("#ffe59a"), win=hexc("#1a0b2e"),
           art=hexc("#e8283a"), vein=hexc("#5a5cff"), ure=hexc("#ffd84a"))

def ep11_kidney_station(c, x, y, s, T, filt=1.0, back=0.0, out=0.0, glow=0.0, seed=4):
    """EP11 kidney filter station: a big bean (plum) with a glowing mesh window where droplets are sieved.
    filt = droplets raining through the mesh; back 0..1 = most droplets curve back up into the blue 'return' pipe;
    out 0..1 = a thin golden trickle down the exit pipe. Origin = centre, s=1 ≈ 760 px wide."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # pipes behind
    c.drawPath(smooth_path([(-700, -520), (-480, -420), (-330, -250)], closed=False), P(KST["line"], stroke=120))
    c.drawPath(smooth_path([(-700, -520), (-480, -420), (-330, -250)], closed=False), P(KST["art"], stroke=96))
    c.drawPath(smooth_path([(330, -250), (480, -420), (700, -520)], closed=False), P(KST["line"], stroke=120))
    c.drawPath(smooth_path([(330, -250), (480, -420), (700, -520)], closed=False), P(mixc(KST["vein"], KST["art"], .25), stroke=96))
    c.drawPath(smooth_path([(0, 300), (10, 460), (-20, 700)], closed=False), P(KST["line"], stroke=56))
    c.drawPath(smooth_path([(0, 300), (10, 460), (-20, 700)], closed=False), P(shade(KST["ure"], -.35), stroke=38))
    if glow > 0: c.drawCircle(0, 0, 520, P(alpha(KST["rim"], .3 * glow), blur=60))
    bean = smooth_path([(-360, -40), (-300, -250), (-80, -320), (120, -300), (330, -200), (380, 20), (300, 250), (90, 330),
                        (40, 200), (-40, 190), (-120, 320), (-300, 250)], tension=.55)
    shaded(c, bean, KST["body"], light=(-.35, -.55), rim=KST["rim"], rim_w=16, gloss=True, outline=KST["line"], ow=12)
    # mesh window
    win = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-230, -210, 460, 330), 90, 90)
    c.drawRRect(win, P(KST["win"])); c.save(); c.clipRRect(win, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-230, -210, 460, 330), rad((0, -40), 300, [alpha(KST["mesh"], .35), alpha(KST["mesh"], 0)]))
    for gx in range(-220, 240, 44):
        c.drawLine(gx, -210, gx + 30, 130, P(alpha(KST["mesh"], .55), stroke=5))
    for gy in range(-190, 140, 44):
        c.drawLine(-230, gy, 230, gy + 10, P(alpha(KST["mesh"], .55), stroke=5))
    r = rng(seed)
    for i in range(16):
        ph = (T * (.9 + .4 * r.random()) + r.random()) % 1; dx = -190 + 380 * r.random()
        yy = lerp(-230, 150, ph); xx = dx
        if back > 0 and i % 12 != 0:                                  # most curve back up to the right (return pipe)
            q = ease_io(clamp((ph - .45) / .55)) * back
            xx = lerp(dx, 260, q); yy = lerp(yy, -150, q)
        rr = 13 if i % 12 else 9
        col = hexc("#9ff6ff") if i % 12 else KST["ure"]
        c.drawCircle(xx, yy, rr, P(alpha(col, filt * math.sin(math.pi * ph) * .95)))
    c.restore()
    c.drawRRect(win, P(KST["line"], stroke=14)); c.drawRRect(win, P(alpha(KST["rim"], .6), stroke=4))
    if out > 0:                                                        # golden trickle out the bottom pipe
        for i in range(4):
            ph = (T * 1.4 + i / 4) % 1
            c.drawCircle(lerp(5, -18, ph), lerp(320, 690, ph), 10, P(alpha(KST["ure"], out * (1 - ph * .3))))
    c.restore()

def ep11_route_map(c, x, y, s, T, k=0.0, a=1.0):
    """EP11 tour route map (no words): a mini body silhouette with the water route
    mouth(0) -> stomach(1) -> small intestine(2) -> blood(3) -> kidneys(4); k = progress along the stops; current dot pulses."""
    if a <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.saveLayerAlpha(None, int(255 * clamp(a)))
    pan = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120, -190, 240, 380), 36, 36)
    c.drawRRect(pan, P(alpha(hexc("#0a1830"), .82))); c.drawRRect(pan, P(alpha(hexc("#7ff4ff"), .7), stroke=5))
    sil = skia.Path(); sil.addCircle(0, -125, 38)
    sil.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62, -80, 124, 230), 50, 50))
    c.drawPath(sil, P(alpha(hexc("#ff8fa6"), .28))); c.drawPath(sil, P(alpha(hexc("#ffd0da"), .6), stroke=4))
    stops = [(0, -112), (-18, -30), (8, 50), (40, 0), (-26, 20)]
    path = smooth_path([(0, -112), (0, -70), (-18, -30), (-8, 20), (8, 50), (30, 40), (40, 0), (10, 5), (-26, 20)], closed=False)
    c.drawPath(path, P(alpha(skia.ColorWHITE, .3), stroke=7))
    me = skia.PathMeasure(path, False); Lp = me.getLength(); frac = clamp(k / 4)
    dst = skia.Path(); me.getSegment(0, Lp * frac, dst, True)
    c.drawPath(dst, P(hexc("#7ff4ff"), stroke=9))
    for i, (sx, sy) in enumerate(stops):
        on = k >= i - .02
        c.drawCircle(sx, sy, 12, P(hexc("#ffd84a") if on else alpha(skia.ColorWHITE, .4)))
        c.drawCircle(sx, sy, 12, P(hexc("#0a1830"), stroke=3))
    pos = me.getPosTan(Lp * frac)[0] if frac > 0 else skia.Point(0, -112)
    pr = 16 + 6 * math.sin(T * 9)
    c.drawCircle(pos.x(), pos.y(), pr + 10, P(alpha(hexc("#7ff4ff"), .45), blur=8)); c.drawCircle(pos.x(), pos.y(), pr * .8, P(hexc("#e9feff")))
    c.restore(); c.restore()

def ep11_exit_door(c, x, y, s, T, a=1.0, open_=0.0):
    """EP11 tiny exit door at the end of the golden pipe: a lit sign with a running-droplet pictogram and an arrow (no words)."""
    if a <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.saveLayerAlpha(None, int(255 * clamp(a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -170, 220, 340), 24, 24), P(hexc("#3a1a08")))
    door = skia.Rect.MakeXYWH(-90, -150, 180 * (1 - .75 * open_), 300)
    c.drawRect(skia.Rect.MakeXYWH(-90, -150, 180, 300), P(hexc("#ffe9a0")))
    c.drawRect(door, lin((0, -150), (0, 150), [hexc("#d98a2a"), hexc("#8a4a14")])); c.drawRect(door, P(hexc("#2a1204"), stroke=6))
    sg = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120, -290, 240, 100), 18, 18)
    c.drawRRect(sg, P(alpha(hexc("#7dff8a"), .45), blur=18)); c.drawRRect(sg, P(hexc("#18c44a"))); c.drawRRect(sg, P(hexc("#0a3a14"), stroke=6))
    d = skia.Path(); d.moveTo(-60, -275); d.quadTo(-38, -245, -38, -228); d.quadTo(-38, -205, -60, -205); d.quadTo(-82, -205, -82, -228); d.quadTo(-82, -245, -60, -275)
    c.drawPath(d, P(skia.ColorWHITE))
    c.drawLine(-10, -240, 70, -240, P(skia.ColorWHITE, stroke=14)); c.drawLine(70, -240, 45, -262, P(skia.ColorWHITE, stroke=14)); c.drawLine(70, -240, 45, -218, P(skia.ColorWHITE, stroke=14))
    c.restore(); c.restore()

def ep11_sonar_ping(c, x, y, T, t0, col=None, r1=420, dur=.9):
    """EP11 sonar ping rings expanding from a point (sync with the sonar SFX at each tour stop)."""
    col = col or hexc("#7ff4ff")
    for j in range(3):
        k = seg(T, t0 + j * .12, t0 + j * .12 + dur)
        if 0 < k < 1:
            c.drawCircle(x, y, lerp(30, r1, ease_out(k)), P(alpha(col, .8 * (1 - k)), stroke=10 * (1 - k) + 2))

def ep11_curved_arrow(c, pts, t, t0, dur=.4, color=None, sw=16, head=1.0):
    """EP11 curved telestrator arrow (U-turns): path revealed over time with an arrowhead that follows the tip."""
    color = color or hexc("#ff2d3b"); k = ease_out(seg(t, t0, t0 + dur))
    if k <= 0: return
    path = smooth_path(pts, closed=False); me = skia.PathMeasure(path, False); L = me.getLength()
    dst = skia.Path(); me.getSegment(0, L * k, dst, True)
    c.drawPath(dst, P(alpha(skia.ColorBLACK, .35), stroke=sw + 8, blur=3)); c.drawPath(dst, P(color, stroke=sw))
    pos, tan = me.getPosTan(L * k); ang = math.atan2(tan.y(), tan.x()); Lh = sw * 3 * head
    for sgn in (-1, 1):
        c.drawLine(pos.x(), pos.y(), pos.x() - Lh * math.cos(ang + sgn * .5), pos.y() - Lh * math.sin(ang + sgn * .5), P(color, stroke=sw))

# ------------------------------------------------------------------ EP12 props (savanna night game show)
def ep12_savanna_bg(c, T, pal, cam_x=0.0, blur=10, horizon=1150, spots=1.0, mounds=True):
    """Savanna night stage: indigo sky + stars + moon, acacia silhouettes, distant termite mounds (blurred bg/mid), ochre grass ground,
    sweeping magenta/gold stage spotlights (spots 0..1)."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .55, 1]))
    r = rng(1201)
    for i in range(70):   # stars (twinkle)
        sx_, sy_ = (r.random() * 1400 - cam_x * .03) % W, r.random() * (horizon - 300)
        c.drawCircle(sx_, sy_, 1.5 + 2 * r.random(), P(alpha(skia.ColorWHITE, .25 + .5 * abs(math.sin(T * (1 + r.random()) + i)))))
    mx, my = pal.get("moon", (800, 470))
    c.drawCircle(mx - cam_x * .04, my, 300, rad((mx - cam_x * .04, my), 300, [alpha(pal["glow"], .35), alpha(pal["glow"], 0)]))
    c.drawCircle(mx - cam_x * .04, my, 70, P(alpha(hexc("#fff4d6"), .95), blur=3))
    with blurred(c, blur):
        r = rng(1203)
        for i in range(5):   # acacias (flat-topped)
            x = r.random() * 1500 - 250 - cam_x * .12; hh = 260 + 160 * r.random(); yb = horizon + 10
            c.drawPath(smooth_path([(x, yb), (x + 10, yb - hh * .6), (x - 30, yb - hh)], closed=False), P(pal["far"], stroke=16))
            c.drawPath(smooth_path([(x + 10, yb - hh * .6), (x + 60, yb - hh)], closed=False), P(pal["far"], stroke=12))
            c.drawOval(skia.Rect.MakeXYWH(x - 190, yb - hh - 60, 380, 90), P(pal["far"]))
        if mounds:
            for i in range(4):   # distant mounds
                x = 80 + i * 300 + 60 * r.random() - cam_x * .25; hh = 160 + 160 * r.random()
                c.drawPath(smooth_path([(x - 90, horizon + 30), (x - 40, horizon - hh * .6), (x, horizon - hh), (x + 30, horizon - hh * .7), (x + 90, horizon + 30)]),
                           P(shade(pal["mound"], -.45)))
        c.drawRect(skia.Rect.MakeLTRB(-50, horizon, W + 50, H + 50), lin((0, horizon), (0, H), [pal["ground"], shade(pal["ground"], -.6)]))
        for i in range(60):   # grass tufts
            x = (r.random() * 1700 - 300 - cam_x * .4); yy = horizon + 20 + 700 * r.random(); hgt = 40 + 120 * r.random(); sway = 10 * math.sin(T * 1.3 + i)
            c.drawPath(smooth_path([(x, yy), (x + sway * .5, yy - hgt * .5), (x + sway, yy - hgt)], closed=False), P(alpha(pal["grass"], .8), stroke=5 + 4 * r.random()))
    if spots > 0:   # stage spotlights from the top corners
        for k, (ox, col) in enumerate(((-60, pal["spot1"]), (W + 60, pal["spot2"]))):
            ang = math.radians(90 + (1 - 2 * k) * (22 + 14 * math.sin(T * .9 + k * 2)))
            ex_, ey_ = ox + math.cos(ang) * 2300, -80 + math.sin(ang) * 2300
            beam = skia.Path(); beam.moveTo(ox, -80)
            nx, ny = -math.sin(ang), math.cos(ang)
            beam.lineTo(ex_ + nx * 360, ey_ + ny * 360); beam.lineTo(ex_ - nx * 360, ey_ - ny * 360); beam.close()
            c.drawPath(beam, lin((ox, -80), (ex_, ey_), [alpha(col, .30 * spots), alpha(col, 0)]))
    r = rng(1205)
    for i in range(24):   # fireflies / dust (fg particles)
        x = (r.random() * W + 26 * math.sin(T * .7 + i) - cam_x * .6) % W; y = (300 + r.random() * 1300 - T * 18 * (1 + r.random())) % 1500 + 200
        a = .3 + .35 * math.sin(T * 2.7 + i * 1.1)
        c.drawCircle(x, y, 9, P(alpha(pal["glow"], a * .4), blur=7)); c.drawCircle(x, y, 2.8, P(alpha(hexc("#fff3c4"), a)))

def ep12_mound(c, x, y, s, T, col=None, hole=0.0, ants=0, seed=0, angry=0.0, crumbs=0.0):
    """Termite/ant mound (cathedral spires), anchor = ground centre, s=1 ~ 520 px tall. hole 0..1 = the opening torn in its side
    (at local (60,-170)); ants: workers milling around the hole; angry: soldiers rush out."""
    col = col or hexc("#d9762a")
    c.save(); c.translate(x, y); c.scale(s, s)
    contact_shadow(c, 0, 4, 460, 50, .45)
    body = smooth_path([(-230, 0), (-200, -120), (-150, -260), (-110, -330), (-70, -470), (-30, -520), (0, -440), (40, -400), (70, -480), (100, -420),
                        (130, -280), (180, -170), (230, 0)], tension=.5)
    shaded(c, body, col, light=(-.4, -.7), rim=hexc("#ffd08a"), rim_w=16, outline=hexc("#2a1208"), ow=8)
    r = rng(1250 + seed)
    for i in range(70):   # clay pellets texture
        px_, py_ = -190 + 380 * r.random(), -480 * r.random()
        if body.contains(px_, py_): c.drawCircle(px_, py_, 4 + 6 * r.random(), P(alpha(shade(col, -.3 if i % 3 else .25), .45)))
    for i in range(6):    # vertical ridges
        xx = -150 + i * 60; c.drawPath(smooth_path([(xx, -10), (xx + 10, -150), (xx * .5, -300 - 30 * (i % 2))], closed=False), P(alpha(shade(col, -.35), .5), stroke=7))
    if hole > 0:
        hx, hy = 60, -170
        c.drawOval(skia.Rect.MakeXYWH(hx - 80 * hole, hy - 60 * hole, 160 * hole, 120 * hole), P(hexc("#2a1208")))
        c.drawOval(skia.Rect.MakeXYWH(hx - 64 * hole, hy - 46 * hole, 128 * hole, 92 * hole), rad((hx, hy), 70 * hole, [hexc("#120604"), hexc("#3a1a0c")]))
        for i in range(8):   # broken rim chunks
            a = i / 8 * 2 * math.pi; c.drawCircle(hx + math.cos(a) * 82 * hole, hy + math.sin(a) * 62 * hole, 14 * hole, P(shade(col, .15)))
    for i in range(ants):
        a = (T * (.35 + .1 * (i % 3)) + i / max(ants, 1)) % 1 * 2 * math.pi
        ax, ay = 60 + math.cos(a) * (120 + 20 * (i % 2)), -170 + math.sin(a) * 90
        ep12_ant_ref(c, ax, ay, .32, T, rot=math.degrees(a) + 90, walk=1, angry=angry, seed=i)
    for i in range(int(14 * crumbs)):  # crumbs flying from the hole
        u = (T * 1.7 + i * .13) % 1; a = -1.2 + 2.4 * ((i * .37) % 1)
        c.drawCircle(60 + math.cos(a) * 260 * u, -170 + math.sin(a) * 200 * u + 380 * u * u, 8 * (1 - u) + 3, P(shade(col, .1)))
    c.restore()

def ep12_ant_ref(c, *a, **k):
    from engine import chars
    chars.ep12_ant(c, *a, **k)

def ep12_scoreboard(c, x, y, s, T, value, t_change=-9.0, a=1.0, label_ant=True, gold=False):
    """Game-show split-flap marquee scoreboard (5 digits + comma), gold frame with chasing bulbs. Anchor = centre.
    Digits that changed flip (upper flap falls) for 0.12 s after t_change."""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    with layer_alpha(c, a):
        w, h = 760, 300
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 20, w, h), 40, 40, P(alpha(skia.ColorBLACK, .5), blur=18))
        frame = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(frame, 40, 40, lin((0, -h / 2), (0, h / 2), [hexc("#ffd86a"), hexc("#c8861e"), hexc("#7a4a10")]))
        c.drawRoundRect(frame, 40, 40, P(hexc("#2a1606"), stroke=8))
        inner = skia.Rect.MakeXYWH(-w / 2 + 34, -h / 2 + 34, w - 68, h - 68)
        c.drawRoundRect(inner, 24, 24, P(hexc("#160c24")))
        # chasing bulbs around the frame
        nb = 26; per = 2 * (w + h) - 40
        for i in range(nb):
            d = i / nb * per; bx, by = _ep12_perim(d, w - 20, h - 20)
            on = ((i + int(T * 10)) % 3 == 0) or gold
            c.drawCircle(bx, by, 10, P(hexc("#fff3b0") if on else hexc("#8a6a2a")))
            if on: c.drawCircle(bx, by, 20, P(alpha(hexc("#ffe27a"), .5), blur=9))
        # digits
        v = int(max(0, min(99999, value)))
        s5 = f"{v:05d}"; cw, ch_ = 104, 170; gap = 10; x0 = -(5 * cw + 4 * gap + 26) / 2 + (40 if label_ant else 0)
        k = seg(T, t_change, t_change + .12)
        prev = f"{max(0, v - 1):05d}"
        xx = x0
        for i, dch in enumerate(s5):
            r_ = skia.Rect.MakeXYWH(xx, -ch_ / 2, cw, ch_)
            c.drawRoundRect(r_, 12, 12, lin((0, -ch_ / 2), (0, ch_ / 2), [hexc("#3a2c4a"), hexc("#241a30"), hexc("#1a1224")], [0, .5, 1]))
            lead = i < 5 - len(str(v)) and v < 10000
            col = alpha(hexc("#ffd83a") if gold else hexc("#ffffff"), .28 if lead else 1)
            text(c, dch, xx + cw / 2, ch_ * .33, 150, fill=col, stroke=None, shadow=False)
            c.drawLine(xx + 4, 0, xx + cw - 4, 0, P(hexc("#0a0612"), stroke=5))
            if k < 1 and prev[i] != dch:   # falling upper flap
                fh = (1 - 2 * k) * ch_ / 2
                if fh > 0: c.drawRect(skia.Rect.MakeXYWH(xx, -fh, cw, fh), P(hexc("#3a2c4a")))
                else: c.drawRect(skia.Rect.MakeXYWH(xx, 0, cw, -fh), P(hexc("#2a2036")))
            xx += cw + gap
            if i == 1:   # thousands comma
                c.drawCircle(xx + 4, ch_ / 2 - 26, 8, P(alpha(hexc("#ffffff"), .9))); c.drawLine(xx + 8, ch_ / 2 - 24, xx, ch_ / 2 - 6, P(alpha(hexc("#ffffff"), .9), stroke=7))
                xx += 26
        if label_ant:
            from engine import chars
            chars.ep12_ant(c, x0 - 56, 4, .62, T, rot=-90, walk=.3, seed=7)
    c.restore()

def _ep12_perim(d, w, h):
    """Point at distance d along a w x h rectangle perimeter (centred)."""
    d %= 2 * (w + h)
    if d < w: return -w / 2 + d, -h / 2
    d -= w
    if d < h: return w / 2, -h / 2 + d
    d -= h
    if d < w: return w / 2 - d, h / 2
    return -w / 2, h / 2 - (d - w)

def ep12_flick_meter(c, x, y, R, T, value, vmax=150, a=1.0, label="150"):
    """Game-show 'applause meter' style arc of bulbs + needle showing flicks per minute; value 0..vmax."""
    if a <= 0.01: return
    with layer_alpha(c, a):
        c.drawCircle(x, y, R + 26, P(alpha(skia.ColorBLACK, .45), blur=16))
        c.drawArc(skia.Rect.MakeXYWH(x - R - 20, y - R - 20, 2 * R + 40, 2 * R + 40), 180, 180, True, lin((x, y - R), (x, y), [hexc("#3a2456"), hexc("#1c1030")]))
        c.drawArc(skia.Rect.MakeXYWH(x - R - 20, y - R - 20, 2 * R + 40, 2 * R + 40), 180, 180, True, P(hexc("#ffd86a"), stroke=10))
        n = 15; k = clamp(value / vmax)
        for i in range(n):
            u = i / (n - 1); ang = math.pi * (1 + u)
            bx, by = x + math.cos(ang) * R * .82, y + math.sin(ang) * R * .82
            on = u <= k + 1e-6
            colr = mixc(hexc("#5aff7a"), hexc("#ff3b5a"), u)
            c.drawCircle(bx, by, R * .07, P(colr if on else alpha(colr, .22)))
            if on: c.drawCircle(bx, by, R * .13, P(alpha(colr, .45), blur=8))
        ang = math.pi * (1 + k) + .03 * math.sin(T * 40) * (k > .9)
        c.drawLine(x, y, x + math.cos(ang) * R * .66, y + math.sin(ang) * R * .66, P(hexc("#14121c"), stroke=16))
        c.drawLine(x, y, x + math.cos(ang) * R * .66, y + math.sin(ang) * R * .66, P(hexc("#ffffff"), stroke=8))
        c.drawCircle(x, y, 22, P(hexc("#ffd86a"))); c.drawCircle(x, y, 22, P(hexc("#14121c"), stroke=6))
        text(c, f"{int(round(value))}", x, y + 110, 120, fill=hexc("#ffd83a"), name="Bangers-Regular.ttf")
        text(c, "/ MIN", x, y + 175, 52, fill=skia.ColorWHITE)

def ep12_clock(c, x, y, R, T, frac, a=1.0, label="1:00", hot=0.0):
    """Game-show countdown clock: bulb ring draining clockwise as frac goes 0->1, label in the middle. hot: red pulse."""
    if a <= 0.01: return
    with layer_alpha(c, a):
        c.drawCircle(x + 8, y + 14, R + 22, P(alpha(skia.ColorBLACK, .5), blur=14))
        c.drawCircle(x, y, R + 18, lin((x, y - R), (x, y + R), [hexc("#ffd86a"), hexc("#a8661a")])); c.drawCircle(x, y, R + 18, P(hexc("#2a1606"), stroke=7))
        c.drawCircle(x, y, R, P(mixc(hexc("#160c24"), hexc("#5a0a1a"), hot * (.5 + .5 * math.sin(T * 18)))))
        n = 24
        for i in range(n):
            u = i / n; ang = math.radians(-90 + 360 * u); on = u >= frac
            c.drawCircle(x + math.cos(ang) * R * .84, y + math.sin(ang) * R * .84, R * .065, P(hexc("#7affc8") if on else alpha(hexc("#7affc8"), .15)))
        text(c, label, x, y + R * .2, R * .62, fill=hexc("#ffffff"))

def ep12_tape(c, x0, y0, x1, y1, k, T, a=1.0, cm=60):
    """Yellow measuring tape unrolled from (x0,y0) toward (x1,y1) by k (0..1); ticks every 5 cm, numbers every 10 cm (no letters)."""
    if k <= 0 or a <= 0: return
    L = math.hypot(x1 - x0, y1 - y0) * k; ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    full = math.hypot(x1 - x0, y1 - y0)
    with layer_alpha(c, a):
        c.save(); c.translate(x0, y0); c.rotate(ang)
        c.drawRoundRect(skia.Rect.MakeXYWH(-6, -40 + 8, L + 12, 80), 8, 8, P(alpha(skia.ColorBLACK, .35), blur=8))
        c.drawRect(skia.Rect.MakeXYWH(0, -40, L, 80), lin((0, -40), (0, 40), [hexc("#ffe25a"), hexc("#f2b81e")]))
        c.drawRect(skia.Rect.MakeXYWH(0, -40, L, 80), P(hexc("#5a3a06"), stroke=5))
        for cmk in range(0, cm + 1, 5):
            px = full * cmk / cm
            if px > L: break
            c.drawLine(px, -40, px, -40 + (34 if cmk % 10 == 0 else 18), P(hexc("#2a1a06"), stroke=5))
            if cmk % 10 == 0 and 0 < cmk < cm: text(c, str(cmk), px, 30, 36, fill=hexc("#2a1a06"), stroke=None, shadow=False)
        # tape case at the far end
        c.drawRoundRect(skia.Rect.MakeXYWH(L - 10, -70, 120, 140), 30, 30, lin((L, -70), (L, 70), [hexc("#ff5a4a"), hexc("#b81e2a")]))
        c.drawRoundRect(skia.Rect.MakeXYWH(L - 10, -70, 120, 140), 30, 30, P(hexc("#2a0a0a"), stroke=6))
        c.drawCircle(L + 50, 0, 26, P(hexc("#e0e0e8"))); c.drawCircle(L + 50, 0, 26, P(hexc("#2a0a0a"), stroke=5))
        c.restore()

def ep12_stomach(c, x, y, s, T, squeeze=0.0, fill=1.0, seed=0, grit=True):
    """GULP-CAM: muscular stomach (thick pink wall, folds) churning ants + grit. squeeze 0..1 rhythmic crush; s=1 ~ 560 px wide."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sq = squeeze * (.5 + .5 * math.sin(T * 9))
    sx_, sy_ = 1 + .08 * sq, 1 - .14 * sq
    c.scale(sx_, sy_)
    outer = smooth_path([(-270, -40), (-200, -190), (-20, -230), (170, -170), (280, -20), (230, 150), (40, 210), (-170, 170), (-280, 60)], tension=.55)
    inner = smooth_path([(-200, -30), (-150, -130), (-20, -160), (130, -120), (205, -15), (165, 105), (30, 145), (-130, 115), (-205, 40)], tension=.55)
    c.drawPath(outer, P(alpha(hexc("#ff6aa0"), .25), blur=30))
    shaded(c, outer, hexc("#d8466e"), light=(-.3, -.7), rim=hexc("#ffb0c8"), rim_w=14, outline=hexc("#3a0a1a"), ow=8)
    for i in range(10):   # muscle fibre stripes in the wall
        a = i / 10 * 2 * math.pi + T * .3
        c.drawLine(math.cos(a) * 200, math.sin(a) * 140, math.cos(a) * 268, math.sin(a) * 196, P(alpha(hexc("#8a1a3a"), .6), stroke=10))
    c.drawPath(inner, rad((0, 0), 240, [hexc("#5a1028"), hexc("#2a0612")]))
    c.drawPath(inner, P(hexc("#ff8ab0"), stroke=6))
    for i in range(5):   # rugae folds
        yy = -90 + i * 45; c.drawPath(smooth_path([(-170, yy), (-60, yy - 14 + 8 * math.sin(T * 6 + i)), (60, yy + 10), (170, yy - 6)], closed=False), P(alpha(hexc("#ff8ab0"), .35), stroke=6))
    c.save(); c.clipPath(inner, doAntiAlias=True)
    r = rng(1270 + seed)
    for i in range(int(22 * fill)):   # churning ants
        a = T * (1.5 + r.random()) * (1 if i % 2 else -1) + r.random() * 6.3; rr = 40 + 110 * r.random()
        from engine import chars
        chars.ep12_ant(c, math.cos(a) * rr * 1.2, math.sin(a) * rr * .7, .28 + .1 * r.random(), T, rot=math.degrees(a) * 1.5, stuck=.6, seed=i)
    if grit:
        for i in range(18):
            a = -T * 2.2 + r.random() * 6.3; rr = 30 + 130 * r.random()
            c.drawCircle(math.cos(a) * rr * 1.2, math.sin(a) * rr * .7, 6 + 6 * r.random(), P(hexc("#c8b89a")))
    c.restore()
    c.restore()

def ep12_confetti(c, T, t0, n=70, seed=0, a=1.0):
    """Game-show confetti burst from the top after t0 (falls and flutters)."""
    if T < t0: return
    u = T - t0; r = rng(1290 + seed)
    cols = [hexc("#ffd83a"), hexc("#ff4fa8"), hexc("#4fe3ff"), hexc("#7aff6a"), hexc("#ffffff")]
    for i in range(n):
        x = r.random() * W + 60 * math.sin(u * 3 + i); y = -60 - 400 * r.random() + u * (500 + 300 * r.random())
        if y > H: continue
        c.save(); c.translate(x, y); c.rotate(u * 400 * (r.random() - .5) + i * 30); c.scale(1, abs(math.sin(u * 8 + i)) + .2)
        c.drawRect(skia.Rect.MakeXYWH(-10, -6, 20, 12), P(alpha(cols[i % 5], a)))
        c.restore()

def ep12_check(c, x, y, s, k, col=None):
    """Drawn tick mark (Lilita has no ✔), k 0..1 draws it on."""
    if k <= 0: return
    p = smooth_path([(-60, 0), (-20, 44), (70, -60)], closed=False, tension=.1)
    me = skia.PathMeasure(p, False); dst = skia.Path(); me.getSegment(0, me.getLength() * k, dst, True)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(dst, P(hexc("#14121c"), stroke=40)); c.drawPath(dst, P(col or hexc("#5aff7a"), stroke=24))
    c.restore()


# ---------------------------------------------------------------- EP13 (wrong pipe): throat railway junction

def _ep13_st(p, w):
    """EP13: turn a gradient paint into a stroke paint."""
    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); return p
EP13_G = dict(hinge=(236, 930), flap_len=255, flap_up=-10.0, flap_down=92.0,
              hall_x=540, hall_w=600, fork_y=900, air=[(350, 880), (340, 1350), (300, 2100)],
              food=[(695, 880), (722, 1350), (770, 2100)], air_w=240, food_w=250)

def _ep13_tube(c, pts, w, dark, mid, light, wall):
    path = smooth_path(pts, closed=False)
    c.drawPath(path, P(wall, stroke=w + 70, cap=skia.Paint.kButt_Cap, blur=8))
    xs = [p[0] for p in pts]; cx = sum(xs) / len(xs)
    p = lin((cx - w / 2 - 40, 0), (cx + w / 2 + 40, 0), [dark, mid, light, mid, dark], [0, .25, .5, .75, 1])
    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kButt_Cap)
    c.drawPath(path, p)
    return path

def ep13_throat_bg(c, T, pal, blur=10, drift=0.0):
    """Far layer: dark fleshy cavity with blurred tissue lobes (parallax via drift)."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    with blurred(c, blur):
        r = rng(131)
        for i in range(14):
            x, y, rr = r.uniform(-100, W + 100), r.uniform(-100, H + 100), r.uniform(120, 300)
            y = (y + drift * (0.4 + i % 3 * .2)) % (H + 400) - 200
            c.drawCircle(x + 20 * math.sin(T * .5 + i), y, rr, P(alpha(pal["glow"] if i % 4 == 0 else pal["far"], .35)))

def ep13_junction(c, T, pal, flap_k=0.0, air_glow=1.0, food_glow=1.0, alarm=0.0, rails=True, breathe=1.0):
    """Mid layer: the throat as a railway junction (side cut-away, face to the left).
    One hallway (pharynx) forks into AIR (windpipe, front/left, ringed) and FOOD (food pipe, back/right).
    flap_k 0 = epiglottis up (airway open), 1 = down (covering AIR). The rail switch follows the flap."""
    G = EP13_G; wall = pal["wall"]
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(wall, .55)))
    dark, mid, light = pal["lum0"], pal["lum1"], pal["lum2"]
    _ep13_tube(c, [(G["hall_x"], -100), (G["hall_x"] + 6, 400), (G["hall_x"], 980)], G["hall_w"], dark, mid, light, wall)
    am = mixc(mid, hexc("#ff3046"), .55 * alarm)
    _ep13_tube(c, G["air"], G["air_w"], dark, am, mixc(light, hexc("#ff8090"), .4 * alarm), wall)
    _ep13_tube(c, G["food"], G["food_w"], dark, mid, light, wall)
    # trachea rings (AIR) + food-pipe folds
    for i in range(11):
        y = 1040 + i * 82; t = (y - 880) / 1220; x = lerp(348, 300, t * t)
        c.drawArc(skia.Rect.MakeXYWH(x - 112, y - 26, 224, 52), 10, 160, False, P(alpha(pal["ring"], .55), stroke=12))
    for k in (-1, 0, 1):
        pts = [(722 + k * 60 + 10 * math.sin(i * .9 + T * 1.5 + k), 980 + i * 120) for i in range(10)]
        c.drawPath(smooth_path(pts, closed=False), P(alpha(pal["lum0"], .35), stroke=10))
    # septum between the tunnels: rounded wall tip with rim light
    sep = smooth_path([(470, 1400), (478, 1060), (500, 975), (528, 948), (556, 975), (575, 1060), (585, 1400)])
    shaded(c, sep, wall, light=(-.2, -.8), rim=pal["rim"], rim_w=8, gloss=False)
    # breathing glow from the AIR tunnel (pauses during a swallow)
    if air_glow > 0:
        c.drawCircle(340, 1150, 220 * (1 + .06 * math.sin(T * 2.2)) * breathe, P(alpha(hexc("#7fe8ff"), .10 * air_glow * breathe), blur=60))
    if rails: ep13_rails(c, T, pal, flap_k)

def ep13_rails(c, T, pal, flap_k):
    G = EP13_G; brass, dim = pal["rail"], shade(pal["rail"], -.55)
    def railpair(pts, col, w=9):
        path = smooth_path(pts, closed=False); me = skia.PathMeasure(path, False); L = me.getLength(); d = 0
        while d < L:  # sleepers
            pos, tan = me.getPosTan(d)
            if True:
                nx, ny = -tan.y(), tan.x()
                c.drawLine(pos.x() - nx * 46, pos.y() - ny * 46, pos.x() + nx * 46, pos.y() + ny * 46, P(alpha(hexc("#3a1a1a"), .75), stroke=12))
            d += 44
        for off in (-28, 28):
            q = []
            for i in range(0, 41):
                pos, tan = me.getPosTan(L * i / 40)
                if True: q.append((pos.x() - tan.y() * off, pos.y() + tan.x() * off))
            c.drawPath(smooth_path(q, closed=False), P(alpha(skia.ColorBLACK, .4), stroke=w + 6, blur=2))
            c.drawPath(smooth_path(q, closed=False), P(col, stroke=w))
    hall = [(540, -80), (541, 400), (540, 780)]
    air = [(540, 780), (470, 860), (380, 960)] + [p for p in G["air"][1:]]
    food = [(540, 780), (610, 860), (690, 960)] + [p for p in G["food"][1:]]
    on_f = mixc(dim, brass, flap_k); on_a = mixc(brass, dim, flap_k)
    railpair(air, on_a); railpair(food, on_f); railpair(hall, brass)
    # switch blades at the fork
    for off in (-28, 28):
        ang = lerp(-14, 14, flap_k)
        x0, y0 = 540 + off, 770
        L = 90; xe, ye = x0 + L * math.sin(math.radians(ang)), y0 + L * math.cos(math.radians(ang))
        c.drawLine(x0, y0, xe, ye, P(hexc("#fff0b0"), stroke=10))
    c.drawCircle(540, 770, 14, rad((536, 766), 16, [hexc("#fff2b0"), hexc("#b07a1a")]))

def ep13_signal(c, x, y, s, T, label, lamp="go", a=1.0, blink=0.0, sway=0.0):
    """Brass railway signal: post + round lamp (go = green, stop = red, off) + name plate (FOOD / AIR)."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(sway); c.scale(s, s)
        brass = lambda: lin((-80, 0), (80, 0), [hexc("#7a4a0a"), hexc("#ffe08a"), hexc("#a8701a")])
        c.drawRect(skia.Rect.MakeLTRB(-12, -40, 12, 260), brass())
        contact_shadow(c, 0, 262, 120, 22, .3)
        on = not (blink > 0 and (T * blink) % 1 > .5)
        col = {"go": hexc("#5aff8a"), "stop": hexc("#ff3b4b"), "off": hexc("#4a3a40")}[lamp if on else "off"]
        c.drawCircle(0, -100, 74, P(hexc("#2a1a10"))); p2 = brass(); p2.setStyle(skia.Paint.kStroke_Style); p2.setStrokeWidth(10); c.drawCircle(0, -100, 74, p2)
        if lamp != "off" and on: c.drawCircle(0, -100, 120, P(alpha(col, .45), blur=34))
        c.drawCircle(0, -100, 52, rad((-14, -116), 60, [mixc(col, skia.ColorWHITE, .6), col, shade(col, -.5)]))
        c.drawOval(skia.Rect.MakeXYWH(-26, -136, 26, 16), P(alpha(skia.ColorWHITE, .6), blur=3))
        wpl = measure(label, 64) + 46
        c.drawRoundRect(skia.Rect.MakeXYWH(-wpl / 2, 30, wpl, 86), 14, 14, lin((0, 30), (0, 116), [hexc("#ffe38a"), hexc("#c08a22")]))
        c.drawRoundRect(skia.Rect.MakeXYWH(-wpl / 2, 30, wpl, 86), 14, 14, P(hexc("#3a2408"), stroke=6))
        text(c, label, 0, 96, 64, fill=hexc("#3a1a08"), stroke=None, shadow=False)
        c.restore()

def ep13_bell(c, x, y, s, T, ring=0.0):
    """Brass alarm bell on a bracket, swinging + ring lines when ring > 0."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeLTRB(-70, -20, 70, -6), P(hexc("#5a3a10")))
    c.rotate(28 * ring * math.sin(T * 30))
    bell = smooth_path([(-14, -6), (-40, 30), (-52, 100), (-78, 130), (78, 130), (52, 100), (40, 30), (14, -6)])
    shaded(c, bell, hexc("#e8b440"), light=(-.5, -.5), rim=hexc("#fff4c0"), rim_w=8, outline=hexc("#4a2a06"), ow=6)
    c.drawCircle(0, 142, 16, P(hexc("#6a4210")))
    c.restore()
    if ring > 0:
        for k in (-1, 1):
            for j in range(3):
                r0 = 110 + 34 * j + 10 * math.sin(T * 20 + j)
                c.drawArc(skia.Rect.MakeXYWH(x - r0 * s, y + (70 - r0) * s, 2 * r0 * s, 2 * r0 * s), (-30 if k > 0 else 150), 60, False,
                          P(alpha(hexc("#ffe08a"), ring * (.9 - .25 * j)), stroke=9 * s))

def ep13_head_map(c, x, y, s, T, pal, laugh=0.0, flow=1.0, a=1.0, fork_ring=None):
    """A friendly generic head in profile (facing left) with the throat cut-away: nose air + mouth food share one hallway,
    then fork into AIR (front) and FOOD (back). laugh shakes the head, closes the eyes and opens the mouth."""
    if a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y + laugh * 10 * math.sin(T * 26)); c.rotate(-6 * laugh + laugh * 3 * math.sin(T * 26)); c.scale(s, s)
        skin, line = pal["skin"], hexc("#2a0c24")
        head = smooth_path([(-40, -330), (110, -300), (200, -170), (210, 0), (170, 120), (120, 170), (110, 420), (-90, 420), (-100, 240),
                            (-150, 210), (-150, 170), (-185, 150) if laugh < .3 else (-205, 175), (-175, 110), (-200, 70), (-230, 30),
                            (-200, 0), (-190, -60), (-170, -220)])
        shaded(c, head, skin, light=(-.4, -.6), rim=pal["rim"], rim_w=12, outline=line, ow=8)
        # cut-away throat
        c.drawCircle(95, -10, 46, P(shade(skin, -.12))); c.drawCircle(95, -10, 46, P(line, stroke=6))   # ear
        c.save(); c.clipPath(head, doAntiAlias=True)
        tube = P(pal["lum2"], stroke=44, cap=skia.Paint.kRound_Cap); out = P(pal["lum0"], stroke=60, cap=skia.Paint.kRound_Cap)
        nose = smooth_path([(-180, 30), (-80, 10), (10, 60), (40, 150)], closed=False)
        mouth = smooth_path([(-120, 150), (-60, 160), (20, 150), (40, 170)], closed=False)
        hall = smooth_path([(40, 150), (44, 250)], closed=False)
        airp = smooth_path([(44, 250), (10, 330), (0, 430)], closed=False)
        foodp = smooth_path([(44, 250), (80, 330), (86, 430)], closed=False)
        for pth in (nose, mouth, hall, airp, foodp): c.drawPath(pth, out)
        for pth in (nose, mouth, hall, airp, foodp): c.drawPath(pth, tube)
        # flow dots: air (cyan) via nose, food (gold) via mouth, both through the hallway
        for pth, col, ph, nxt in ((nose, hexc("#7fe8ff"), 0, airp), (mouth, hexc("#ffc24a"), .5, foodp)):
            for i in range(4):
                u = (T * .7 * flow + i / 4 + ph) % 1
                full = [pth, hall, nxt]
                seg_i = min(2, int(u * 3)); uu = u * 3 - seg_i
                me = skia.PathMeasure(full[seg_i], False); pos, _ = me.getPosTan(me.getLength() * uu)
                if True: c.drawCircle(pos.x(), pos.y(), 14, P(col)); c.drawCircle(pos.x(), pos.y(), 22, P(alpha(col, .4), blur=8))
        c.restore()
        # eye + brow + smile
        if laugh > .3:
            c.drawPath(smooth_path([(-120, -95), (-100, -112), (-80, -95)], closed=False), P(line, stroke=9))
            m = skia.Path(); m.moveTo(-200, 120); m.cubicTo(-190, 200, -130, 200, -120, 140); m.close()
            c.drawPath(m, P(hexc("#5a0c24"))); c.drawPath(m, P(line, stroke=6))
        else:
            eye(c, -100, -100, 24, T, look=(-.6, 0), blink_seed=3, iris=hexc("#3a2010"))
            c.drawPath(smooth_path([(-180, 140), (-160, 150), (-140, 142)], closed=False), P(line, stroke=7))
        c.drawOval(skia.Rect.MakeXYWH(-150, -40, 50, 24), P(alpha(hexc("#ff4f7f"), .4), blur=6))
        # hair swoop
        hair = smooth_path([(-60, -340), (120, -320), (215, -180), (200, -60), (150, -150), (60, -250), (-120, -250), (-180, -230), (-150, -310)])
        shaded(c, hair, pal["hair"], light=(-.3, -.7), rim=shade(pal["hair"], .5), rim_w=8, outline=line, ow=6)
        c.restore()

def ep13_tally(c, x, y, s, T, t0, txt="500+", sub="A DAY", a=1.0):
    """Brass station board: a big number slam + small label."""
    k = pop(T, t0, .3)
    if k <= 0 or a <= 0: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s * k, s * k)
        r = skia.Rect.MakeXYWH(-300, -150, 600, 300)
        c.drawRoundRect(r, 40, 40, P(alpha(hexc("#ffd36a"), .35), blur=30))
        c.drawRoundRect(r, 40, 40, lin((0, -150), (0, 150), [hexc("#4a1430"), hexc("#2a0a1c")]))
        c.drawRoundRect(r, 40, 40, _ep13_st(lin((0, -150), (0, 150), [hexc("#ffe8a0"), hexc("#b07a1a")]), 16))
        for bx in (-270, 270):
            for by in (-120, 120): c.drawCircle(bx, by, 9, P(hexc("#ffe8a0")))
        text(c, txt, 0, 40, 200, fill=hexc("#ffd83a"), name="Bangers-Regular.ttf")
        text(c, sub, 0, 120, 64, fill=skia.ColorWHITE)
        c.restore()

def ep13_gust(c, T, t0, x, y0, y1, dur=.7, w=200, col=None):
    """Cough gust: streaks rushing up a tunnel from y0 to y1."""
    u = seg(T, t0, t0 + dur)
    if u <= 0 or u >= 1: return
    col = col or hexc("#bff6ff"); r = rng(77)
    for i in range(16):
        ox = r.uniform(-w / 2, w / 2); ph = r.uniform(0, .5); L = r.uniform(120, 260)
        v = clamp((u - ph * .5) * 1.6)
        if v <= 0: continue
        yy = lerp(y0, y1, v)
        c.drawLine(x + ox, yy, x + ox * .9, yy + L, P(alpha(col, (1 - v) * .85), stroke=r.uniform(6, 14)))

# ------------------------------------------------------------------ EP14 deep-sea props (abyss, searchlight, ruler, depth gauge, case card, gas bubbles)
def ep14_abyss_bg(c, T, pal, cam_y=0.0, blur=10, snow=1.0, light=0.0, surface=None):
    """3 parallax layers: far gradient + blurred glowing jellies/siphonophores, mid marine-snow, fg drifting specks.
    light 0..1 brightens towards the surface; surface=y of the sea surface line (screen) or None."""
    top = mixc(pal["top"], hexc("#2a7aa8"), light); low = mixc(pal["low"], hexc("#0e3a66"), light * .8)
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [top, pal["mid"], low], [0, .5, 1]))
    if light > 0:
        for i in range(6):                                                    # god rays near the surface
            x0 = (i * 230 + 60 + 40 * math.sin(T * .4 + i)) % (W + 200) - 100
            ray = skia.Path(); ray.moveTo(x0, -10); ray.lineTo(x0 + 120, -10); ray.lineTo(x0 + 260, H); ray.lineTo(x0 + 40, H); ray.close()
            c.drawPath(ray, P(alpha(hexc("#bff6ff"), .07 * light), blur=30))
    # far layer: blurred glowing jellies (bioluminescent), slow parallax
    with blurred(c, blur):
        for i in range(7):
            r = rng(70 + i).random(4)
            x = r[0] * W; y = (r[1] * H * 1.3 - cam_y * .25 + 30 * math.sin(T * .5 + i)) % (H + 300) - 150
            col = pal["glow"] if i % 2 else pal["glow2"]
            c.drawCircle(x, y, 26 + r[2] * 40, P(alpha(col, .45), blur=18))
            for k in range(4):
                c.drawLine(x - 14 + k * 9, y + 10, x - 14 + k * 9 + 10 * math.sin(T + k), y + 90 + 30 * r[3], P(alpha(col, .3), stroke=4))
        # mid silhouettes: distant ridges
        rp = skia.Path(); rp.moveTo(0, H)
        for k in range(9):
            rp.lineTo(k * 140, H - 260 - 140 * (0.5 + .5 * math.sin(k * 1.7)) + cam_y * .35)
        rp.lineTo(W, H); rp.close(); c.drawPath(rp, P(alpha(pal["ridge"], .9)))
    # marine snow (mid), drifting down
    for i in range(int(70 * snow)):
        r = rng(900 + i).random(3)
        x = (r[0] * W + 18 * math.sin(T * .7 + i)) % W; y = (r[1] * H + T * (16 + 20 * r[2]) - cam_y * .6) % H
        c.drawCircle(x, y, 1.5 + 2.5 * r[2], P(alpha(hexc("#cfe6ff"), .25 + .25 * r[2])))
    if surface is not None:
        sy = surface
        c.drawRect(skia.Rect.MakeLTRB(0, -50, W, sy), lin((0, sy - 400), (0, sy), [hexc("#cfefff"), hexc("#7fd2f0")]))
        wp = skia.Path(); wp.moveTo(0, sy)
        for k in range(28): wp.lineTo(k * 40, sy + 10 * math.sin(k * .8 + T * 3))
        wp.lineTo(W, sy); c.drawPath(wp, P(alpha(skia.ColorWHITE, .8), stroke=8))

def ep14_fg_specks(c, T, n=16, seed=5, a=.5, cam_y=0.0):
    """Foreground particles (large, blurred, fast parallax)."""
    for i in range(n):
        r = rng(seed * 100 + i).random(3)
        x = (r[0] * W + 30 * math.sin(T * .9 + i)) % W; y = (r[1] * H + T * 40 - cam_y * 1.4) % (H + 80) - 40
        c.drawCircle(x, y, 5 + 9 * r[2], P(alpha(hexc("#d8f3ff"), a * (.3 + .4 * r[2])), blur=4 + 4 * r[2]))

def ep14_darkness(c, beam_x, beam_y, R, k=1.0, soft=.5):
    """Darkness mask with a round searchlight pool at (beam_x, beam_y). k=1 full dark outside the pool."""
    if k <= 0: return
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (beam_x, beam_y), max(R, 1) * 1.0,
        [alpha(hexc("#000006"), 0), alpha(hexc("#000006"), .25 * k), alpha(hexc("#000006"), .97 * k)], [0, soft, 1]), AntiAlias=True))

def ep14_beam(c, x0, y0, x1, y1, w1, a=1.0, col=None):
    """Searchlight cone from (x0,y0) to a pool at (x1,y1) of half-width w1 (additive glow)."""
    col = col or hexc("#bff6ff")
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
    p = skia.Path(); p.moveTo(x0 + nx * 10, y0 + ny * 10); p.lineTo(x1 + nx * w1, y1 + ny * w1); p.lineTo(x1 - nx * w1, y1 - ny * w1); p.lineTo(x0 - nx * 10, y0 - ny * 10); p.close()
    paint = P(alpha(col, .14 * a), blur=24); paint.setBlendMode(skia.BlendMode.kPlus); c.drawPath(p, paint)

def ep14_ruler(c, x, y, L, T, a=1.0, rot=0.0, cm=30, k=1.0):
    """Wooden school ruler, left end at x,y, length L px for `cm` cm, extends by k (0..1)."""
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot)
        LL = L * k; h = 74
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, 0, LL, h), 10, 10)
        c.drawRRect(r, lin((0, 0), (0, h), [hexc("#ffe7a6"), hexc("#e6b85c"), hexc("#b98634")], [0, .6, 1]))
        c.drawRRect(r, P(hexc("#3a2410"), stroke=5))
        for i in range(cm * 2 + 1):
            xx = L * i / (cm * 2)
            if xx > LL - 6: break
            hh = 30 if i % 10 == 0 else 20 if i % 2 == 0 else 12
            c.drawLine(xx + 8, 0, xx + 8, hh, P(hexc("#3a2410"), stroke=3 if i % 10 == 0 else 2))
        c.drawRect(skia.Rect.MakeXYWH(6, h - 16, max(0, LL - 12), 6), P(alpha(skia.ColorWHITE, .25)))
        c.restore()

def ep14_depth_gauge(c, x, y, s, T, k, label="700 m+", a=1.0):
    """Vertical depth gauge sliding down; k 0..1 fill."""
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-34, -300, 68, 600), 34, 34)
        c.drawRRect(r, P(alpha(hexc("#0a1030"), .85))); c.drawRRect(r, P(hexc("#5ff6ff"), stroke=6))
        fill = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-22, -288, 44, 576 * clamp(k)), 22, 22)
        c.drawRRect(fill, lin((0, -288), (0, 288), [hexc("#2a7aa8"), hexc("#3a2aa8"), hexc("#12083a")]))
        for i in range(7): c.drawLine(34, -260 + i * 87, 54, -260 + i * 87, P(hexc("#5ff6ff"), stroke=4))
        c.drawCircle(0, -288 + 576 * clamp(k), 30, P(hexc("#ff3b5c"))); c.drawCircle(0, -288 + 576 * clamp(k), 30, P(hexc("#14121c"), stroke=5))
        c.restore()

def ep14_case_card(c, x, y, s, T, a=1.0, rot=-4, draw_inside=None, stamp_k=0.0, stamp="2007"):
    """Polaroid-style case-file card (cream frame, dark photo), optional stamp; draw_inside(c, w, h) in card coords."""
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        w, h = 860, 640
        contact_shadow(c, 10, h / 2 + 30, w * .9, 70, .55)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h + 60), 14, 14), lin((0, -h / 2), (0, h / 2), [hexc("#f7efd9"), hexc("#e3d6b4")]))
        ph = skia.Rect.MakeXYWH(-w / 2 + 34, -h / 2 + 34, w - 68, h - 90)
        c.drawRect(ph, lin((0, -h / 2), (0, h / 2), [hexc("#123a5a"), hexc("#0a1430")]))
        if draw_inside:
            c.save(); c.clipRect(ph, True); c.translate(ph.centerX(), ph.centerY()); draw_inside(c, ph.width(), ph.height()); c.restore()
        c.drawRect(ph, P(hexc("#3a2a14"), stroke=4))
        # tape
        c.save(); c.rotate(8); c.drawRect(skia.Rect.MakeXYWH(-90, -h / 2 - 30, 180, 56), P(alpha(hexc("#fff6c8"), .75))); c.restore()
        if stamp_k > 0:
            sc = lerp(2.2, 1.0, ease_out(clamp(stamp_k * 1.6))); al = clamp(stamp_k * 3)
            c.save(); c.translate(w / 2 - 170, h / 2 - 20); c.rotate(-14); c.scale(sc, sc)
            col = alpha(hexc("#ff2d3b"), .9 * al)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-140, -58, 280, 116), 16, 16), P(col, stroke=10))
            text(c, stamp, 0, 30, 96, fill=col, stroke=None, a=al)
            c.restore()
        c.restore()

def ep14_gas_bubbles(c, T, cx, cy, R, k, seed=3, a=1.0):
    """Gas bubbles forming and wobbling inside a sac of radius R (k 0..1 amount)."""
    n = int(4 + 22 * k)
    for i in range(n):
        r = rng(seed * 50 + i).random(4)
        rr = R * (.05 + .09 * r[2]) * (0.6 + .4 * k)
        ang = r[0] * 6.28 + T * (.4 + r[3]); dist = R * .55 * r[1]
        y = cy + dist * math.sin(ang) * .8 - ((T * 60 * (1 + r[3])) % (R * .6)) * k
        x = cx + dist * math.cos(ang) * 1.1
        c.drawCircle(x, y, rr, P(alpha(hexc("#e8ffd0"), .22 * a))); c.drawCircle(x, y, rr, P(alpha(hexc("#f4ffe0"), .8 * a), stroke=3))
        c.drawCircle(x - rr * .35, y - rr * .35, rr * .22, P(alpha(skia.ColorWHITE, .8 * a)))

def ep14_plankton_burst(c, T, t0, x, y, n=40, seed=0, a=1.0, cols=None):
    """Bioluminescent 'firework' burst of plankton sparks (new-year glow)."""
    u = T - t0
    if u < 0 or u > 1.8: return
    cols = cols or [hexc("#5ff6ff"), hexc("#b38cff"), hexc("#7fffc4")]
    for i in range(n):
        r = rng(seed * 77 + i).random(3); ang = r[0] * 6.283; sp = 260 + 360 * r[1]
        d = sp * ease_out(clamp(u / 1.2)); fade = 1 - clamp((u - .5) / 1.3)
        px, py = x + d * math.cos(ang), y + d * math.sin(ang) + 60 * u * u
        col = cols[i % len(cols)]
        c.drawCircle(px, py, 5 + 6 * r[2], P(alpha(col, .9 * fade * a), blur=2)); c.drawCircle(px, py, 18, P(alpha(col, .25 * fade * a), blur=10))

# ------------------------------------------------------------------ EP15 flamingo makeover (salt lagoon, beak cut-away, meter, photo)
def ep15_lagoon_bg(c, T, pal, horizon=980, blur=10, cam_x=0.0, flock=1.0, seed=0):
    """Pastel salt lagoon: peach/pink sky, salt-flat white banks, turquoise water, a blurred far flock (parallax by cam_x).
    pal: dict(top, mid, low, sun, salt, water, water2, flock)."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, horizon), [pal["top"], pal["mid"], pal["low"]], [0, .55, 1]))
    with blurred(c, blur):
        sx = 760 - cam_x * .05
        c.drawCircle(sx, horizon - 260, 380, rad((sx, horizon - 260), 380, [alpha(pal["sun"], .6), alpha(pal["sun"], 0)]))
        c.drawCircle(sx, horizon - 260, 95, P(alpha(pal["sun"], .95)))
        # salt-flat banks (far, then mid)
        for k, (yy, col, amp) in enumerate(((horizon - 30, shade(pal["salt"], -.06), 18), (horizon + 40, pal["salt"], 26))):
            p = skia.Path(); p.moveTo(-50, yy)
            for i in range(13): p.lineTo(-50 + i * 100, yy + amp * math.sin(i * 1.3 + k * 2 + seed) - cam_x * (.08 + .05 * k) * 0)
            p.lineTo(W + 50, yy + 90); p.lineTo(-50, yy + 90); p.close()
            c.save(); c.translate(-cam_x * (.1 + .08 * k) % 100, 0); c.drawPath(p, P(col)); c.restore()
        # water
        c.drawRect(skia.Rect.MakeLTRB(0, horizon + 70, W, H), lin((0, horizon + 70), (0, H), [pal["water"], pal["water2"]]))
        # far flock: pink dots with necks
        if flock > 0:
            r = rng(seed + 77)
            for i in range(22):
                fx = (r.random() * 1600 - 260 - cam_x * .25) % 1500 - 200; fy = horizon + 10 + r.random() * 50; sc = .5 + .5 * r.random()
                col = alpha(pal["flock"], flock * (.6 + .4 * r.random()))
                c.drawOval(skia.Rect.MakeXYWH(fx - 22 * sc, fy - 12 * sc, 44 * sc, 22 * sc), P(col))
                c.drawLine(fx + 14 * sc, fy - 6 * sc, fx + 18 * sc + 6 * math.sin(T + i), fy - 52 * sc, P(col, stroke=5 * sc))
                c.drawLine(fx - 4 * sc, fy + 8 * sc, fx - 4 * sc, fy + 40 * sc, P(col, stroke=3 * sc))
    # water shimmer lines (sharp, mid layer)
    r = rng(seed + 5)
    for i in range(26):
        yy = horizon + 110 + (i / 26) ** 1.4 * (H - horizon - 110); ww = 40 + 140 * (i / 26)
        xx = (r.random() * W + T * (20 + 30 * r.random()) - cam_x * (.3 + i / 40)) % (W + 200) - 100
        c.drawLine(xx, yy, xx + ww, yy, P(alpha(skia.ColorWHITE, .18 + .12 * math.sin(T * 2 + i)), stroke=4 + 3 * i / 26))

def ep15_water_fg(c, T, y, a=0.75, col=None, ripple_x=None, ripple_t=0.0):
    """Front water surface at height y (covers feet / dipped head), with a wavy edge, sparkles and optional ripple rings at ripple_x."""
    col = col or hexc("#3fd6cf")
    p = skia.Path(); p.moveTo(-20, y)
    for i in range(25): p.lineTo(-20 + i * 46, y + 8 * math.sin(T * 2.4 + i * .8))
    p.lineTo(W + 20, H + 20); p.lineTo(-20, H + 20); p.close()
    c.drawPath(p, lin((0, y), (0, y + 500), [alpha(col, a), alpha(shade(col, -.35), min(1, a + .15))]))
    c.drawPath(smooth_path([(-20 + i * 46, y + 8 * math.sin(T * 2.4 + i * .8)) for i in range(25)], closed=False), P(alpha(skia.ColorWHITE, .7), stroke=5))
    if ripple_x is not None:
        for k in range(3):
            ph = (T * .9 + k / 3 + ripple_t) % 1
            c.drawOval(skia.Rect.MakeXYWH(ripple_x - 60 - 200 * ph, y - 10 - 26 * ph, 120 + 400 * ph, 20 + 52 * ph), P(alpha(skia.ColorWHITE, .55 * (1 - ph)), stroke=5))

def ep15_nest(c, x, y, s, T):
    """Mud nest mound (flamingos raise their chick on a mud cone)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    contact_shadow(c, 0, 150, 520, 50, .3)
    p = skia.Path(); p.moveTo(-250, 150); p.cubicTo(-180, 40, -150, -10, -120, -10); p.lineTo(120, -10); p.cubicTo(150, -10, 180, 40, 250, 150); p.close()
    shaded(c, p, hexc("#b88a6a"), rim=alpha(hexc("#ffe2c8"), .8), rim_w=10, gloss=False, outline=hexc("#5a3a2a"), ow=6)
    c.drawOval(skia.Rect.MakeXYWH(-125, -28, 250, 40), P(hexc("#8a6248"))); c.drawOval(skia.Rect.MakeXYWH(-125, -28, 250, 40), P(hexc("#5a3a2a"), stroke=5))
    for i in range(7): c.drawLine(-180 + i * 55, 40 + 12 * (i % 2), -150 + i * 55, 60 + 12 * (i % 2), P(alpha(hexc("#7a5238"), .5), stroke=5))
    c.restore()

def ep15_sparkle(c, x, y, r, T, t0=None, col=None, rot=0.0):
    """4-point glitter star; with t0 it pops in and twinkles out over 0.7 s."""
    k = 1.0
    if t0 is not None:
        u = (T - t0) / .7
        if u < 0 or u > 1: return
        k = math.sin(math.pi * u)
    col = col or hexc("#fff6b0"); rr = r * k
    p = skia.Path(); p.moveTo(0, -rr); p.quadTo(rr * .12, -rr * .12, rr, 0); p.quadTo(rr * .12, rr * .12, 0, rr); p.quadTo(-rr * .12, rr * .12, -rr, 0)
    p.quadTo(-rr * .12, -rr * .12, 0, -rr); p.close()
    c.save(); c.translate(x, y); c.rotate(rot + 30 * (T if t0 is None else T - t0))
    c.drawCircle(0, 0, rr * .7, P(alpha(col, .5 * k), blur=rr * .3)); c.drawPath(p, P(col)); c.restore()

def ep15_meter(c, x, y, w, val, T, a=1.0, h=70, drain=False):
    """Makeover meter: rounded bar from grey to flamingo pink, glitter at the fill edge, a feather icon at the end (drawn as a path)."""
    if a <= 0: return
    c.saveLayer(None, P(alpha(skia.ColorWHITE, a))) if a < 1 else c.save()
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h / 2, h / 2)
    c.drawRRect(rr, P(alpha(hexc("#1d1424"), .75))); c.drawRRect(rr, P(skia.ColorWHITE, stroke=8))
    v = clamp(val); iw = (w - 24) * v
    if iw > 4:
        inner = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 12, y - h / 2 + 12, iw, h - 24), (h - 24) / 2, (h - 24) / 2)
        c.drawRRect(inner, lin((x - w / 2, 0), (x + w / 2, 0), [hexc("#b9b2ba"), hexc("#ffb3cd"), hexc("#ff4f86")]))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 18, y - h / 2 + 15, max(0, iw - 12), 9), 5, 5), P(alpha(skia.ColorWHITE, .5)))
        ex = x - w / 2 + 12 + iw
        for k in range(3): ep15_sparkle(c, ex + 10 * math.sin(T * 7 + k * 2), y - 20 + 20 * k, 16 + 6 * math.sin(T * 9 + k), T, rot=k * 20)
    # feather icon at the right end
    fx, fy = x + w / 2 + 50, y
    fp = skia.Path(); fp.moveTo(fx - 30, fy + 34); fp.cubicTo(fx - 30, fy - 10, fx + 10, fy - 40, fx + 34, fy - 40); fp.cubicTo(fx + 30, fy - 4, fx + 6, fy + 26, fx - 30, fy + 34); fp.close()
    fc = mixc(hexc("#b9b2ba"), hexc("#ff4f86"), v)
    c.drawPath(fp, P(fc)); c.drawPath(fp, P(hexc("#1d1424"), stroke=6)); c.drawLine(fx - 30, fy + 34, fx + 20, fy - 26, P(hexc("#1d1424"), stroke=4))
    c.restore()

def ep15_photo(c, x, y, w, rot, T, draw_fn=None, label=None, label_col=None, a=1.0, flash_k=0.0):
    """Instant-photo frame (white border, deep bottom strip with a label). draw_fn(c, rect) paints the picture inside (clipped)."""
    if a <= 0: return
    h = w * 1.18; ph = w * .86
    c.saveLayer(None, P(alpha(skia.ColorWHITE, a))) if a < 1 else c.save()
    c.translate(x, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 16, w, h), P(alpha(skia.ColorBLACK, .3), blur=14))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), P(hexc("#fbf7f2")))
    pic = skia.Rect.MakeXYWH(-w / 2 + w * .07, -h / 2 + w * .07, w * .86, ph)
    c.save(); c.clipRect(pic, doAntiAlias=True)
    c.drawRect(pic, P(hexc("#2b2030")))
    if draw_fn: draw_fn(c, pic)
    if flash_k > 0: c.drawRect(pic, P(alpha(skia.ColorWHITE, flash_k)))
    c.restore()
    c.drawRect(pic, P(alpha(hexc("#1d1424"), .5), stroke=3))
    if label: text(c, label, 0, h / 2 - (h - ph - w * .07) / 2 + w * .05, w * .2, fill=label_col or hexc("#ff4f86"), sw=w * .02)
    c.restore()

def ep15_carrot(c, x, y, s, T, rot=0.0):
    """Carrot (for 'like carrots'): tapered orange root with ridges + leafy top."""
    c.save(); c.translate(x, y); c.rotate(rot + 4 * math.sin(T * 3)); c.scale(s, s)
    for i, ang in enumerate((-25, 0, 25)):
        lp = skia.Path(); lp.moveTo(0, -150); lp.quadTo(ang * 2.4 - 30, -260, ang * 3, -320 + abs(ang) * 1.5); lp.quadTo(ang * 2.4 + 30, -250, 0, -150)
        c.drawPath(lp, P(hexc("#3fbf5a"))); c.drawPath(lp, P(hexc("#1d4a26"), stroke=5))
    p = skia.Path(); p.moveTo(-70, -150); p.quadTo(-60, 60, 0, 190); p.quadTo(60, 60, 70, -150); p.quadTo(0, -180, -70, -150); p.close()
    shaded(c, p, hexc("#ff8a2a"), rim=alpha(hexc("#ffe0b0"), .9), rim_w=10, outline=hexc("#6a2a10"), ow=6)
    for i in range(5):
        yy = -110 + i * 55; ww = 50 - i * 8
        c.drawLine(-ww * .6, yy, -ww * .1, yy + 6, P(alpha(hexc("#a8450f"), .7), stroke=5))
        c.drawLine(ww * .2, yy + 26, ww * .65, yy + 30, P(alpha(hexc("#a8450f"), .7), stroke=5))
    c.restore()

def ep15_algae(c, x, y, r, T, seed=0):
    """Algae / diatom speck: a green glassy pill with a chloroplast stripe."""
    c.save(); c.translate(x, y); c.rotate(40 * math.sin(T * 1.3 + seed) + seed * 37)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-r, -r * .45, 2 * r, r * .9), r * .45, r * .45)
    c.drawRRect(rr, P(alpha(hexc("#7ee08a"), .85))); c.drawRRect(rr, P(hexc("#1f5a2c"), stroke=max(2, r * .12)))
    c.drawLine(-r * .6, 0, r * .6, 0, P(hexc("#d8a63a"), stroke=r * .22)); c.restore()

def ep15_beak_cutaway(c, cx, cy, s, T, pump=0.0, open_=0.6, ring_t=None):
    """GULP-CAM cut-away of an upside-down flamingo bill (the bent bill seen from the side, inside drawn). Local: bill tip right,
    throat left. Lamellae combs fringe the gape; the piston tongue slides in/out with pump (0 back .. 1 forward).
    Returns dict(gape=(x0,y0,x1,y1) in world coords, tongue_tip)."""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    shell = hexc("#ffd3dc"); dark = hexc("#231c26"); OUTC = hexc("#5a2a40")
    # upper mandible (in the water it is the lower one: the bill is upside down) - big keel shape
    up = skia.Path(); up.moveTo(-460, -60); up.cubicTo(-200, -150, 160, -170, 360, -70); up.cubicTo(450, -20, 470, 80, 420, 170)
    up.lineTo(380, 150); up.cubicTo(380, 70, 330, 10, 240, -10); up.lineTo(-460, 0); up.close()
    lo = skia.Path(); g = 60 + 50 * open_
    lo.moveTo(-460, g); lo.lineTo(220, g + 10); lo.cubicTo(300, g + 20, 350, g + 60, 360, g + 130); lo.lineTo(330, g + 150)
    lo.cubicTo(300, g + 260, -100, g + 230, -460, g + 170); lo.close()
    for pth in (up, lo):
        c.drawPath(pth, lin((0, -150), (0, 300), [shell, shade(shell, -.15)]))
        c.save(); c.clipPath(pth, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(250, -300, 600, 600), P(dark)); c.restore()
        c.drawPath(pth, P(OUTC, stroke=8))
    # inside cavity (cut-away window)
    cav = skia.Rect.MakeLTRB(-440, 0, 240, g + 10)
    c.drawRect(cav, lin((0, 0), (0, g), [alpha(hexc("#ffb1c4"), .6), alpha(hexc("#ff7a9a"), .6)]))
    # lamellae: comb teeth along both edges of the gape
    for row, yy, d in ((0, 0, 1), (1, g + 10, -1)):
        for i in range(30):
            xx = -430 + i * 22
            ln = 34 + 4 * math.sin(i * 1.7)
            c.drawLine(xx, yy, xx + 6, yy + d * ln, P(hexc("#fff2f5"), stroke=7)); c.drawLine(xx, yy, xx + 6, yy + d * ln, P(alpha(OUTC, .6), stroke=2))
    # piston tongue: a fat cylinder sliding along the floor of the cavity
    tx = lerp(-380, -120, pump)
    tg = skia.Path(); tg.moveTo(-520, g - 30); tg.lineTo(tx, g - 30); tg.cubicTo(tx + 70, g - 30, tx + 70, g + 8, tx, g + 8); tg.lineTo(-520, g + 8); tg.close()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-470, -200, 600, 600))
    shaded(c, tg, hexc("#ff6d8f"), rim=alpha(hexc("#ffe0ea"), .9), rim_w=6, outline=OUTC, ow=5)
    for i in range(6): c.drawCircle(tx - 30 - i * 40, g - 34, 6, P(hexc("#fff0f4")))   # tongue spines
    c.restore()
    c.restore()
    return dict(gape=(cx - 440 * s, cy, cx + 240 * s, cy + (g + 10) * s), tongue_tip=(cx + (tx + 50) * s, cy + (g - 10) * s), g=g * s)

# ------------------------------------------------------------------ EP16 props (arcade jungle, pixel font, meter, TRUE/FALSE, stamp, calendar)
EP16_NEON = hexc("#39ff8a"); EP16_GOLD = hexc("#ffd23a"); EP16_RED = hexc("#ff2a3c"); EP16_INK = hexc("#0a0f0c")
_EP16_FONT = {
 "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"], "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
 "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"], "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
 "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"], "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
 "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"], "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
 "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"], "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
 "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"], "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
 "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"], "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
 "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"], "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
 "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"], "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
 "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"], "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
 "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"], "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
 "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"], "x": ["00000", "00000", "10001", "01010", "00100", "01010", "10001"],
 "0": ["01110", "10011", "10101", "10101", "10101", "11001", "01110"], "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
 "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"], "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
 "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"], "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
 "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"], "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
 "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"], "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
 "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"], "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
 "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"], "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
 ":": ["00000", "00100", "00100", "00000", "00100", "00100", "00000"], "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
 "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"], " ": ["00000"] * 7,
}

def ep16_pixel_text(c, s, x, y, px, col=None, T=0.0, scale=1.0, a=1.0, align="c", glow=True, shadow=True, rot=0.0):
    """Arcade pixel font (5x7 cells drawn as squares; no font file). (x,y) = centre of the text line; px = cell size."""
    if scale <= .01 or a <= .01: return 0
    col = col or EP16_NEON; adv = 6 * px; wtot = len(s) * adv - px
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale)
    ox = -wtot / 2 if align == "c" else (-wtot if align == "r" else 0); oy = -3.5 * px
    def cells(dx, dy, paint, grow=0):
        for k, ch in enumerate(s):
            g = _EP16_FONT.get(ch, _EP16_FONT[" "])
            for r_, row in enumerate(g):
                for q, b in enumerate(row):
                    if b == "1":
                        c.drawRect(skia.Rect.MakeXYWH(ox + k * adv + q * px + dx - grow, oy + r_ * px + dy - grow, px + 2 * grow, px + 2 * grow), paint)
    if shadow: cells(px * .45, px * .55, P(alpha(skia.ColorBLACK, .7 * a)))
    cells(0, 0, P(alpha(EP16_INK, a)), grow=px * .28)
    if glow: cells(0, 0, P(alpha(col, .3 * a), blur=px * 1.4))
    cells(0, 0, P(alpha(col, a)))
    cells(0, 0, P(alpha(skia.ColorWHITE, .35 * a)), grow=-px * .3)
    c.restore(); return wtot * scale

def ep16_arcade_bg(c, T, pal, blur=10, cam_x=0.0, horizon=1180, grid=True, leaves=True):
    """Jungle-black arcade stage: gradient sky, blurred jungle silhouettes (bg), neon perspective grid floor (mid), pixel stars."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .55, 1]))
    r = rng(16)
    for i in range(40):
        sx = (r.uniform(0, W) - cam_x * .1) % W; sy = r.uniform(160, horizon - 200); tw = .4 + .6 * abs(math.sin(T * 2 + i))
        c.drawRect(skia.Rect.MakeXYWH(int(sx / 8) * 8, int(sy / 8) * 8, 8, 8), P(alpha(pal["star"], .5 * tw)))
    if leaves:
        with blurred(c, blur):
            for layer, (yy, sc, col) in enumerate(((horizon - 120, 1.0, pal["far"]), (horizon - 20, 1.35, pal["near"]))):
                for i in range(9):
                    lx = (i * 260 + layer * 130 - cam_x * (.25 + .2 * layer)) % (W + 400) - 200
                    sway = 6 * math.sin(T * .8 + i)
                    for k in range(5):
                        a_ = math.radians(-150 + k * 30 + sway)
                        L = 260 * sc * (.7 + .3 * ((i + k) % 3) / 2)
                        lf = smooth_path([(lx, yy), (lx + math.cos(a_ - .25) * L * .5, yy + math.sin(a_ - .25) * L * .5),
                                          (lx + math.cos(a_) * L, yy + math.sin(a_) * L), (lx + math.cos(a_ + .25) * L * .5, yy + math.sin(a_ + .25) * L * .5)], tension=.5)
                        c.drawPath(lf, P(col))
                    c.drawRect(skia.Rect.MakeXYWH(lx - 14 * sc, yy, 28 * sc, H - yy), P(col))
    c.drawRect(skia.Rect.MakeLTRB(0, horizon, W, H), lin((0, horizon), (0, H), [pal["floor"], pal["low"]]))
    if grid:
        g = pal["grid"]; off = (T * .9) % 1
        for k in range(14):
            z = (k + off) / 14; yy = horizon + (H - horizon) * z ** 2.2
            c.drawLine(0, yy, W, yy, P(alpha(g, .15 + .5 * z), stroke=2 + 3 * z))
        for k in range(-12, 13):
            x0 = W / 2 - cam_x * .5 + k * 40; x1 = W / 2 - cam_x * 1.6 + k * 300
            c.drawLine(x0, horizon, x1, H, P(alpha(g, .35), stroke=3))
        c.drawLine(0, horizon, W, horizon, P(alpha(g, .9), stroke=4, blur=3))

def ep16_meter(c, x, y, h, k, T, label_on=True, a=1.0, segs=12):
    """Vertical pixel metabolism meter: k 0..1 fill (green -> gold -> red), with a little flame icon on top."""
    if a <= .01: return
    w = 150; sh = h / segs
    with layer_alpha(c, a):
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 18, y - h - 18, w + 36, h + 36), 18, 18, P(EP16_INK))
        c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 18, y - h - 18, w + 36, h + 36), 18, 18, P(alpha(EP16_NEON, .9), stroke=6))
        lit = k * segs
        for i in range(segs):
            u = i / (segs - 1); col = mixc(EP16_NEON, EP16_GOLD, clamp(u * 2)) if u < .5 else mixc(EP16_GOLD, EP16_RED, clamp(u * 2 - 1))
            on = clamp(lit - i)
            rr = skia.Rect.MakeXYWH(x - w / 2, y - (i + 1) * sh + 4, w, sh - 8)
            c.drawRect(rr, P(alpha(col, .12)))
            if on > 0:
                c.drawRect(rr, P(alpha(col, on))); c.drawRect(rr, P(alpha(col, .5 * on), blur=12))
                c.drawRect(skia.Rect.MakeXYWH(rr.left() + 6, rr.top() + 4, w - 12, 6), P(alpha(skia.ColorWHITE, .4 * on)))
        # flame icon (pixel style) on top, flickers with k
        fx, fy = x, y - h - 70; fl = .8 + .2 * math.sin(T * 25)
        fp = smooth_path([(fx, fy - 60 * fl * (.5 + k)), (fx + 34, fy - 10), (fx + 26, fy + 26), (fx - 26, fy + 26), (fx - 34, fy - 10)], tension=.5)
        c.drawPath(fp, P(alpha(hexc("#ff7a2a"), .6), blur=14)); c.drawPath(fp, P(hexc("#ff9a2a"))); c.drawPath(fp, P(EP16_INK, stroke=6))
        c.drawCircle(fx, fy + 8, 13, P(EP16_GOLD))

def ep16_tf_buttons(c, y, T, a=1.0, press=None, t_press=-9.0, glow=1.0, x0=300, x1=700, labels=True):
    """Two arcade push-buttons: TRUE (green, left) and FALSE (red, right). press='T'/'F' presses one in at t_press."""
    if a <= .01: return
    with layer_alpha(c, a):
        for x, col, lab, key in ((x0, EP16_NEON, "TRUE", "T"), (x1, EP16_RED, "FALSE", "F")):
            dn = 0.0
            if press == key and T >= t_press: dn = 1 - .6 * ease_out(seg(T, t_press + .12, t_press + .4))
            blink = .5 + .5 * math.sin(T * 6 + (0 if key == "T" else math.pi))
            c.drawOval(skia.Rect.MakeXYWH(x - 130, y - 20, 260, 110), P(alpha(skia.ColorBLACK, .5), blur=10))
            c.drawOval(skia.Rect.MakeXYWH(x - 125, y - 40, 250, 120), P(hexc("#20262a"))); c.drawOval(skia.Rect.MakeXYWH(x - 125, y - 40, 250, 120), P(EP16_INK, stroke=6))
            top = y - 60 + 22 * dn
            c.drawRect(skia.Rect.MakeLTRB(x - 100, top, x + 100, y + 10), P(shade(col, -.4)))
            c.drawOval(skia.Rect.MakeXYWH(x - 100, y - 30, 200, 80), P(shade(col, -.45)))
            c.drawOval(skia.Rect.MakeXYWH(x - 100, top - 40, 200, 80), rad((x - 30, top - 20), 120, [shade(col, .35), col, shade(col, -.2)]))
            c.drawOval(skia.Rect.MakeXYWH(x - 100, top - 40, 200, 80), P(EP16_INK, stroke=6))
            c.drawOval(skia.Rect.MakeXYWH(x - 60, top - 30, 70, 22), P(alpha(skia.ColorWHITE, .5), blur=4))
            if glow > 0: c.drawOval(skia.Rect.MakeXYWH(x - 130, top - 60, 260, 120), P(alpha(col, .25 * glow * blink + .4 * (dn > 0)), blur=26))
            if labels: ep16_pixel_text(c, lab, x, y + 110, 11, col=col, glow=True)

def ep16_stamp(c, x, y, T, t0, word="TRUE!", col=None, size=1.0, rot=-12):
    """Verdict stamp: slams down from big to 1 with a shake ring, double border, ink texture."""
    if T < t0: return
    col = col or EP16_NEON; u = seg(T, t0, t0 + .18)
    s = size * (lerp(2.6, 1.0, ease_in(u)) if u < 1 else 1 + .06 * math.exp(-(T - t0 - .18) * 12) * math.sin((T - t0 - .18) * 40))
    a = clamp(u * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    w, h = 640, 260
    with layer_alpha(c, a):
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 14, w, h), 30, 30, P(alpha(skia.ColorBLACK, .5), blur=14))
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 30, 30, P(alpha(EP16_INK, .85)))
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 30, 30, P(col, stroke=18))
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 24, -h / 2 + 24, w - 48, h - 48), 18, 18, P(col, stroke=6))
        ep16_pixel_text(c, word, 0, 0, 26, col=col, glow=True)
        r = rng(161)
        for i in range(40):   # ink speckle gaps
            c.drawCircle(r.uniform(-w / 2, w / 2), r.uniform(-h / 2, h / 2), r.uniform(2, 7), P(alpha(EP16_INK, .6)))
    c.restore()

def ep16_calendar(c, x, y, s, T, flip=0.0, n0=1, a=1.0, col=None):
    """Tear-off month calendar (no month names): big pixel number = months waited; flip 0..1 tears the page off upwards."""
    if a <= .01: return
    col = col or EP16_GOLD
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        w, h = 420, 440
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + 12, -h / 2 + 18, w, h), 26, 26, P(alpha(skia.ColorBLACK, .5), blur=16))
        def page(n, rot=0.0, dy=0.0, al=1.0):
            c.save(); c.translate(0, -h / 2 + dy); c.rotate(rot); c.translate(0, h / 2)
            with layer_alpha(c, al):
                c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26, 26, lin((0, -h / 2), (0, h / 2), [hexc("#f4f0e6"), hexc("#d8d2c4")]))
                c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, 110), 26, 26, P(EP16_RED))
                c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 80, w, 30), P(EP16_RED))
                for k in range(-2, 3): c.drawCircle(k * 70, -h / 2 + 20, 12, P(hexc("#2a2a30")))
                c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26, 26, P(EP16_INK, stroke=10))
                ep16_pixel_text(c, str(n), 0, 50, 30, col=hexc("#1a1a22"), glow=False, shadow=False)
            c.restore()
        page(n0 + 1)
        if flip < 1: page(n0, rot=-70 * ease_in(flip), dy=-260 * ease_in(flip), al=1 - ease_in(seg(flip, .6, 1)))
        c.restore()

def ep16_coin(c, x, y, r, T, spin=0.0, a=1.0):
    """Spinning gold arcade coin (pixel edge)."""
    if a <= .01: return
    sx = abs(math.cos(spin)) * .9 + .1
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.scale(sx, 1)
        c.drawCircle(0, 0, r * 1.3, P(alpha(EP16_GOLD, .3), blur=r * .4))
        c.drawCircle(0, 0, r, rad((-r * .3, -r * .3), r * 1.4, [hexc("#fff3a0"), EP16_GOLD, hexc("#c08a10")]))
        c.drawCircle(0, 0, r, P(EP16_INK, stroke=r * .12)); c.drawCircle(0, 0, r * .7, P(alpha(hexc("#a87010"), .8), stroke=r * .08))
        c.restore()

def ep16_glitch(c, T, k, seed=0):
    """Power-down glitch bars (k 0..1 intensity)."""
    if k <= .01: return
    r = rng(int(T * 24) + seed)
    for i in range(int(6 + 10 * k)):
        yy = r.uniform(0, H); hh = r.uniform(6, 40) * k
        c.drawRect(skia.Rect.MakeXYWH(0, yy, W, hh), P(alpha([EP16_NEON, EP16_RED, skia.ColorWHITE][i % 3], .25 * k)))

# ------------------------------------------------------------------ EP17 owl pellet: woods, log, pellet, magnifier, clock, lab tray, tweezers, gut
EP17_OUT = hexc("#2a1c14")
EP17_PAL_DAWN = dict(top=hexc("#f3b98a"), mid=hexc("#8fae8c"), low=hexc("#2c4a3a"), trunk=hexc("#3f5a48"), trunk2=hexc("#5e7a5e"),
                     glow=hexc("#ffd9a0"), fern=hexc("#2e5a36"), fern2=hexc("#4f8a4a"), mote=hexc("#fff0c8"))
EP17_PAL_NIGHT = dict(top=hexc("#0b1236"), mid=hexc("#1c2a5c"), low=hexc("#0a1a1e"), trunk=hexc("#121c3a"), trunk2=hexc("#1e2c52"),
                      glow=hexc("#e8f0ff"), fern=hexc("#0e2a2a"), fern2=hexc("#1a4040"), mote=hexc("#c8d8ff"))

def ep17_woods_bg(c, T, pal, blur=10, cam_x=0.0, cam_y=0.0, moon=None, ground=1500):
    """3 parallax layers: sky gradient + sun/moon glow, blurred far trunks + mist, mid ferns/meadow line; foreground motes via ep17_motes."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .45, 1]))
    with blurred(c, blur):
        gx, gy = (moon if moon else (760, 520))
        c.drawCircle(gx - cam_x * .05, gy, 520, rad((gx, gy), 520, [alpha(pal["glow"], .55), alpha(pal["glow"], 0)]))
        if moon: c.drawCircle(gx - cam_x * .05, gy, 90, P(alpha(pal["glow"], .95)))
        for i in range(9):                                            # far trunks
            r = rng(170 + i).random(3)
            x = (r[0] * (W + 400) - 200 - cam_x * .2) % (W + 400) - 200
            w = 40 + 60 * r[1]
            c.drawRect(skia.Rect.MakeXYWH(x, -50, w, H + 100), P(alpha(pal["trunk2"], .55 + .3 * r[2])))
        for j in range(3):                                            # drifting mist bands
            yy = 900 + j * 260 + 30 * math.sin(T * .3 + j) - cam_y * .1
            c.drawOval(skia.Rect.MakeXYWH(-300 + 80 * math.sin(T * .2 + j), yy, W + 600, 180), P(alpha(pal["glow"], .16), blur=40))
    # mid trunks (sharper, darker)
    for i in range(4):
        r = rng(270 + i).random(2)
        x = (r[0] * (W + 300) - 150 - cam_x * .5) % (W + 300) - 150
        w = 90 + 70 * r[1]
        tr = skia.Path(); tr.moveTo(x, -20); tr.lineTo(x + w, -20); tr.lineTo(x + w * 1.15, ground + 40); tr.lineTo(x - w * .15, ground + 40); tr.close()
        c.drawPath(tr, lin((x, 0), (x + w, 0), [shade(pal["trunk"], .25), pal["trunk"], shade(pal["trunk"], -.3)]))
    # ground + ferns
    gp = skia.Path(); gp.moveTo(0, ground)
    for k in range(13): gp.lineTo(k * 90, ground - 30 * math.sin(k * 1.3) - cam_y * .1)
    gp.lineTo(W, H); gp.lineTo(0, H); gp.close()
    c.drawPath(gp, lin((0, ground - 40), (0, H), [pal["fern2"], pal["low"]]))
    for i in range(16):
        r = rng(330 + i).random(3)
        fx = (r[0] * (W + 200) - 100 - cam_x * .7) % (W + 200) - 100; fy = ground + 30 + 300 * r[1]
        ep17_fern(c, fx, fy, .6 + .6 * r[2], T, pal, seed=i)

def ep17_fern(c, x, y, s, T, pal, seed=0):
    sway = 4 * math.sin(T * 1.3 + seed)
    for k in (-1, 0, 1):
        ang = -90 + k * 32 + sway
        L = 170 * s
        ex, ey = x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang))
        c.drawLine(x, y, ex, ey, P(pal["fern"], stroke=6 * s))
        for j in range(1, 7):
            u = j / 7; bx, by = lerp(x, ex, u), lerp(y, ey, u); ll = 46 * s * (1 - u * .7)
            for sd in (-1, 1):
                a2 = math.radians(ang + sd * 60)
                c.drawLine(bx, by, bx + ll * math.cos(a2), by + ll * math.sin(a2), P(pal["fern2"] if j % 2 else pal["fern"], stroke=9 * s))

def ep17_motes(c, T, pal, n=36, seed=7, a=.6):
    """foreground dust motes / pollen catching the light (dawn) or fireflies (night)."""
    for i in range(n):
        r = rng(seed * 100 + i).random(4)
        x = (r[0] * W + 30 * math.sin(T * .6 + i)) % W; y = (r[1] * H - T * (10 + 14 * r[2])) % H
        tw = .5 + .5 * math.sin(T * 3 + i * 1.7)
        c.drawCircle(x, y, 2 + 4 * r[3], P(alpha(pal["mote"], a * (.4 + .6 * tw)), blur=2 + 3 * r[3]))

def ep17_log(c, x, y, w, T, seed=0):
    """mossy fallen log seen from the side; top surface at y. Returns nothing."""
    h = 210
    lp = skia.Path(); lp.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y, w, h), 100, 100))
    contact_shadow(c, x, y + h + 10, w * .9, 60, .45)
    shaded(c, lp, hexc("#6b4a32"), rim=alpha(hexc("#ffcf9a"), .8), rim_w=14, gloss=False, outline=EP17_OUT, ow=8)
    for i in range(7):                                                      # bark lines
        yy = y + 40 + i * 24
        c.drawPath(smooth_path([(x - w / 2 + 60, yy), (x - w / 6, yy + 8 * math.sin(i)), (x + w / 3, yy - 6), (x + w / 2 - 60, yy + 4)], closed=False),
                   P(alpha(hexc("#3a2418"), .45), stroke=5))
    ec = skia.Rect.MakeXYWH(x + w / 2 - 120, y + 10, 150, h - 20)            # cut end with rings
    c.drawOval(ec, P(hexc("#d9b07a"))); c.drawOval(ec, P(EP17_OUT, stroke=7))
    for k in range(1, 4):
        c.drawOval(skia.Rect.MakeXYWH(ec.centerX() - 75 * k / 4, ec.centerY() - (h - 20) / 2 * k / 4, 150 * k / 4, (h - 20) * k / 4), P(alpha(hexc("#9a6a3a"), .7), stroke=4))
    r = rng(seed + 40)                                                       # moss clumps on top
    for i in range(30):
        mx = x - w / 2 + 60 + r.random() * (w - 200); my = y + 6 + 10 * r.random()
        c.drawCircle(mx, my, 16 + 14 * r.random(), P(mixc(hexc("#4f8a3a"), hexc("#9acd5a"), r.random())))
    for i in range(3):                                                       # little mushrooms
        mx = x - w / 2 + 120 + i * 90; my = y + 150
        c.drawRect(skia.Rect.MakeXYWH(mx - 6, my - 30, 12, 34), P(hexc("#f4e8d0")))
        cap = skia.Path(); cap.addArc(skia.Rect.MakeXYWH(mx - 26, my - 52, 52, 44), 180, 180); cap.close()
        c.drawPath(cap, P(hexc("#d8603a"))); c.drawPath(cap, P(EP17_OUT, stroke=4))

def _ep17_bone(c, x0, y0, x1, y1, w=10, col=None, a=1.0):
    col = col or hexc("#f4ecdc")
    c.drawLine(x0, y0, x1, y1, P(alpha(EP17_OUT, a), stroke=w + 6))
    L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L * w * .45, (x1 - x0) / L * w * .45
    knobs = [(x0 + nx, y0 + ny), (x0 - nx, y0 - ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny)]
    for (bx, by) in knobs: c.drawCircle(bx, by, w * .7, P(alpha(EP17_OUT, a)))
    c.drawLine(x0, y0, x1, y1, P(alpha(col, a), stroke=w))
    for (bx, by) in knobs: c.drawCircle(bx, by, w * .5, P(alpha(col, a)))

def ep17_pellet(c, x, y, s, T, rot=0.0, xray=0.0, seed=0, wob=1.0, a=1.0, glow=0.0):
    """EP17 owl pellet: a grey fuzzy oval with a few bone ends poking out. s=1 ~ 300x170 px. xray 0..1 reveals the packed bones + skull."""
    if a <= .01: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        if glow > 0: c.drawOval(skia.Rect.MakeXYWH(-200, -130, 400, 260), P(alpha(hexc("#fff0b0"), .5 * glow), blur=40))
        contact_shadow(c, 0, 80, 300, 40, .4)
        body = blob(0, 0, 150, 84, n=14, wob=.05 * wob, t=T * .5, seed=seed + 1)
        r = rng(seed + 2)
        for i in range(110):                                            # soft fur fuzz around the edge
            ang = 2 * math.pi * r.random(); rr = .95 + .06 * r.random()
            px, py = math.cos(ang) * 150 * rr, math.sin(ang) * 84 * rr
            c.drawLine(px, py, px * 1.04 + 3 * math.sin(T + i), py * 1.06, P(mixc(hexc("#6d6662"), hexc("#b8b0aa"), r.random()), stroke=5))
        shaded(c, body, hexc("#8e8682"), rim=alpha(hexc("#e8e0da"), .9), rim_w=10, gloss=False, outline=EP17_OUT, ow=6)
        for i in range(70):                                             # matted fur texture
            px, py = r.random() * 260 - 130, r.random() * 140 - 70
            if (px / 150) ** 2 + (py / 84) ** 2 < .85:
                ang = r.random() * math.pi
                c.drawLine(px, py, px + 16 * math.cos(ang), py + 16 * math.sin(ang), P(alpha(hexc("#5a5450") if i % 3 else hexc("#b8b0aa"), .7), stroke=4))
        _ep17_bone(c, 90, -40, 168, -84, 10)                            # bones poking out
        _ep17_bone(c, -120, 30, -176, 60, 9)
        c.drawPath(smooth_path([(40, 66), (52, 92), (44, 110)], closed=False), P(hexc("#f4ecdc"), stroke=8))
        if xray > .01:
            with layer_alpha(c, xray):
                c.save(); c.clipPath(body, doAntiAlias=True)
                c.drawPath(body, P(alpha(hexc("#10263a"), .8)))
                c.save(); c.translate(-30, -8); c.rotate(-8)
                from engine import chars as _ch
                _ch.ep17_skull_path_draw(c, .9, glow=.4)
                c.restore()
                for (a0, b0, a1, b1) in ((40, 30, 120, 10), (50, -40, 120, -30), (-110, 40, -40, 56), (-120, -40, -70, -10), (60, 50, 110, 60)):
                    _ep17_bone(c, a0, b0, a1, b1, 8)
                for i in range(5): c.drawPath(smooth_path([(-60 + i * 14, 40), (-50 + i * 14, 62)], closed=False), P(hexc("#f4ecdc"), stroke=5))
                c.restore()
                c.drawPath(body, P(alpha(hexc("#bfefff"), .9), stroke=5))
        c.restore()

def ep17_pellet_open(c, x, y, s, T, k=1.0, seed=0, skull_glow=0.0):
    """the pellet pulled apart on the lab tray: k 0 closed .. 1 the halves slide apart and the bones are laid out in a neat row."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1):
        off = sd * 210 * ease_out(k)
        half = blob(off + sd * 60, -150 * k, 90, 70, n=12, wob=.04, t=T * .3, seed=seed + 4 + sd)
        shaded(c, half, hexc("#8e8682"), rim=alpha(hexc("#e8e0da"), .9), rim_w=8, gloss=False, outline=EP17_OUT, ow=5)
        r = rng(seed + 9 + sd)
        for i in range(30):
            px, py = off + sd * 60 + r.random() * 140 - 70, -150 * k + r.random() * 100 - 50
            c.drawLine(px, py, px + 12, py + 6, P(alpha(hexc("#5a5450"), .6), stroke=4))
    u = ease_out(seg(k, .3, 1))
    bones = [(-260, 90, -170, 90), (-130, 90, -40, 90), (40, 90, 150, 90), (180, 90, 270, 90), (-240, 170, -190, 170), (-150, 170, -100, 170),
             (110, 170, 160, 170), (200, 170, 250, 170)]
    for i, (a0, b0, a1, b1) in enumerate(bones):
        uu = clamp(u * 1.6 - i * .08)
        if uu > 0: _ep17_bone(c, a0 * uu, lerp(-120, b0, uu), a1 * uu, lerp(-120, b1, uu), 17, a=uu)
    for i in range(7):                                                  # ribs
        uu = clamp(u * 1.6 - .5 - i * .03)
        if uu > 0: c.drawPath(smooth_path([(-60 + i * 20, 230), (-54 + i * 20, 262), (-62 + i * 20, 290)], closed=False), P(alpha(hexc("#f4ecdc"), uu), stroke=7))
    su = clamp(u * 1.4 - .2)
    if su > 0:
        c.save(); c.translate(0, lerp(-120, -10, su)); c.rotate(lerp(30, 0, su))
        from engine import chars as _ch
        _ch.ep17_skull_path_draw(c, 1.15 * su, glow=skull_glow)
        c.restore()
    c.restore()

def ep17_magnifier(c, x, y, r, T, draw_inside=None, rot=35, a=1.0):
    """brass field magnifier; draw_inside(c) is called clipped to the lens (the caller handles any zoom)."""
    if a <= .01: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot)
        hl = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(r * .95, -r * .16, r * 1.25, r * .32), r * .12, r * .12)
        c.drawRRect(hl, lin((0, -r * .16), (0, r * .16), [hexc("#8a5a2a"), hexc("#5a3418")])); c.drawRRect(hl, P(EP17_OUT, stroke=6))
        c.restore()
        if draw_inside:
            c.save(); c.clipPath(skia.Path.Circle(x, y, r), doAntiAlias=True); draw_inside(c)
            c.drawCircle(x, y, r, P(alpha(skia.ColorWHITE, .06)))
            c.drawOval(skia.Rect.MakeXYWH(x - r * .6, y - r * .75, r * .7, r * .35), P(alpha(skia.ColorWHITE, .25), blur=10))   # glare
            c.restore()
        c.drawCircle(x, y, r + 10, P(EP17_OUT, stroke=30))
        c.drawCircle(x, y, r + 10, P(hexc("#d9a848"), stroke=20))
        c.drawCircle(x, y, r + 4, P(alpha(hexc("#fff0b8"), .7), stroke=4))

def ep17_clock(c, x, y, R, T, hours, a=1.0, spin=0.0):
    """ranger's pocket clock. hours = time shown (float, can run backwards); spin 0..1 adds motion-trail arcs."""
    if a <= .01: return
    with layer_alpha(c, a):
        c.drawCircle(x, y + R * .12, R * 1.05, P(alpha(skia.ColorBLACK, .35), blur=R * .1))
        c.drawCircle(x, y - R * 1.1, R * .14, P(hexc("#d9a848"))); c.drawCircle(x, y - R * 1.1, R * .14, P(EP17_OUT, stroke=6))
        c.drawCircle(x, y, R * 1.06, lin((x - R, y - R), (x + R, y + R), [hexc("#ffe08a"), hexc("#b07a28")]))
        c.drawCircle(x, y, R * 1.06, P(EP17_OUT, stroke=8))
        c.drawCircle(x, y, R * .92, rad((x - R * .3, y - R * .3), R * 1.3, [hexc("#fffaf0"), hexc("#efe2c8")]))
        for i in range(12):
            an = math.radians(i * 30 - 90); r0 = R * (.74 if i % 3 else .66)
            c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * R * .84, y + math.sin(an) * R * .84, P(EP17_OUT, stroke=R * (.05 if i % 3 == 0 else .025)))
        hm = math.radians((hours % 12) * 30 - 90); mm = math.radians((hours % 1) * 360 - 90)
        if spin > 0:
            for k in range(6):
                m2 = mm + (k + 1) * .14 * spin
                c.drawLine(x, y, x + math.cos(m2) * R * .72, y + math.sin(m2) * R * .72, P(alpha(hexc("#4a7aa8"), .18 * (1 - k / 6)), stroke=R * .05))
        c.drawLine(x, y, x + math.cos(hm) * R * .46, y + math.sin(hm) * R * .46, P(EP17_OUT, stroke=R * .08))
        c.drawLine(x, y, x + math.cos(mm) * R * .74, y + math.sin(mm) * R * .74, P(hexc("#d83a3a"), stroke=R * .045))
        c.drawCircle(x, y, R * .07, P(EP17_OUT))
        c.drawOval(skia.Rect.MakeXYWH(x - R * .6, y - R * .78, R * .7, R * .3), P(alpha(skia.ColorWHITE, .35), blur=8))

def ep17_rewind_arrow(c, x, y, R, T, a=1.0, cw=False):
    """circular arrow around the clock (drawn as a path: Lilita lacks arrow glyphs). cw=False = backwards (rewind)."""
    if a <= .01: return
    ph = (T * (1 if cw else -1) * 220) % 360
    rect = skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R)
    for k in range(2):
        st = ph + k * 180
        p = skia.Path(); p.addArc(rect, st, 120)
        c.drawPath(p, P(alpha(EP17_OUT, a), stroke=34)); c.drawPath(p, P(alpha(hexc("#ffd83a"), a), stroke=20))
        e = math.radians(st if not cw else st + 120)
        tx, ty = x + math.cos(e) * R, y + math.sin(e) * R
        d = -1 if not cw else 1
        tgx, tgy = -math.sin(e) * d, math.cos(e) * d                     # tangent pointing along travel
        hd = skia.Path(); hd.moveTo(tx + tgx * 44, ty + tgy * 44)
        hd.lineTo(tx + math.cos(e) * 34, ty + math.sin(e) * 34); hd.lineTo(tx - math.cos(e) * 34, ty - math.sin(e) * 34); hd.close()
        c.drawPath(hd, P(alpha(hexc("#ffd83a"), a))); c.drawPath(hd, P(alpha(EP17_OUT, a), stroke=6))

def ep17_tray(c, x, y, w, h, T, lamp=1.0):
    """white dissection tray with a measuring grid under a warm lamp pool."""
    contact_shadow(c, x, y + h / 2 + 20, w * 1.05, 60, .5)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 40, 40)
    c.drawRRect(rr, lin((0, y - h / 2), (0, y + h / 2), [hexc("#fbf7ee"), hexc("#e2dccf")])); c.drawRRect(rr, P(EP17_OUT, stroke=8))
    inner = skia.Rect.MakeXYWH(x - w / 2 + 30, y - h / 2 + 30, w - 60, h - 60)
    for i in range(int((w - 60) / 50) + 1):
        c.drawLine(inner.left() + i * 50, inner.top(), inner.left() + i * 50, inner.bottom(), P(alpha(hexc("#7ab0c8"), .35), stroke=2))
    for j in range(int((h - 60) / 50) + 1):
        c.drawLine(inner.left(), inner.top() + j * 50, inner.right(), inner.top() + j * 50, P(alpha(hexc("#7ab0c8"), .35), stroke=2))
    c.drawOval(skia.Rect.MakeXYWH(x - w * .45, y - h * .5, w * .9, h * .9), P(alpha(hexc("#ffd890"), .22 * lamp), blur=60))

def ep17_tweezers(c, x, y, T, rot=-30, pinch=0.0, s=1.0):
    """steel tweezers held by a blue-gloved hand (gloves: pellets can carry germs). Tip at (x,y)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    gap = 14 * (1 - pinch)
    for sd in (-1, 1):
        p = skia.Path(); p.moveTo(0, sd * 2); p.lineTo(360, sd * (gap + 18)); p.lineTo(360, sd * (gap + 4)); p.lineTo(4, sd * 0.5); p.close()
        c.drawPath(p, lin((0, -20), (0, 20), [hexc("#eef2f6"), hexc("#8a96a2")])); c.drawPath(p, P(EP17_OUT, stroke=4))
    glove = blob(420, 0, 120, 90, n=12, wob=.03, t=T, seed=5)
    shaded(c, glove, hexc("#4a9ad8"), rim=alpha(hexc("#c8e8ff"), .9), rim_w=10, outline=EP17_OUT, ow=6)
    for k in range(3):
        f = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(310 + k * 10, -70 + k * 46, 110, 40), 20, 20)
        c.drawRRect(f, P(hexc("#5aa8e2"))); c.drawRRect(f, P(EP17_OUT, stroke=5))
    c.restore()

def ep17_gut(c, T, meal=None, soft=0.0, pack=0.0, glow=0.0, pellet_u=0.0, xs=1.0):
    """GULP-CAM organs inside the owl (owl-local coords): oesophagus from the beak base, glandular stomach (acid glow) and the muscular gizzard.
    meal(c, cx, cy) draws the swallowed prey in the stomach. soft 0..1 = acid bubbles working, pack 0..1 = gizzard squeezes (pulses),
    pellet_u 0..1 = the finished pellet travelling back up the oesophagus (0 = in the gizzard, 1 = at the beak)."""
    gl = hexc("#bfefff")
    c.drawPath(smooth_path([(0, -300), (4, -180), (-4, -60), (0, -10)], closed=False), P(alpha(gl, .5), stroke=44))
    c.drawPath(smooth_path([(0, -300), (4, -180), (-4, -60), (0, -10)], closed=False), P(alpha(hexc("#ff9ab0"), .35), stroke=30))
    st = blob(0, 30, 92, 70, n=12, wob=.04, t=T, seed=2)
    c.drawPath(st, P(alpha(hexc("#ff7aa0"), .35 + .2 * glow))); c.drawPath(st, P(alpha(gl, .8), stroke=5))
    sq = 1 - .14 * pack * (.5 + .5 * math.sin(T * 2 * math.pi * 2.2))
    gz = blob(14, 140, 84 * sq, 66 / sq ** .3, n=12, wob=.03, t=T, seed=4)
    c.drawPath(gz, lin((0, 80), (0, 210), [hexc("#d8605a"), hexc("#8a2a30")]))
    c.drawPath(gz, P(alpha(gl, .9), stroke=6))
    for i in range(4):                                                  # muscle bands
        c.drawPath(smooth_path([(-50 * sq, 100 + i * 22), (14, 96 + i * 22), (76 * sq, 100 + i * 22)], closed=False), P(alpha(hexc("#ffb0a0"), .45), stroke=4))
    if meal: meal(c, 0, 30)
    if soft > 0:
        for i in range(10):
            ph = (T * .9 + i * .1) % 1
            c.drawCircle(-60 + 12 * i, 70 - 90 * ph, (4 + 4 * ph) * soft, P(alpha(hexc("#c8ff7a"), .8 * (1 - ph) * soft), stroke=3))
    c.drawPath(smooth_path([(14, 206), (36, 236), (16, 262)], closed=False), P(alpha(gl, .45), stroke=22))     # intestine

EP17_PAL_LAB = dict(top=hexc("#2a1a12"), mid=hexc("#4a2e1c"), low=hexc("#1a100a"), glow=hexc("#ffcf7a"))
def ep17_lab_bg(c, T, pal=EP17_PAL_LAB, blur=12, desk=1250):
    """field-lab desk at dawn: blurred shelves of jars + window glow behind, warm lamp pool, wooden desk top."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    with blurred(c, blur):
        c.drawRect(skia.Rect.MakeXYWH(620, 180, 360, 520), P(alpha(hexc("#ffd9a0"), .35)))                       # window
        for j in range(3):
            y = 360 + j * 300
            c.drawRect(skia.Rect.MakeXYWH(-20, y, 560, 22), P(hexc("#6a4228")))
            for i in range(5):
                r = rng(500 + j * 10 + i).random(3)
                jx = 30 + i * 105; jh = 110 + 70 * r[0]
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(jx, y - jh, 80, jh), 14, 14),
                            P(alpha(mixc(hexc("#9ad0c0"), hexc("#e8b070"), r[1]), .5)))
        c.drawCircle(860, 760, 420, rad((860, 760), 420, [alpha(pal["glow"], .5), alpha(pal["glow"], 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, desk, W, H - desk), lin((0, desk), (0, H), [hexc("#8a5a34"), hexc("#3a2214")]))
    for i in range(6):
        c.drawPath(smooth_path([(0, desk + 60 + i * 110), (400, desk + 50 + i * 112 + 10 * math.sin(i)), (W, desk + 70 + i * 108)], closed=False),
                   P(alpha(hexc("#2a160c"), .35), stroke=4))
    c.drawLine(0, desk, W, desk, P(alpha(hexc("#ffd9a0"), .5), stroke=4))


# ================================================================== EP18 (eel escape): murky river, X-ray monitor, EXIT sign, stopwatch, tally
EP18_PAL_RIVER = dict(top=hexc("#4a5a2a"), mid=hexc("#2c3a1e"), low=hexc("#141a0e"), glow=hexc("#e8d27a"),
                      weed=hexc("#2f5a34"), weed2=hexc("#4f8a46"), stone=hexc("#3a3428"), mote=hexc("#f0e6b0"))
EP18_PAL_DUSK = dict(EP18_PAL_RIVER, top=hexc("#6a4a3a"), glow=hexc("#ffb070"), mid=hexc("#2e3424"))
EP18_PAL_XRAY = dict(top=hexc("#0a1e36"), mid=hexc("#06142a"), low=hexc("#020812"), glow=hexc("#8fe6ff"))

def ep18_river_bg(c, T, pal, blur=10, cam_x=0.0, cam_y=0.0, bed=1560):
    """3 parallax layers under water: murky gradient + god-rays (blurred far weeds), mid reeds + stones, river bed."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .5, 1]))
    with blurred(c, blur):
        for k in range(5):                                             # slanted light shafts from the surface
            x = 120 + k * 230 + 40 * math.sin(T * .4 + k) - cam_x * .05
            sh = skia.Path(); sh.moveTo(x, -50); sh.lineTo(x + 120, -50); sh.lineTo(x + 360, H); sh.lineTo(x + 160, H); sh.close()
            c.drawPath(sh, P(alpha(pal["glow"], .10 + .05 * math.sin(T * .7 + k * 2)), blur=30))
        for i in range(10):                                            # far weeds
            r = rng(410 + i).random(3)
            x = (r[0] * (W + 300) - 150 - cam_x * .2) % (W + 300) - 150; hgt = 600 + 600 * r[1]
            wp = skia.Path(); wp.moveTo(x, H)
            for j in range(1, 9):
                u = j / 8; wp.lineTo(x + 40 * math.sin(T * 1.1 + u * 3 + i) * u, H - hgt * u)
            c.drawPath(wp, P(alpha(pal["weed"], .5 + .3 * r[2]), stroke=26 + 20 * r[2]))
    for i in range(6):                                                 # mid reeds
        r = rng(510 + i).random(3)
        x = (r[0] * (W + 200) - 100 - cam_x * .5) % (W + 200) - 100; hgt = 380 + 360 * r[1]
        wp = skia.Path(); wp.moveTo(x, bed + 40)
        for j in range(1, 9):
            u = j / 8; wp.lineTo(x + 50 * math.sin(T * 1.4 + u * 3 + i * 2) * u, bed + 40 - hgt * u)
        c.drawPath(wp, P(shade(pal["weed2"], -.2), stroke=22)); c.drawPath(wp, P(alpha(pal["glow"], .25), stroke=5))
    gp = skia.Path(); gp.moveTo(0, bed)
    for k in range(13): gp.lineTo(k * 90, bed - 24 * math.sin(k * 1.7) - cam_y * .1)
    gp.lineTo(W, H); gp.lineTo(0, H); gp.close()
    c.drawPath(gp, lin((0, bed - 30), (0, H), [shade(pal["stone"], .15), pal["low"]]))
    for i in range(9):                                                 # pebbles
        r = rng(610 + i).random(3); px = (r[0] * W - cam_x * .7) % W; py = bed + 40 + 260 * r[1]; pr = 22 + 30 * r[2]
        st = blob(px, py, pr * 1.4, pr, n=8, wob=.1, seed=i); shaded(c, st, pal["stone"], gloss=False)

def ep18_particles(c, T, pal, n=30, seed=7, a=.5):
    """foreground silt specks + a few bubbles."""
    R = rng(seed)
    for i in range(n):
        x = (R.random() * W + T * 14 * (R.random() - .5)) % W; y = (R.random() * H - T * 20 * R.random()) % H; r = 2 + 4 * R.random()
        c.drawCircle(x, y, r, P(alpha(pal.get("mote", skia.ColorWHITE), a * (.4 + .6 * R.random())), blur=1.5))
    bubbles(c, T, (60, 300, 1020, 1800), n=8, seed=seed + 3, a=a * .7, rmax=12, speed=90)

def ep18_xray_bg(c, T, drift=0.0):
    """X-ray monitor field: deep blue with a faint grid and a slow scan bar."""
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .85, [hexc("#12305a"), hexc("#030b18")]))
    off = (drift * 40 + T * 10) % 90
    for i in range(-1, 14): c.drawLine(i * 90 - off, 0, i * 90 - off, H, P(alpha(hexc("#2a6aa0"), .22), stroke=2))
    for j in range(23): c.drawLine(0, j * 90, W, j * 90, P(alpha(hexc("#2a6aa0"), .22), stroke=2))
    yy = (T * 480) % (H + 200) - 100
    c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 70), P(alpha(hexc("#8fe6ff"), .07), blur=24))

def ep18_monitor(c, x, y, w, h, T, draw_inside=None, a=1.0, rec=True, tag="X-RAY"):
    """chunky lab monitor bezel (rounded, dark teal plastic, rim light), screen with scan lines + REC dot + tag."""
    with layer_alpha(c, a):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 14, y - h / 2 + 26, w, h), 46, 46), P(alpha(skia.ColorBLACK, .45), blur=22))
        bez = skia.Path(); bez.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 46, 46))
        shaded(c, bez, hexc("#2a3a40"), rim=hexc("#9fe8ff"), rim_w=8, gloss=False, outline=hexc("#0a1014"), ow=6)
        sr = skia.Rect.MakeXYWH(x - w / 2 + 40, y - h / 2 + 40, w - 80, h - 110)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(sr, 22, 22), doAntiAlias=True)
        c.drawRect(sr, P(hexc("#04101e")))
        if draw_inside: draw_inside(c, sr)
        for j in range(int(sr.top()), int(sr.bottom()), 6): c.drawLine(sr.left(), j, sr.right(), j, P(alpha(skia.ColorBLACK, .18), stroke=2))
        c.drawRect(sr, rad((sr.centerX(), sr.centerY()), max(sr.width(), sr.height()) * .7, [alpha(skia.ColorBLACK, 0), alpha(skia.ColorBLACK, .45)], [.6, 1]))
        c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(sr, 22, 22), P(hexc("#0a1014"), stroke=6))
        if rec:
            on = math.sin(T * 6) > -.3
            c.drawCircle(sr.left() + 44, sr.top() + 44, 14, P(hexc("#ff2d3b") if on else alpha(hexc("#ff2d3b"), .3)))
            text(c, tag, sr.left() + 150, sr.top() + 60, 46, fill=hexc("#8fe6ff"))
        for k in range(3):                                             # knobs on the bottom bezel
            kx = x + w / 2 - 90 - k * 70; ky = y + h / 2 - 36
            c.drawCircle(kx, ky, 18, rad((kx - 5, ky - 5), 20, [hexc("#7a8a90"), hexc("#26343a")])); c.drawCircle(kx, ky, 18, P(hexc("#0a1014"), stroke=3))

def ep18_arrow_path(x0, y0, x1, y1, w=26, head=60):
    """thick arrow shape (drawn as a path: Lilita lacks the glyph)."""
    ang = math.atan2(y1 - y0, x1 - x0); ca, sa = math.cos(ang), math.sin(ang); L = math.hypot(x1 - x0, y1 - y0)
    def T_(u, v): return (x0 + ca * u - sa * v, y0 + sa * u + ca * v)
    p = skia.Path(); pts = [(0, -w / 2), (L - head, -w / 2), (L - head, -head * .7), (L, 0), (L - head, head * .7), (L - head, w / 2), (0, w / 2)]
    p.moveTo(*T_(*pts[0]))
    for q in pts[1:]: p.lineTo(*T_(*q))
    p.close(); return p

def ep18_exit_sign(c, x, y, s, T, lit=1.0, rot=0.0, arrow=-1, a=1.0, word="EXIT"):
    """glowing green EXIT box sign with a drawn arrow (arrow=-1 left, +1 right, 0 none). lit 0..1 powers it up."""
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        flick = 1.0 if lit >= 1 else lit * (.6 + .4 * (math.sin(T * 47) > 0))
        g = hexc("#3dff7a")
        if flick > 0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-190, -80, 380, 160), 30, 30), P(alpha(g, .45 * flick), blur=40))
        box = skia.Path(); box.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-170, -66, 340, 132), 20, 20))
        c.drawPath(box, P(mixc(hexc("#0f3a1e"), hexc("#14b04a"), flick))); c.drawPath(box, P(hexc("#0a1a10"), stroke=8))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-160, -58, 320, 28), 14, 14), P(alpha(skia.ColorWHITE, .18 * flick)))
        tx = 30 if arrow < 0 else (-30 if arrow > 0 else 0)
        text(c, word, tx, 34, 96, fill=mixc(hexc("#6a8a70"), skia.ColorWHITE, flick), sw=8)
        if arrow:
            ax = -110 if arrow < 0 else 110
            ap = ep18_arrow_path(ax - 40 * arrow, 0, ax + 40 * arrow, 0, w=18, head=36)
            c.drawPath(ap, P(mixc(hexc("#6a8a70"), skia.ColorWHITE, flick))); c.drawPath(ap, P(hexc("#0a1a10"), stroke=5))
        c.restore()

def ep18_stopwatch(c, x, y, r, T, sec, a=1.0, run=1.0):
    """mission stopwatch: chrome case, crown button, white face with 60 ticks, red second hand at `sec` seconds."""
    with layer_alpha(c, a):
        c.drawCircle(x + 10, y + 16, r * 1.05, P(alpha(skia.ColorBLACK, .4), blur=14))
        cr = skia.Rect.MakeXYWH(x - r * .18, y - r * 1.32, r * .36, r * .24); c.drawRRect(skia.RRect.MakeRectXY(cr, 8, 8), P(hexc("#c8d0d8")))
        c.drawRRect(skia.RRect.MakeRectXY(cr, 8, 8), P(hexc("#14121c"), stroke=4))
        c.drawRect(skia.Rect.MakeXYWH(x - r * .08, y - r * 1.1, r * .16, r * .14), P(hexc("#8a949c")))
        case = skia.Path(); case.addCircle(x, y, r)
        shaded(c, case, hexc("#b8c2cc"), rim=hexc("#ffffff"), rim_w=8, outline=hexc("#14121c"), ow=6)
        c.drawCircle(x, y, r * .84, rad((x - r * .2, y - r * .3), r, [hexc("#ffffff"), hexc("#dfe6ee")]))
        c.drawCircle(x, y, r * .84, P(hexc("#14121c"), stroke=4))
        for k in range(60):
            an = k / 60 * 2 * math.pi; l = .14 if k % 5 == 0 else .07
            c.drawLine(x + math.sin(an) * r * (.8 - l), y - math.cos(an) * r * (.8 - l), x + math.sin(an) * r * .8, y - math.cos(an) * r * .8,
                       P(hexc("#14121c"), stroke=5 if k % 5 == 0 else 2))
        an = sec / 60 * 2 * math.pi
        ws = skia.Path(); ws.moveTo(x, y); ws.arcTo(skia.Rect.MakeXYWH(x - r * .7, y - r * .7, r * 1.4, r * 1.4), -90, sec / 60 * 360, False); ws.close()
        c.drawPath(ws, P(alpha(hexc("#ff2d3b"), .18)))
        c.drawLine(x - math.sin(an) * r * .15, y + math.cos(an) * r * .15, x + math.sin(an) * r * .74, y - math.cos(an) * r * .74, P(hexc("#ff2d3b"), stroke=7))
        c.drawCircle(x, y, r * .08, P(hexc("#14121c")))

def ep18_tally(c, x, y, T, k=1.0, escaped=9, total=32, cols=8, cell=96, hi=1.0, a=1.0, dim=0.0):
    """32 tiny eel icons in a grid; the first `escaped` turn bright green (hi 0..1), the rest stay dim grey. k = how many shown (0..1)."""
    rows = math.ceil(total / cols); x0 = x - (cols - 1) * cell / 2; y0 = y - (rows - 1) * cell / 2
    with layer_alpha(c, a):
        for i in range(total):
            app = clamp(k * total - i)
            if app <= 0: continue
            cx, cy = x0 + (i % cols) * cell, y0 + (i // cols) * cell
            g = hi if i < escaped else 0.0
            col = mixc(hexc("#5a6068"), hexc("#3dff7a"), g)
            sc = back(app) if app < 1 else 1.0
            if g > .5: cy += 6 * math.sin(T * 7 + i)                      # escapers wriggle
            c.save(); c.translate(cx, cy); c.scale(sc, sc)
            if i >= escaped and dim > 0: c.saveLayerAlpha(None, int(255 * (1 - .65 * dim)))
            ep = skia.Path(); ep.moveTo(-34, 6)
            ep.cubicTo(-18, -14, -2, 18, 14, -2); ep.cubicTo(22, -10, 30, -8, 36, -4)
            c.drawPath(ep, P(hexc("#14121c"), stroke=22)); c.drawPath(ep, P(col, stroke=14))
            c.drawCircle(30, -8, 4, P(hexc("#14121c")))
            if g > .5: c.drawPath(ep, P(alpha(hexc("#3dff7a"), .35 * g), stroke=30, blur=10))
            if i >= escaped and dim > 0: c.restore()
            c.restore()

# ------------------------------------------------------------------ EP19 pill journey (wine-red body tunnels + mission-control HUD)
EP19_PAL_THROAT = dict(top=hexc("#5a0f2a"), mid=hexc("#2a0616"), low=hexc("#12020a"), ring=hexc("#c8385e"), hi=hexc("#ff9ab4"))
EP19_PAL_STOMACH = dict(top=hexc("#6a1a3c"), mid=hexc("#3a0c26"), low=hexc("#1a0414"), ring=hexc("#b8406a"), hi=hexc("#ffb0c8"),
                        acid=hexc("#c8d84a"), acid_d=hexc("#6a7a1a"))
EP19_PAL_GUT = dict(top=hexc("#7a1a40"), mid=hexc("#40102a"), low=hexc("#1c0612"), ring=hexc("#e0507a"), hi=hexc("#ffc0d4"))
EP19_AMBER = hexc("#ffb43a"); EP19_MINT = hexc("#7dffc8"); EP19_NAVY = hexc("#06101e")

def ep19_tunnel(c, T, pal, z=0.0, vp=(540, 860), n=12, squeeze=0.0, blur=6):
    """POV muscle tunnel: ridged rings rushing towards the camera from a vanishing point. z = distance travelled (ring units);
    squeeze 0..1 tightens the far rings (peristalsis wave)."""
    c.drawRect(skia.Rect.MakeWH(W, H), rad(vp, 1500, [pal["low"], pal["mid"], pal["top"]], [0, .35, 1]))
    with blurred(c, blur):
        for i in range(n, 0, -1):
            d = i - (z % 1)                                    # ring depth (1 = closest)
            if d <= .05: continue
            sc = 1.9 / d; sqz = 1 - .35 * squeeze * math.exp(-((d - 3) ** 2) / 2)
            rx, ry = 520 * sc * sqz, 760 * sc * sqz; wob = 10 * sc * math.sin(T * 2 + i + math.floor(z))
            cx, cy = vp[0] + (540 - vp[0]) * (1 - 1 / d) * .4, vp[1] + 60 * (1 - 1 / d)
            r = skia.Rect.MakeLTRB(cx - rx, cy - ry + wob, cx + rx, cy + ry - wob)
            fog = clamp(1.2 - d / n)
            c.drawOval(r, P(alpha(shade(pal["ring"], -.35), .9 * fog), stroke=90 * sc))
            c.drawOval(r, P(alpha(pal["hi"], .32 * fog), stroke=14 * sc, blur=6 * sc))
    c.drawCircle(*vp, 140, P(alpha(pal["low"], .9), blur=60))

def ep19_oesophagus(c, T, wave, cap_y, a=1.0, x=540, y0=-200, y1=2100, w=330):
    """cut-away oesophagus (vertical muscular tube); wave = y of the squeezing ring (peristalsis), drawn above the capsule."""
    C = EP19_PAL_THROAT
    c.drawRect(skia.Rect.MakeLTRB(-2000, y0 - 400, W + 2000, y1 + 400), lin((0, y0), (0, y1), [hexc("#2a0a1e"), hexc("#14040e")]))
    with blurred(c, 10):                                          # back layer: ribs / soft tissue
        for k in range(12):
            yy = y0 + (k * 300 + T * 40) % (y1 - y0)
            c.drawOval(skia.Rect.MakeXYWH(-200, yy, 1480, 140), P(alpha(hexc("#4a1430"), .5)))
    def half_w(y):
        d = (y - wave) / 170.0
        return w * .5 * (1 - .5 * math.exp(-d * d)) + (w * .18 * math.exp(-((y - cap_y) / 260) ** 2) if cap_y is not None else 0)
    ys = [y0 + (y1 - y0) * i / 60 for i in range(61)]
    left = [(x - half_w(y) - 70, y) for y in ys]; right = [(x + half_w(y) + 70, y) for y in ys[::-1]]
    wall = smooth_path(left + right, closed=True, tension=.3)
    c.drawPath(wall, lin((x - 300, 0), (x + 300, 0), [hexc("#b8304e"), hexc("#ff7a96"), hexc("#b8304e")]))
    c.drawPath(wall, P(hexc("#3a0a1e"), stroke=10))
    lum = smooth_path([(x - half_w(y), y) for y in ys] + [(x + half_w(y), y) for y in ys[::-1]], closed=True, tension=.3)
    c.drawPath(lum, lin((x - 160, 0), (x + 160, 0), [hexc("#5a1028"), hexc("#7a1e3a"), hexc("#5a1028")]))
    c.save(); c.clipPath(wall, doAntiAlias=True)
    for k in range(16):                                           # circular muscle bands
        yy = y0 + k * (y1 - y0) / 16
        c.drawLine(x - 400, yy, x + 400, yy + 20, P(alpha(hexc("#ffc0d0"), .16), stroke=10))
    c.restore()

def ep19_stomach_bg(c, T, slosh=0.0, pool_y=1250, blur=10, acid_a=1.0):
    """inside the stomach: wine-red chamber, soft rugae folds, a churning acid pool with fizz."""
    C = EP19_PAL_STOMACH
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 700), 1400, [C["top"], C["mid"], C["low"]], [0, .5, 1]))
    with blurred(c, blur):
        for k in range(9):                                        # rugae (folds)
            yy = 220 + k * 150; ph = T * .8 + k
            pts = [(-60 + 150 * i, yy + 40 * math.sin(ph + i * .9)) for i in range(9)]
            c.drawPath(smooth_path(pts, closed=False), P(alpha(C["ring"], .55), stroke=46))
            c.drawPath(smooth_path(pts, closed=False), P(alpha(C["hi"], .18), stroke=10))
    # acid pool
    top = [(x, pool_y + 22 * math.sin(T * 2.2 + x / 140) * (1 + slosh) + 30 * slosh * math.sin(x / 300 - T * 3)) for x in range(-40, W + 81, 60)]
    p = smooth_path(top + [(W + 80, H + 40), (-40, H + 40)], closed=True, tension=.4)
    with layer_alpha(c, acid_a):
        c.drawPath(p, lin((0, pool_y - 40), (0, H), [alpha(C["acid"], .85), alpha(C["acid_d"], .95)]))
        c.drawPath(smooth_path(top, closed=False), P(alpha(hexc("#f4ffb0"), .7), stroke=8))

def ep19_gut_bg(c, T, flow=0.0, blur=10, lit=0.0):
    """small intestine: rose velvet tunnel walls (circular folds) receding to the centre."""
    C = EP19_PAL_GUT
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 860), 1500, [C["low"], C["mid"], C["top"]], [0, .45, 1]))
    with blurred(c, blur):
        for i in range(10, 0, -1):
            d = i - (flow % 1); sc = 1.7 / max(d, .1)
            r = skia.Rect.MakeLTRB(540 - 560 * sc, 860 - 700 * sc, 540 + 560 * sc, 860 + 700 * sc)
            c.drawOval(r, P(alpha(C["ring"], .5 * clamp(1.2 - d / 10)), stroke=70 * sc))
            # velvet fringe on each fold
            for k in range(28):
                an = k / 28 * 2 * math.pi
                c.drawCircle(540 + 560 * sc * math.cos(an), 860 + 700 * sc * math.sin(an), 16 * sc, P(alpha(C["hi"], .22 * clamp(1.2 - d / 10))))
    if lit > 0: c.drawCircle(540, 860, 700, P(alpha(EP19_MINT, .12 * lit), blur=120))

def ep19_hud(c, T, cam_a=1.0, depth=None, absorbed=None, stage=0, a=1.0, rec=True):
    """mission-control overlay: GULP-CAM tag (top-left, below the 150 px safe line), checkpoint chips down the left edge
    (stage 0 throat, 1 stomach, 2 intestine, 3 liver, 4 body), optional depth readout and absorbed gauge."""
    if a <= 0: return
    with layer_alpha(c, a):
        # corner brackets
        for (x, y, sx, sy) in ((40, 170, 1, 1), (1040, 170, -1, 1), (40, 1480, 1, -1), (1040, 1480, -1, -1)):
            c.drawLine(x, y, x + 70 * sx, y, P(alpha(EP19_AMBER, .8), stroke=6)); c.drawLine(x, y, x, y + 70 * sy, P(alpha(EP19_AMBER, .8), stroke=6))
        if cam_a > 0:
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(70, 196, 380, 92), 22, 22)
            c.drawRRect(r, P(alpha(EP19_NAVY, .8 * cam_a))); c.drawRRect(r, P(alpha(EP19_AMBER, cam_a), stroke=5))
            if rec: c.drawCircle(112, 242, 14, P(alpha(hexc("#ff2d3b"), cam_a * (.5 + .5 * (math.sin(T * 9) > 0)))))
            text(c, "GULP-CAM", 280, 270, 70, fill=EP19_AMBER, a=cam_a)
        # checkpoint chips (icons only, no words)
        for i in range(5):
            y = 560 + i * 120; on = i == stage; done = i < stage
            col = EP19_AMBER if on else (EP19_MINT if done else hexc("#4a5468"))
            c.drawCircle(78, y, 30 if on else 22, P(alpha(EP19_NAVY, .85)))
            c.drawCircle(78, y, 30 if on else 22, P(col, stroke=6))
            if on: c.drawCircle(78, y, 42 + 6 * math.sin(T * 6), P(alpha(EP19_AMBER, .4), stroke=4))
            if done: c.drawPath(_ep19_tick(78, y, 12), P(EP19_MINT, stroke=6))
            if i < 4: c.drawLine(78, y + (30 if on else 22), 78, y + 120 - 22, P(alpha(col, .6), stroke=4))
        if depth is not None:                                     # spinning depth readout (numbers only)
            text(c, f"{depth:05.1f}", 930, 270, 60, fill=EP19_MINT, a=1)
            for k in range(9):
                yy = 330 + ((k * 40 + depth * 30) % 360)
                c.drawLine(990, yy, 1030 - 18 * (k % 2), yy, P(alpha(EP19_MINT, .6), stroke=4))
        if absorbed is not None:
            ep19_gauge(c, 870, 400, 110, absorbed, T)

def _ep19_tick(x, y, r):
    p = skia.Path(); p.moveTo(x - r, y); p.lineTo(x - r * .3, y + r * .7); p.lineTo(x + r, y - r * .8); return p

def ep19_gauge(c, x, y, r, v, T, a=1.0):
    """half-moon dial; v 0..1 (needle jitters a little)."""
    with layer_alpha(c, a):
        c.drawCircle(x, y, r + 16, P(alpha(EP19_NAVY, .85)))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 180, 180)
        c.drawPath(arc, P(hexc("#33405a"), stroke=22))
        a1 = skia.Path(); a1.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 180, max(1, 180 * clamp(v)))
        c.drawPath(a1, P(EP19_MINT, stroke=22))
        an = math.pi * (1 + clamp(v + .01 * math.sin(T * 23)))
        c.drawLine(x, y, x + math.cos(an) * r * .9, y + math.sin(an) * r * .9, P(EP19_AMBER, stroke=9))
        c.drawCircle(x, y, 14, P(EP19_AMBER)); c.drawCircle(x, y, r + 16, P(EP19_AMBER, stroke=5))

def ep19_torso_path(x, y, s):
    """simple body silhouette (head + torso) for the route map, origin = sternum."""
    p = skia.Path()
    p.addCircle(x, y - 520 * s, 120 * s)
    t = skia.Path(); t.moveTo(x - 80 * s, y - 400 * s); t.lineTo(x + 80 * s, y - 400 * s); t.cubicTo(x + 300 * s, y - 360 * s, x + 330 * s, y - 250 * s, x + 320 * s, y + 150 * s)
    t.cubicTo(x + 310 * s, y + 420 * s, x + 220 * s, y + 560 * s, x, y + 580 * s); t.cubicTo(x - 220 * s, y + 560 * s, x - 310 * s, y + 420 * s, x - 320 * s, y + 150 * s)
    t.cubicTo(x - 330 * s, y - 250 * s, x - 300 * s, y - 360 * s, x - 80 * s, y - 400 * s); t.close()
    p.addPath(t); return p

def ep19_route_pts(x, y, s):
    """route nodes on the body map: mouth, stomach, intestine coil, portal -> liver, heart, then the body."""
    return dict(mouth=(x, y - 470 * s), throat=(x, y - 260 * s), stomach=(x + 90 * s, y + 20 * s), gut=(x - 10 * s, y + 280 * s),
                liver=(x - 150 * s, y - 60 * s), heart=(x + 40 * s, y - 230 * s))

def ep19_body_map(c, x, y, s, T, k_route=1.0, liver_hi=0.0, spread=0.0, a=1.0, gut_hi=0.0, show_liver=1.0):
    """telemetry screen: navy grid, mint torso outline, organ outlines, the capsule's route as an amber trace (k_route 0..1),
    spread 0..1 = blood network lighting up through the whole body."""
    with layer_alpha(c, a):
        c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, W + 1500, H + 1500), rad((540, 900), 1300, [hexc("#0e2236"), EP19_NAVY]))
        for gx in range(-900, W + 901, 90): c.drawLine(gx, -900, gx, H + 900, P(alpha(EP19_MINT, .07), stroke=2))
        for gy in range(-900, H + 901, 90): c.drawLine(-900, gy, W + 900, gy, P(alpha(EP19_MINT, .07), stroke=2))
        tor = ep19_torso_path(x, y, s)
        c.drawPath(tor, P(alpha(EP19_MINT, .08)))
        c.drawPath(tor, P(alpha(EP19_MINT, .25), stroke=26, blur=10)); c.drawPath(tor, P(EP19_MINT, stroke=6))
        R = ep19_route_pts(x, y, s)
        if spread > 0:                                            # blood network: curved vessels from the heart to head, arms, belly, legs
            c.save(); c.clipPath(tor, doAntiAlias=True)
            x0, y0 = R["heart"]
            ends = [(x, y - 560 * s), (x - 300 * s, y - 330 * s), (x + 300 * s, y - 330 * s), (x - 310 * s, y + 160 * s), (x + 310 * s, y + 160 * s),
                    (x - 170 * s, y + 560 * s), (x + 170 * s, y + 560 * s), (x, y + 420 * s)]
            for i, (x1, y1) in enumerate(ends):
                mx, my = (x0 + x1) / 2 + 60 * s * math.sin(i * 2.1), (y0 + y1) / 2 + 40 * s * math.cos(i * 1.7)
                vp_ = smooth_path([(x0, y0), (mx, my), (x1, y1)], closed=False); me_ = skia.PathMeasure(vp_, False); Lv = me_.getLength()
                d_ = skia.Path(); me_.getSegment(0, Lv * clamp(spread * 1.2), d_, True)
                c.drawPath(d_, P(alpha(hexc("#ff5a7a"), .3), stroke=22 * s, blur=8)); c.drawPath(d_, P(alpha(hexc("#ff6a88"), .9), stroke=7 * s + 2))
                for q in range(3):
                    u = ((T * .6 + q / 3 + i * .13) % 1) * clamp(spread * 1.2)
                    ok_, pos_, _ = _pm_pos(me_, Lv * u)
                    if ok_: ep19_particle_dot(c, pos_.x(), pos_.y(), 8 * s + 3, a=clamp(spread * 2))
            c.restore()
        # organs
        st = skia.Path(); sx, sy = R["stomach"]
        st.addOval(skia.Rect.MakeXYWH(sx - 110 * s, sy - 80 * s, 220 * s, 150 * s))
        c.drawPath(st, P(alpha(hexc("#ff7a9a"), .25))); c.drawPath(st, P(hexc("#ff7a9a"), stroke=5))
        gx_, gy_ = R["gut"]; coil = [(gx_ + 170 * s * math.cos(t_) * (1 - t_ / 30), gy_ + 110 * s * math.sin(t_) * (1 - t_ / 30)) for t_ in [i * .35 for i in range(40)]]
        c.drawPath(smooth_path(coil, closed=False), P(alpha(hexc("#ff9ab4"), .5 + .5 * gut_hi), stroke=14 * s + 4))
        lx, ly = R["liver"]
        if show_liver > 0:
            with layer_alpha(c, show_liver):
                c.save(); c.translate(lx, ly); c.scale(.42 * s, .42 * s)
                lp = __import__("engine.chars", fromlist=["x"]).ep19_liver_path()
                c.drawPath(lp, P(alpha(hexc("#c86a80"), .25 + .5 * liver_hi))); c.drawPath(lp, P(hexc("#e08aa0"), stroke=12 / s))
                if liver_hi > 0: c.drawPath(lp, P(alpha(EP19_AMBER, .8 * liver_hi), stroke=30 / s, blur=10))
                c.restore()
        c.drawCircle(*R["heart"], 34 * s, P(alpha(hexc("#ff4a6a"), .7)))
        # route trace: mouth -> throat -> stomach -> gut -> (portal) liver -> heart
        pts = [R["mouth"], R["throat"], R["stomach"], R["gut"], (lx + 60 * s, ly + 120 * s), R["liver"], R["heart"]]
        path = smooth_path(pts, closed=False, tension=.4); me = skia.PathMeasure(path, False); Lt = me.getLength()
        dst = skia.Path(); me.getSegment(0, Lt * clamp(k_route), dst, True)
        c.drawPath(dst, P(alpha(EP19_AMBER, .35), stroke=30, blur=10)); c.drawPath(dst, P(EP19_AMBER, stroke=10))
        ok, pos, tan = _pm_pos(me, Lt * clamp(k_route))
        if ok and k_route > 0: c.drawCircle(pos.x(), pos.y(), 18 + 4 * math.sin(T * 8), P(skia.ColorWHITE)); c.drawCircle(pos.x(), pos.y(), 30, P(alpha(EP19_AMBER, .5), stroke=5))
        return R

def _pm_pos(me, d):
    try:
        r = me.getPosTan(d)
        if isinstance(r, tuple) and len(r) == 3: return r
        return True, r[0], r[1]
    except Exception:
        return False, None, None

def ep19_particle_dot(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r * 2, P(alpha(EP19_MINT, .3 * a), blur=r)); c.drawCircle(x, y, r, P(alpha(EP19_MINT, a)))

def ep19_floor_grid(c, x, y, k, T, cell=74, cols=6, rows=5, a=1.0):
    """'30 m2' floor plan: square-metre tiles flipping in one by one (k 0..1), cols x rows = 30 tiles."""
    n = cols * rows; shown = k * n
    w, h = cols * cell, rows * cell; x0, y0 = x - w / 2, y - h / 2
    with layer_alpha(c, a):
        c.drawRect(skia.Rect.MakeXYWH(x0 - 14, y0 - 14, w + 28, h + 28), P(alpha(EP19_NAVY, .8)))
        for i in range(n):
            u = clamp(shown - i)
            if u <= 0: continue
            cx, cy = x0 + (i % cols) * cell + cell / 2, y0 + (i // cols) * cell + cell / 2
            sc = back(u) * .5
            r = skia.Rect.MakeLTRB(cx - cell * sc + 4, cy - cell * sc + 4, cx + cell * sc - 4, cy + cell * sc - 4)
            c.drawRect(r, lin((cx, cy - cell / 2), (cx, cy + cell / 2), [hexc("#ff9ab4"), hexc("#c83a64")]))
            for j in range(3):                                    # velvet dots on each tile
                c.drawCircle(cx - cell * .22 + j * cell * .22, cy + 4 * math.sin(T * 3 + i + j), 6 * sc * 2, P(alpha(hexc("#ffd0dc"), .7)))
            c.drawRect(r, P(hexc("#3a0a1e"), stroke=4))
        c.drawRect(skia.Rect.MakeXYWH(x0 - 14, y0 - 14, w + 28, h + 28), P(EP19_AMBER, stroke=6))


# ================================================================== EP20 seaside night court (myth trial: could a whale swallow you?)
EP20_OCEAN = dict(top=hexc("#0f5a74"), mid=hexc("#083247"), low=hexc("#03121f"), ray=hexc("#9ff0ff"))
EP20_DEEP = dict(top=hexc("#1a2a5a"), mid=hexc("#0c1538"), low=hexc("#04061a"), ray=hexc("#a8b8ff"))
EP20_WOOD = hexc("#6a3e22"); EP20_LAMP = hexc("#ffc46a"); EP20_TAG = hexc("#e9d3a0"); EP20_INK = hexc("#e0283a")

def ep20_ocean_bg(c, T, pal=EP20_OCEAN, blur=10, cam_x=0.0, cam_y=0.0, rays=1.0):
    """Ocean: gradient + slanting light rays + blurred far-off whale-ish shapes and kelp strands (3 parallax layers via cam)."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .45, 1]))
    with blurred(c, blur):
        for k in range(6):
            x0 = 80 + k * 190 + 40 * math.sin(T * .4 + k) - cam_x * .2
            p = skia.Path(); p.moveTo(x0, -50); p.lineTo(x0 + 90, -50); p.lineTo(x0 + 380, H); p.lineTo(x0 + 220, H); p.close()
            c.drawPath(p, P(alpha(pal["ray"], .07 * rays)))
        for k in range(4):
            bx = (k * 380 - cam_x * .35 + T * 14) % 1500 - 200; by = 520 + k * 330 - cam_y * .3
            c.drawOval(skia.Rect.MakeXYWH(bx, by, 300, 70), P(alpha(shade(pal["mid"], .2), .5)))
    with blurred(c, max(2, blur * .5)):
        for k in range(5):
            kx = (k * 260 + 60 - cam_x * .6) % 1300 - 100
            pts = [(kx + 26 * math.sin(T * 1.1 + k + i * .6), H + 40 - i * 110) for i in range(7)]
            c.drawPath(smooth_path(pts, closed=False), P(alpha(hexc("#0d3a2a"), .7), stroke=26))

def ep20_court_bg(c, T, blur=8, lamp=1.0, rain=1.0, cam_x=0.0):
    """Small seaside night court: walnut panels, tall arched window with rain and blurred harbour lights, a warm lamp glow."""
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [hexc("#2a1810"), hexc("#1a0e08"), hexc("#0c0604")]))
    wx, wy, ww, wh = 300 - cam_x * .3, 260, 480, 900
    win = skia.Path(); win.addRect(skia.Rect.MakeXYWH(wx, wy + ww / 2, ww, wh - ww / 2)); win.addOval(skia.Rect.MakeXYWH(wx, wy, ww, ww))
    c.save(); c.clipPath(win, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(wx, wy, ww, wh), lin((0, wy), (0, wy + wh), [hexc("#0a2540"), hexc("#123a5a"), hexc("#06121e")]))
    with blurred(c, blur):
        for k in range(9):
            c.drawCircle(wx + 30 + k * 55, wy + wh * .72 + 20 * math.sin(k * 2.1), 10 + 4 * (k % 3), P(alpha(hexc("#ffcf7a") if k % 3 else hexc("#ff7a5a"), .8)))
        c.drawRect(skia.Rect.MakeXYWH(wx, wy + wh * .78, ww, wh * .22), P(alpha(hexc("#04101c"), .9)))
    R = rng(7)
    for k in range(40):                                          # rain streaks on the glass
        rx = wx + R.uniform(0, ww); ry = (R.uniform(0, wh) + T * 600 * R.uniform(.6, 1.2)) % wh + wy
        c.drawLine(rx, ry, rx - 4, ry + 26, P(alpha(hexc("#bfe6ff"), .35 * rain), stroke=2))
    c.restore()
    c.drawPath(win, P(EP20_WOOD, stroke=26)); c.drawLine(wx + ww / 2, wy, wx + ww / 2, wy + wh, P(EP20_WOOD, stroke=14))
    c.drawLine(wx, wy + wh * .55, wx + ww, wy + wh * .55, P(EP20_WOOD, stroke=14))
    for k in range(4):                                           # wainscot panels
        r = skia.Rect.MakeXYWH(40 + k * 260, 1250, 220, 500)
        c.drawRoundRect(r, 10, 10, P(shade(EP20_WOOD, -.25))); c.drawRoundRect(r, 10, 10, P(shade(EP20_WOOD, .2), stroke=5))
    c.drawRect(skia.Rect.MakeXYWH(0, 1220, W, 30), P(shade(EP20_WOOD, .15)))
    c.drawCircle(880, 640, 520, P(alpha(EP20_LAMP, .16 * lamp), blur=160))

def ep20_bench(c, y, T, a=1.0):
    """The judge's desk front edge (foreground layer) at height y."""
    with layer_alpha(c, a):
        r = skia.Rect.MakeXYWH(-20, y, W + 40, H - y + 40)
        c.drawRect(r, lin((0, y), (0, H), [shade(EP20_WOOD, .25), EP20_WOOD, shade(EP20_WOOD, -.5)]))
        c.drawRect(skia.Rect.MakeXYWH(-20, y, W + 40, 22), P(shade(EP20_WOOD, .45)))
        for k in range(6):
            c.drawLine(0, y + 60 + k * 70, W, y + 50 + k * 72 + 10 * math.sin(k), P(alpha(shade(EP20_WOOD, -.3), .35), stroke=3))

def ep20_gavel(c, x, y, s, T, lift=0.0, a=1.0, block=True):
    """Wooden gavel + round sound block. lift 0..1 raises the gavel (0 = resting on the block, the moment of the rap)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    with layer_alpha(c, a):
        if block:
            c.drawOval(skia.Rect.MakeXYWH(-130, 40, 260, 60), P(alpha(skia.ColorBLACK, .4), blur=14))
            br = skia.Rect.MakeXYWH(-120, 10, 240, 60); c.drawRoundRect(br, 26, 26, P(shade(EP20_WOOD, -.1)))
            c.drawOval(skia.Rect.MakeXYWH(-120, -10, 240, 50), P(shade(EP20_WOOD, .25))); c.drawOval(skia.Rect.MakeXYWH(-120, -10, 240, 50), P(hexc("#1a0c06"), stroke=5))
        c.save(); c.translate(300, -60); c.rotate(48 * lift + 4)          # pivot at the hand end; head swings up/down
        hr = skia.Rect.MakeXYWH(-300, -12, 300, 24); c.drawRoundRect(hr, 12, 12, P(hexc("#a0663a"))); c.drawRoundRect(hr, 12, 12, P(hexc("#1a0c06"), stroke=5))
        hd = skia.Rect.MakeXYWH(-360, -40, 120, 110); c.drawRoundRect(hd, 22, 22, lin((-360, 0), (-240, 0), [hexc("#c88a52"), hexc("#7a4824")]))
        for xx in (-335, -265): c.drawLine(xx, -40, xx, 70, P(hexc("#e8c070"), stroke=8))
        c.drawRoundRect(hd, 22, 22, P(hexc("#1a0c06"), stroke=6))
        c.restore()
    c.restore()

def ep20_tag(c, x, y, s, T, word="EXHIBIT 1", rot=-8, a=1.0, swing=1.0):
    """Manila evidence tag on a string, gently swinging, with a stencil word."""
    c.save(); c.translate(x, y); c.rotate(rot + 4 * swing * math.sin(T * 2.1)); c.scale(s, s)
    with layer_alpha(c, a):
        c.drawLine(0, -170, 0, -40, P(hexc("#e8e0c8"), stroke=4))
        tg = _ep20p([(-200, -40), (180, -40), (230, 10), (230, 110), (-200, 110)])
        c.drawPath(tg, P(alpha(skia.ColorBLACK, .4), blur=12)); c.drawPath(tg, lin((0, -40), (0, 110), [EP20_TAG, shade(EP20_TAG, -.15)]))
        c.drawPath(tg, P(hexc("#3a2a14"), stroke=5)); c.drawCircle(190, 10, 13, P(hexc("#3a2a14"))); c.drawCircle(190, 10, 7, P(EP20_TAG))
        text(c, word, 0, 60, 74, fill=hexc("#2a1a0a"), stroke=None, shadow=False)
    c.restore()

def _ep20p(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p

def ep20_stamp(c, x, y, s, T, t0, word="MYTH", rot=-12, a=1.0):
    """Rubber-stamp ink mark: slams in big and settles (scale 2.2 -> 1), rough inky double border, slightly patchy ink."""
    if T < t0: return
    u = T - t0; sc = s * (1 + 1.2 * (1 - ease_out(clamp(u / .16)))) if u < .16 else s * (1 + .06 * math.exp(-u * 10) * math.sin(u * 40))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    with layer_alpha(c, a * clamp(u / .06)):
        f = font(200, "Bangers-Regular.ttf"); w = f.measureText(word) + 90; h = 230
        r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.drawRoundRect(r, 30, 30, P(alpha(EP20_INK, .92), stroke=22)); c.drawRoundRect(r.makeInset(30, 30), 18, 18, P(alpha(EP20_INK, .9), stroke=8))
        text(c, word, 0, 72, 200, fill=EP20_INK, stroke=None, shadow=False, name="Bangers-Regular.ttf")
        R = rng(9)
        for k in range(60):                                       # ink gaps (paper showing through)
            c.drawCircle(R.uniform(-w / 2, w / 2), R.uniform(-h / 2, h / 2), R.uniform(2, 7), P(alpha(hexc("#f4ead2"), .55)))
    c.restore()

def ep20_file(c, x, y, s, T, open_=0.0, title="CASE FILE", a=1.0, rot=0.0, draw_page=None):
    """Manila case folder; open_ 0..1 swings the cover up to show a page (draw_page(c) in folder-local coords, page 560x700 at 0,0 centre)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    with layer_alpha(c, a):
        back = skia.Rect.MakeXYWH(-320, -400, 640, 800)
        c.drawRoundRect(back.makeOffset(10, 18), 20, 20, P(alpha(skia.ColorBLACK, .45), blur=20))
        c.drawRoundRect(back, 20, 20, P(shade(EP20_TAG, -.12))); c.drawRoundRect(skia.Rect.MakeXYWH(-320, -440, 240, 60), 14, 14, P(shade(EP20_TAG, -.12)))
        pg = skia.Rect.MakeXYWH(-280, -360, 560, 720); c.drawRect(pg, P(hexc("#fbf6ea")))
        for k in range(10): c.drawLine(-240, -260 + k * 60, 240, -260 + k * 60, P(alpha(hexc("#9ab8d8"), .5), stroke=3))
        if draw_page: draw_page(c)
        if open_ < 1:
            c.save(); c.translate(0, -400); c.scale(1, max(.02, math.cos(open_ * math.pi / 2)) * (1 if open_ < .999 else 0)); c.translate(0, 400)
            fr = skia.Rect.MakeXYWH(-320, -400, 640, 800); c.drawRoundRect(fr, 20, 20, lin((0, -400), (0, 400), [EP20_TAG, shade(EP20_TAG, -.18)]))
            c.drawRoundRect(fr, 20, 20, P(hexc("#3a2a14"), stroke=6)); text(c, title, 0, 0, 90, fill=hexc("#3a2a14"), stroke=None, shadow=False)
            c.restore()
        c.drawRoundRect(back, 20, 20, P(hexc("#3a2a14"), stroke=6))
    c.restore()

def ep20_fist(c, x, y, s, T, a=1.0, col=None):
    """Simple clenched fist icon (side-on), skin tone with outline: knuckle bumps, thumb wrapped over."""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = col or hexc("#f2c29a")
    with layer_alpha(c, a):
        wr = skia.Rect.MakeXYWH(-60, 60, 120, 120); c.drawRect(wr, P(shade(col, -.1))); c.drawRect(wr, P(EP20_OUT_P(), stroke=6))
        palm = skia.Rect.MakeXYWH(-95, -80, 190, 160)
        c.drawRoundRect(palm, 50, 50, rad((-30, -40), 200, [shade(col, .2), col, shade(col, -.25)])); c.drawRoundRect(palm, 50, 50, P(EP20_OUT_P(), stroke=7))
        for k in range(4):
            kx = -70 + k * 47; c.drawLine(kx + 23, -78, kx + 23, 0, P(alpha(EP20_OUT_P(), .6), stroke=4))
            c.drawCircle(kx + 23, -70, 22, P(shade(col, .08))); c.drawCircle(kx + 23, -70, 22, P(EP20_OUT_P(), stroke=5))
        th = skia.Rect.MakeXYWH(-90, 0, 150, 48); c.drawRoundRect(th, 24, 24, P(shade(col, .05))); c.drawRoundRect(th, 24, 24, P(EP20_OUT_P(), stroke=6))
    c.restore()

def EP20_OUT_P(): return hexc("#2a1410")

def ep20_timer(c, x, y, r, T, frac, a=1.0, col=None):
    """Simple pocket-timer ring: a filling arc for elapsed fraction + a tick hand."""
    col = col or hexc("#7fe3ff")
    with layer_alpha(c, a):
        c.drawCircle(x, y, r + 14, P(hexc("#0b1522"))); c.drawCircle(x, y, r, P(alpha(hexc("#ffffff"), .12)))
        c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 360 * clamp(frac), False, P(col, stroke=r * .24, cap=skia.Paint.kButt_Cap))
        an = math.radians(-90 + 360 * frac); c.drawLine(x, y, x + math.cos(an) * r * .8, y + math.sin(an) * r * .8, P(skia.ColorWHITE, stroke=8))
        c.drawCircle(x, y, 12, P(skia.ColorWHITE)); c.drawCircle(x, y - r - 26, 18, P(hexc("#0b1522")))

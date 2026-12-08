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

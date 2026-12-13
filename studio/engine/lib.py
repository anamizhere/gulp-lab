"""Gulp Lab v2 drawing library (skia-python). Everything is a pure function of time T (seconds)."""
import math, os, functools, contextlib
import numpy as np
import skia

W, H, FPS = (1920, 1080, 30) if os.environ.get("GULP_FMT") == "16x9" else (1080, 1920, 30)   # LONG videos: GULP_FMT=16x9
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(HERE, "assets", "fonts")

# ---------- maths / easing ----------
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, t): return a + (b - a) * t
def seg(t, a, b):
    """0..1 progress of t through [a,b]."""
    return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_in(x): x = clamp(x); return x * x * x
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x, s=1.70158):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def elastic(x):
    x = clamp(x)
    if x in (0, 1): return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * math.pi / 3)) + 1
def pulse(t, t0, dur):
    """0→1→0 bump centred at t0 with width dur."""
    x = (t - t0) / dur
    return math.exp(-x * x * 4)
def wobble(t, freq=1.0, phase=0.0): return math.sin(2 * math.pi * (freq * t + phase))
def noise1(t, seed=0):
    """smooth deterministic 1D noise in [-1,1]."""
    i = math.floor(t); f = t - i
    def h(n): return (math.sin((n + seed * 57.13) * 127.1) * 43758.5453) % 1 * 2 - 1
    u = f * f * (3 - 2 * f)
    return lerp(h(i), h(i + 1), u)
def rng(seed): return np.random.default_rng(seed)

# ---------- colour ----------
def hexc(h, a=1.0):
    h = h.lstrip("#"); r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.Color(r, g, b, int(255 * clamp(a)))
def mixc(c1, c2, t):
    t = clamp(t)
    return skia.ColorSetARGB(
        int(lerp(skia.ColorGetA(c1), skia.ColorGetA(c2), t)), int(lerp(skia.ColorGetR(c1), skia.ColorGetR(c2), t)),
        int(lerp(skia.ColorGetG(c1), skia.ColorGetG(c2), t)), int(lerp(skia.ColorGetB(c1), skia.ColorGetB(c2), t)))
def alpha(c, a): return skia.ColorSetA(c, int(clamp(a) * 255))
def shade(c, k):
    """k<0 darker, k>0 lighter."""
    return mixc(c, skia.ColorBLACK if k < 0 else skia.ColorWHITE, abs(k))

# ---------- paints ----------
def P(color=skia.ColorWHITE, stroke=None, aa=True, blur=0, cap=skia.Paint.kRound_Cap):
    p = skia.Paint(AntiAlias=aa, Color=color)
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def lin(p0, p1, colors, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], colors, pos)); return p
def rad(c, r, colors, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(*c), max(r, 1), colors, pos)); return p

# ---------- paths ----------
def smooth_path(pts, closed=True, tension=0.5):
    """Catmull-Rom through points -> cubic path."""
    p = skia.Path(); n = len(pts)
    if n < 2: return p
    p.moveTo(*pts[0])
    rng_ = range(n if closed else n - 1)
    for i in rng_:
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[0]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else pts[-1]
        k = tension / 3 * 2
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 2, p1[1] + (p2[1] - p0[1]) * k / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 2, p2[1] - (p3[1] - p1[1]) * k / 2)
        p.cubicTo(*c1, *c2, *p2)
    if closed: p.close()
    return p
def blob(cx, cy, rx, ry, n=12, wob=0.0, t=0.0, seed=0, rot=0.0):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + wob * noise1(t * 1.3 + i * 0.77, seed)
        x, y = math.cos(a) * rx * k, math.sin(a) * ry * k
        cr, sr = math.cos(rot), math.sin(rot)
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return smooth_path(pts)

# ---------- shaded body: gradient + rim light + gloss + contact shadow ----------
def shaded(c, path, base, light=(-0.4, -0.6), rim=None, rim_w=10, gloss=True, outline=None, ow=7):
    b = path.computeTightBounds(); cx, cy = b.centerX(), b.centerY(); r = max(b.width(), b.height()) * 0.75
    lx, ly = cx + light[0] * b.width() * 0.6, cy + light[1] * b.height() * 0.6
    c.drawPath(path, rad((lx, ly), r, [shade(base, 0.22), base, shade(base, -0.35)], [0, 0.45, 1]))
    if rim:
        c.save(); c.clipPath(path, doAntiAlias=True)
        sh = skia.Path(path); sh.offset(-light[0] * rim_w * 1.6, -light[1] * rim_w * 1.6)
        p = P(rim, stroke=rim_w * 2, blur=rim_w * 0.6); c.drawPath(path, p)
        c.drawPath(sh, P(base, blur=rim_w * 0.8))  # keep rim only on the far side
        c.restore()
    if gloss:
        c.drawOval(skia.Rect.MakeXYWH(lx - b.width() * 0.16, ly - b.height() * 0.08, b.width() * 0.22, b.height() * 0.1),
                   P(alpha(skia.ColorWHITE, 0.35), blur=b.width() * 0.03))
    if outline is not None: c.drawPath(path, P(outline, stroke=ow))
def contact_shadow(c, x, y, w, h, a=0.35):
    c.drawOval(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), P(alpha(skia.ColorBLACK, a), blur=h * 0.6))

# ---------- eyes ----------
def eye(c, x, y, r, T, look=(0, 0), blink_seed=0, lid=0.0, iris=None, start_open=True):
    """Cartoon eye with saccades + blinks. Never blinks at T=0."""
    iris = iris or hexc("#3a2a1a")
    # saccade: piecewise constant gaze jitter
    k = math.floor(T * 1.7 + blink_seed)
    jx = noise1(k * 3.1, blink_seed) * 0.18; jy = noise1(k * 2.3 + 9, blink_seed) * 0.12
    gx, gy = clamp(look[0] + jx, -1, 1), clamp(look[1] + jy, -1, 1)
    # blink every ~3.3 s, 0.14 s long, never near T=0
    ph = (T + 1.1 + blink_seed * 0.37) % 3.3
    bl = 1 - abs(ph - 0.07) / 0.07 if ph < 0.14 and T > 0.4 else 0.0
    close = clamp(max(lid, bl))
    c.drawCircle(x, y, r * 1.08, P(hexc("#1b1b24")))
    c.drawCircle(x, y, r, rad((x - r * .3, y - r * .3), r * 1.3, [hexc("#ffffff"), hexc("#e8eef5")]))
    ix, iy = x + gx * r * 0.38, y + gy * r * 0.38
    c.drawCircle(ix, iy, r * 0.55, rad((ix, iy), r * .55, [shade(iris, .3), iris]))
    c.drawCircle(ix, iy, r * 0.3, P(hexc("#0d0d12")))
    c.drawCircle(ix - r * 0.18, iy - r * 0.2, r * 0.14, P(skia.ColorWHITE))
    c.drawCircle(ix + r * 0.15, iy + r * 0.12, r * 0.06, P(alpha(skia.ColorWHITE, .8)))
    if close > 0:
        c.save(); c.clipPath(skia.Path.Circle(x, y, r * 1.1), doAntiAlias=True)
        top = y - r * 1.1 + 2.2 * r * close
        c.drawRect(skia.Rect.MakeLTRB(x - r * 1.2, y - r * 1.2, x + r * 1.2, top), P(hexc("#d9d2c4")))
        c.drawLine(x - r * 1.1, top, x + r * 1.1, top, P(hexc("#1b1b24"), stroke=r * 0.12))
        c.restore()

# ---------- text ----------
@functools.lru_cache(None)
def typeface(name="LilitaOne-Regular.ttf"):
    return skia.Typeface.MakeFromFile(os.path.join(FONTS, name))
def font(size, name="LilitaOne-Regular.ttf"):
    f = skia.Font(typeface(name), size); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def text(c, s, x, y, size, fill=skia.ColorWHITE, stroke=hexc("#14121c"), sw=None, name="LilitaOne-Regular.ttf",
         scale=1.0, rot=0.0, align="c", shadow=True, a=1.0):
    if scale <= 0.01 or a <= 0.01: return
    f = font(size, name); w = f.measureText(s); sw = size * 0.16 if sw is None else sw
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale)
    ox = -w / 2 if align == "c" else (-w if align == "r" else 0)
    blob_ = skia.TextBlob.MakeFromString(s, f)
    if shadow: c.drawTextBlob(blob_, ox + size * .05, size * .09, P(alpha(skia.ColorBLACK, .45 * a), blur=size * .06))
    if stroke is not None and sw > 0:
        c.drawTextBlob(blob_, ox, 0, P(alpha(stroke, a), stroke=sw * 2))
    c.drawTextBlob(blob_, ox, 0, P(alpha(fill, a)))
    c.restore()
    return w * scale
def measure(s, size, name="LilitaOne-Regular.ttf"): return font(size, name).measureText(s)
def pop(t, t0, dur=0.22, out_t=None, out_dur=0.18):
    """scale for a pop-in with overshoot (and optional pop-out)."""
    if t < t0: return 0.0
    s = back(seg(t, t0, t0 + dur), 2.6)
    if out_t is not None and t > out_t: s *= 1 - ease_in(seg(t, out_t, out_t + out_dur))
    return max(s, 0.0)

# ---------- camera / fx ----------
@contextlib.contextmanager
def camera(c, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0, dx=0.0, dy=0.0):
    """Zoom about focus (cx,cy), which lands on screen centre + (dx,dy)."""
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.rotate(rot); c.scale(zoom, zoom); c.translate(-cx, -cy)
    try: yield
    finally: c.restore()
def shake(t, t0, dur=0.35, amp=22, seed=1):
    if not (t0 <= t <= t0 + dur): return 0.0, 0.0
    k = (1 - (t - t0) / dur) ** 2 * amp
    return noise1(t * 40, seed) * k, noise1(t * 40 + 50, seed) * k
def flash(c, t, t0, dur=0.18, color=skia.ColorWHITE, peak=0.7):
    if t0 <= t <= t0 + dur:
        c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(color, peak * (1 - (t - t0) / dur))))
def vignette(c, strength=0.55):
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * 0.47), H * 0.72,
               [alpha(skia.ColorBLACK, 0), alpha(skia.ColorBLACK, 0), alpha(skia.ColorBLACK, strength)], [0, 0.55, 1]))
@contextlib.contextmanager
def blurred(c, sigma):
    if sigma <= 0.3:
        yield; return
    p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(sigma, sigma))
    c.saveLayer(None, p)
    try: yield
    finally: c.restore()
@contextlib.contextmanager
def layer_alpha(c, a):
    c.saveLayerAlpha(None, int(255 * clamp(a)))
    try: yield
    finally: c.restore()

_GRAIN = None
def grain(c, T, opacity=0.04):
    global _GRAIN
    if _GRAIN is None:
        r = rng(7); _GRAIN = []
        for i in range(6):
            n = (r.random((H // 2, W // 2)) * 255).astype(np.uint8)
            rgba = np.dstack([n, n, n, np.full_like(n, 255)])
            _GRAIN.append(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType))
    img = _GRAIN[int(T * FPS) % 6]
    p = skia.Paint(Alphaf=opacity); p.setBlendMode(skia.BlendMode.kOverlay)
    c.drawImageRect(img, skia.Rect.MakeWH(W, H), skia.SamplingOptions(), p)

def speed_lines(c, T, cx, cy, n=28, r0=380, r1=1500, color=None, a=0.6, seed=3, angle=None, spread=None):
    """Radial (or directional if angle given) speed lines, animated."""
    color = color or skia.ColorWHITE; r = rng(seed)
    for i in range(n):
        if angle is None:
            th = 2 * math.pi * i / n + r.random() * 0.2
        else:
            th = angle + (r.random() - 0.5) * (spread or 0.4)
        ph = (T * (2.2 + r.random() * 2) + r.random()) % 1
        rr0 = lerp(r0, r1, ph); ln = 120 + 260 * r.random()
        p0 = (cx + math.cos(th) * rr0, cy + math.sin(th) * rr0); p1 = (cx + math.cos(th) * (rr0 + ln), cy + math.sin(th) * (rr0 + ln))
        c.drawLine(*p0, *p1, P(alpha(color, a * math.sin(math.pi * ph)), stroke=4 + 6 * r.random()))

def bubbles(c, T, area, n=18, seed=5, a=0.5, rmax=16, speed=120):
    x0, y0, x1, y1 = area; r = rng(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * r.random(); sp = speed * (0.6 + r.random()); rr = 4 + rmax * r.random()
        y = y1 - ((T * sp + r.random() * (y1 - y0)) % (y1 - y0))
        x += 10 * math.sin(T * 2 + i)
        c.drawCircle(x, y, rr, P(alpha(skia.ColorWHITE, a * .5), stroke=2.5))
        c.drawCircle(x - rr * .35, y - rr * .35, rr * .25, P(alpha(skia.ColorWHITE, a)))

def dust(c, T, n=40, seed=11, a=0.25, color=None):
    color = color or skia.ColorWHITE; r = rng(seed)
    for i in range(n):
        x = (r.random() * W + T * 18 * (r.random() - .3)) % W; y = (r.random() * H - T * 25 * r.random()) % H
        c.drawCircle(x, y, 1.5 + 3.5 * r.random(), P(alpha(color, a * (.4 + .6 * abs(math.sin(T + i)))), blur=1.5))

def red_ring(c, x, y, r, t, t0, sw=12):
    """Signature red ring, drawn on like a marker."""
    k = ease_out(seg(t, t0, t0 + 0.35))
    if k <= 0: return
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - r, y - r * .9, 2 * r, 1.8 * r), -100, min(359.0, 370 * k))
    if k >= 0.97: p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(x - r, y - r * .9, 2 * r, 1.8 * r))
    c.drawPath(p, P(alpha(skia.ColorBLACK, .35), stroke=sw + 6, blur=3))
    c.drawPath(p, P(hexc("#ff2d3b"), stroke=sw))
def red_arrow(c, x0, y0, x1, y1, t, t0, sw=14, color=None):
    color = color or hexc("#ff2d3b"); k = back(seg(t, t0, t0 + 0.3))
    if k <= 0: return
    xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
    c.drawLine(x0, y0, xe, ye, P(color, stroke=sw))
    a = math.atan2(ye - y0, xe - x0); L = sw * 3
    for s in (-1, 1):
        c.drawLine(xe, ye, xe - L * math.cos(a + s * 0.5), ye - L * math.sin(a + s * 0.5), P(color, stroke=sw))

def marker_stroke(c, pts, t, t0, dur=0.35, color=None, sw=11):
    """Telestrator marker: path revealed over time."""
    color = color or hexc("#ffe14d"); k = ease_out(seg(t, t0, t0 + dur))
    if k <= 0 or len(pts) < 2: return
    path = smooth_path(pts, closed=False)
    me = skia.PathMeasure(path, False); L = me.getLength()
    dst = skia.Path(); me.getSegment(0, L * k, dst, True)
    c.drawPath(dst, P(alpha(skia.ColorBLACK, .3), stroke=sw + 6, blur=3))
    c.drawPath(dst, P(color, stroke=sw))

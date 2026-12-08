"""Synthesised, layered SFX (transient + body + tail). All 48 kHz mono float32. No downloaded audio."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
_r = np.random.default_rng(1234)
def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, d=0.2, curve=4.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-curve * np.maximum(0, t - a) / max(d, 1e-3))
    return e.astype(np.float32)
def noise(d, seed=None):
    r = np.random.default_rng(seed) if seed is not None else _r
    return r.standard_normal(int(d * SR)).astype(np.float32)
def bp(x, lo, hi, order=2): return sosfilt(butter(order, [lo, hi], "bandpass", fs=SR, output="sos"), x).astype(np.float32)
def lp(x, f, order=2): return sosfilt(butter(order, f, "lowpass", fs=SR, output="sos"), x).astype(np.float32)
def hp(x, f, order=2): return sosfilt(butter(order, f, "highpass", fs=SR, output="sos"), x).astype(np.float32)
def sweep_bp(x, f0, f1, q=3.0, steps=40):
    """time-varying band-pass by blockwise filtering (smooth enough at 40 steps)."""
    out = np.zeros_like(x); n = len(x); hop = n // steps + 1
    for i in range(steps):
        s, e = i * hop, min(n, (i + 1) * hop + 256)
        f = f0 * (f1 / f0) ** (i / max(1, steps - 1)); bw = f / q
        seg = bp(x[max(0, s - 256):e], max(30, f - bw), min(SR / 2 - 100, f + bw))
        seg = seg[(s - max(0, s - 256)):]
        L = min(hop, n - s)
        if L <= 0: break
        w = np.ones(L, np.float32); out[s:s + L] += seg[:L] * w
    return out
def chirp(d, f0, f1, shape="exp", wave="sine"):
    t = t_(d); k = t / d
    f = f0 * (f1 / f0) ** k if shape == "exp" else f0 + (f1 - f0) * k
    ph = 2 * np.pi * np.cumsum(f) / SR
    if wave == "sine": return np.sin(ph).astype(np.float32)
    if wave == "tri": return (2 / np.pi * np.arcsin(np.sin(ph))).astype(np.float32)
    return ((ph / np.pi) % 2 - 1).astype(np.float32)
def norm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9; return (x / m * peak).astype(np.float32)
def ir(d=1.2, decay=3.0, bright=6000, seed=3):
    n = noise(d, seed) * np.exp(-decay * t_(d)); n = lp(n, bright); n[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return n / np.sqrt((n ** 2).sum())
def reverb(x, wet=0.25, d=1.0, decay=3.5, bright=5000):
    y = fftconvolve(x, ir(d, decay, bright))[:len(x) + int(d * SR)].astype(np.float32)
    out = np.zeros(len(y), np.float32); out[:len(x)] += x * (1 - wet); out += y * wet * 3; return out
def pad(x, d): out = np.zeros(int(d * SR), np.float32); out[:min(len(x), len(out))] = x[:len(out)]; return out

# ---------------- library
def whoosh(d=0.45, up=True, seed=1):
    x = noise(d, seed); y = sweep_bp(x, 300 if up else 3000, 3000 if up else 300, q=2.5)
    e = np.sin(np.pi * np.linspace(0, 1, len(y))) ** 1.5
    return norm(reverb(y * e, .2, .5), .7)
def splash(seed=2):
    body = lp(noise(0.9, seed), 2500) * env(int(.9 * SR), .004, .35, 3)
    crack = hp(noise(.08, seed + 1), 2000) * env(int(.08 * SR), .001, .03)
    thump = np.sin(2 * np.pi * 70 * t_(.3)) * env(int(.3 * SR), .002, .12) * 0.9
    x = pad(body, 1.4); x[:len(crack)] += crack; x[:len(thump)] += thump
    r = np.random.default_rng(seed)
    for i in range(26):   # droplets: tiny rising chirps
        s = int(SR * (0.15 + r.random() * 1.0)); d = .03 + .03 * r.random(); f = 900 + 1800 * r.random()
        dr = chirp(d, f, f * 1.8) * env(int(d * SR), .001, d / 2) * (.15 + .2 * r.random())
        x[s:s + len(dr)] += dr[:len(x) - s]
    return norm(lp(reverb(x, .25, .8), 7000), .95)
def pop(f=600, d=0.12):
    x = chirp(d, f * 2.2, f * .7) * env(int(d * SR), .001, d / 3)
    click = hp(noise(.01), 3000) * env(int(.01 * SR), .0005, .004) * .5; x[:len(click)] += click
    return norm(reverb(x, .15, .3), .8)
def slam(seed=5):
    d = .7; thump = np.sin(2 * np.pi * np.cumsum(np.linspace(110, 45, int(d * SR))) / SR) * env(int(d * SR), .002, .25, 3)
    crack = bp(noise(.12, seed), 800, 6000) * env(int(.12 * SR), .001, .04)
    x = pad(thump, d); x[:len(crack)] += crack * .8
    return norm(reverb(x, .3, .9), .95)
def rewind(d=1.6, seed=7):
    """tape-rewind: fast warbling squeal + hiss, pitch rising (signature for slow-mo replay)."""
    t = t_(d); f = 1800 + 900 * np.sin(2 * np.pi * 7 * t) + 1500 * t / d
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * .35 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * .12
    hiss = hp(noise(d, seed), 4000) * .25
    e = np.minimum(1, t / .08) * np.minimum(1, (d - t) / .12)
    return norm(((tone + hiss) * e).astype(np.float32), .6)
def freeze():
    """shutter clack + low 'dun' + reversed swell into it."""
    click = hp(noise(.03, 9), 1500) * env(int(.03 * SR), .0005, .01)
    dun = (np.sin(2 * np.pi * 98 * t_(.9)) + .5 * np.sin(2 * np.pi * 147 * t_(.9))) * env(int(.9 * SR), .003, .4, 3) * .6
    x = pad(dun, 1.0); x[:len(click)] += click
    return norm(reverb(x, .3, 1.0), .9)
def marker(d=0.4, seed=11):
    """felt marker squeak on glass."""
    x = bp(noise(d, seed), 1800, 4200) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t_(d))) * np.sin(np.pi * np.linspace(0, 1, int(d * SR)))
    return norm(x.astype(np.float32), .45)
def pour(d=1.6, seed=12):
    x = lp(noise(d, seed), 1800) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 5.3 * t_(d)))) * np.minimum(1, np.minimum(t_(d) / .15, (d - t_(d)) / .3))
    r = np.random.default_rng(seed)
    for i in range(30):
        s = int(SR * r.random() * (d - .1)); dd = .04; f = 700 + 1200 * r.random()
        b = chirp(dd, f, f * 1.6) * env(int(dd * SR), .001, .015) * .3; x[s:s + len(b)] += b
    return norm(reverb(x.astype(np.float32), .2, .6), .7)
def gull_call(seed=13):
    """synthesised gull 'kee-ah, kee-ah' (signature sound of EP06): harmonic stack + formant band-pass + pitch contour."""
    out = np.zeros(int(1.2 * SR), np.float32)
    for k, st in enumerate((0.0, 0.42)):
        d = .34; t = t_(d); u = t / d
        f0 = 1150 + 700 * np.sin(np.pi * np.minimum(1, u * 1.6)) - 500 * u
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x = sum(np.sin(h * ph) / h ** .9 for h in range(1, 9)).astype(np.float32)
        x = bp(x, 1400, 3800) + .3 * bp(x, 700, 1200)
        x *= np.minimum(1, u / .06) * np.maximum(0, 1 - (u - .6) / .4).clip(0, 1) * (1 + .3 * np.sin(2 * np.pi * 38 * t))
        s = int(st * SR); out[s:s + len(x)] += x * (1.0 if k == 0 else .85)
    return norm(reverb(out, .18, .5), .7)
def gulp_sfx():
    """cartoon swallow: wet glug (AM low sine glide) + bubble."""
    d = .55; t = t_(d)
    f = 260 * (70 / 260) ** (t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t)) * env(int(d * SR), .01, .25, 2.5)
    wet = lp(noise(d, 21), 900) * env(int(d * SR), .005, .12) * .4
    bub = chirp(.06, 500, 1400) * env(int(.06 * SR), .001, .03) * .35
    y = (x + wet).astype(np.float32); s = int(.38 * SR); y[s:s + len(bub)] += bub
    return norm(reverb(y, .15, .4), .95)
def tick():
    x = np.sin(2 * np.pi * 2200 * t_(.04)) * env(int(.04 * SR), .0005, .01); return norm(x.astype(np.float32), .5)
def boing(f=300):
    d = .5; t = t_(d); fr = f * (1 + .35 * np.sin(2 * np.pi * 9 * t) * np.exp(-6 * t))
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(int(d * SR), .002, .2); return norm(x.astype(np.float32), .6)
def flap(n=4, seed=15):
    out = np.zeros(int((n * .11 + .2) * SR), np.float32)
    for i in range(n):
        b = lp(noise(.09, seed + i), 1100) * env(int(.09 * SR), .004, .03); s = int(i * .11 * SR); out[s:s + len(b)] += b
    return norm(out, .6)

LIB = dict(whoosh=whoosh, splash=splash, pop=pop, slam=slam, rewind=rewind, freeze=freeze, marker=marker, pour=pour,
           gull=gull_call, gulp=gulp_sfx, tick=tick, boing=boing, flap=flap)

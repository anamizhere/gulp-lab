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

# ------------------------------------------------------------------ EP07 sounds
def tongue_snap(seed=31):
    """elastic 'thwip': fast rising pitch zip + rubbery body + wet click."""
    d = .22; t = t_(d)
    zip_ = chirp(d, 180, 1900, "exp") * env(int(d * SR), .002, .09, 3)
    body = np.sin(2 * np.pi * np.cumsum(140 + 260 * np.exp(-t * 30)) / SR) * env(int(d * SR), .001, .08) * .7
    click = hp(noise(.02, seed), 2500) * env(int(.02 * SR), .0005, .006)
    y = pad(zip_ * .5 + body, d); y[int(.15 * SR):int(.15 * SR) + len(click)] += click * .8
    return norm(reverb(y.astype(np.float32), .12, .3), .9)
def cricket_chirp(n=3, seed=32):
    """synthesised field-cricket chirp: 4.5 kHz carrier, pulsed."""
    out = np.zeros(int((n * .32 + .2) * SR), np.float32)
    for k in range(n):
        for p_ in range(4):
            d = .022; t = t_(d); x = np.sin(2 * np.pi * (4500 + 60 * p_) * t) * np.sin(np.pi * t / d) ** 2
            s = int((k * .32 + p_ * .035) * SR); out[s:s + len(x)] += x.astype(np.float32)
    return norm(reverb(out, .2, .6), .5)
def xray_on(d=.9, seed=33):
    """power-up: rising saw hum + sparkle + low thump."""
    t = t_(d); f = 60 * (240 / 60) ** (t / d)
    saw = (2 * ((np.cumsum(f) / SR) % 1) - 1) * env(int(d * SR), .25, .5, 1.5)
    saw = lp(saw.astype(np.float32), 1800) * .5
    spark = bp(noise(d, seed), 5000, 9000) * np.linspace(0, 1, len(t)) ** 2 * .25
    thump = np.sin(2 * np.pi * 55 * t_(.3)) * env(int(.3 * SR), .002, .12)
    y = (saw + spark).astype(np.float32); y[:len(thump)] += thump.astype(np.float32) * .8
    return norm(reverb(y, .2, .6), .8)
def squelch(d=.5, seed=34):
    """eyeball sinking: wet low glide down + squish noise."""
    t = t_(d); f = 220 * (90 / 220) ** (t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .4 * np.sin(2 * np.pi * 23 * t)) * env(int(d * SR), .02, .25, 2)
    wet = bp(noise(d, seed), 300, 1400) * env(int(d * SR), .01, .15) * .5
    return norm(reverb((x + wet).astype(np.float32), .15, .4), .8)
def clunk(seed=35):
    """padlock: metallic click + body."""
    d = .35; t = t_(d)
    m = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((1800, 30), (2650, 40), (4100, 55))) * .3
    thud = lp(noise(d, seed), 400) * env(int(d * SR), .001, .06)
    return norm(reverb((m + thud).astype(np.float32), .15, .4), .8)
def ding(f=1320):
    d = .6; t = t_(d)
    x = (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)) * np.exp(-t * 6)
    return norm(x.astype(np.float32), .5)
def stretch(d=.5, seed=36):
    """sticky goo stretch: slow rising wobble + crackle."""
    t = t_(d); f = 120 + 200 * t / d + 30 * np.sin(2 * np.pi * 11 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(int(d * SR), .05, .3, 1.5) * .6
    cr = bp(noise(d, seed), 1500, 4000) * (np.random.default_rng(seed).random(len(t)) > .995) * 3
    return norm(reverb((x + cr).astype(np.float32), .15, .4), .7)
LIB.update(tongue=tongue_snap, chirp=cricket_chirp, xray=xray_on, squelch=squelch, clunk=clunk, ding=ding, stretch=stretch)

# ------------------------------------------------------------------ EP08 sounds
def count_blip(n=1, seed=41):
    """signature 'count' blip: electric zap + glassy two-tone beep; pitch rises with the count n (1..5)."""
    f = 660 * 2 ** ((n - 1) * 3 / 12); d = .32; t = t_(d)
    tone = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t) * (t > .07)) * np.exp(-t * 9)
    zap = bp(noise(.05, seed + n), 2500, 8000) * env(int(.05 * SR), .0005, .015) * .6
    buzz = np.sign(np.sin(2 * np.pi * 120 * t)) * np.exp(-t * 30) * .15
    y = (tone + buzz).astype(np.float32); y[:len(zap)] += zap
    return norm(reverb(y, .2, .5), .7)
def trap_clamp(seed=42):
    """trap snap: leafy whip-crack + woody clamp thump + rattle of the interlocking teeth."""
    d = .6; t = t_(d)
    whip = hp(noise(.05, seed), 1500) * env(int(.05 * SR), .0005, .02) * 1.2
    thump = np.sin(2 * np.pi * np.cumsum(np.linspace(180, 60, len(t))) / SR) * env(len(t), .001, .12, 3)
    r = np.random.default_rng(seed); rat = np.zeros(len(t), np.float32)
    for i in range(10):
        s = int((.03 + i * .022 + .006 * r.random()) * SR); k = bp(noise(.012, seed + i), 1800, 5200) * env(int(.012 * SR), .0003, .004)
        rat[s:s + len(k)] += k * (1 - i / 11)
    y = pad(whip, d); y += thump.astype(np.float32) * .9 + rat * .7
    return norm(reverb(y, .18, .5), .95)
def fly_buzz(d=1.2, seed=43, doppler=0.15):
    """fly buzz: ~200 Hz saw-ish wingbeat tone with a little vibrato and amplitude flutter."""
    t = t_(d); f = 210 * (1 + doppler * np.sin(np.pi * t / d - np.pi / 2)) + 6 * np.sin(2 * np.pi * 7 * t)
    ph = np.cumsum(f) / SR; x = (2 * (ph % 1) - 1) * (1 + .3 * np.sin(2 * np.pi * 31 * t))
    x = bp(x.astype(np.float32), 180, 2600) * np.sin(np.pi * t / d) ** .6
    return norm(reverb(x.astype(np.float32), .1, .3), .5)
def tick_tock(n=4, bpm=108, seed=44):
    """clock tension tick-tock (woodblock-ish, synthesised)."""
    sp = 60 / bpm; out = np.zeros(int((n * sp + .2) * SR), np.float32)
    for i in range(n):
        f = 1500 if i % 2 == 0 else 1150; d = .05; t = t_(d)
        x = np.sin(2 * np.pi * f * t) * np.exp(-t * 90) + hp(noise(d, seed + i), 3000) * np.exp(-t * 200) * .3
        s = int(i * sp * SR); out[s:s + len(x)] += x.astype(np.float32)
    return norm(out, .5)
def timelapse(d=1.6, seed=45):
    """time-lapse swoosh: filtered noise sweeping up and down + shimmering tremolo."""
    x = noise(d, seed); y = sweep_bp(x, 400, 4000, q=3) ; t = t_(d)
    y = y[:len(t)] * (np.sin(np.pi * t / d) ** 1.2) * (1 + .5 * np.sin(2 * np.pi * 12 * t))
    return norm(reverb(y.astype(np.float32), .3, .8), .6)
LIB.update(blip=count_blip, clamp=trap_clamp, buzz=fly_buzz, ticktock=tick_tock, timelapse=timelapse)

# ------------------------------------------------------------------ EP09 sounds (starfish heist)
def tumbler(n=6, gap=.07, seed=51):
    """signature: safe-dial tumbler clicks (metallic ticks, last one a deeper 'clunk' as it catches)."""
    out = np.zeros(int((n * gap + .35) * SR), np.float32); r = np.random.default_rng(seed)
    for i in range(n):
        last = i == n - 1; d = .06 if not last else .18; t = t_(d)
        f = (3200 + 400 * r.random()) if not last else 900
        x = np.sin(2 * np.pi * f * t) * np.exp(-t * (140 if not last else 40)) + hp(noise(d, seed + i), 2500) * np.exp(-t * 300) * .5
        if last: x += np.sin(2 * np.pi * 140 * t) * np.exp(-t * 25) * .8
        s = int(i * gap * (1 + .15 * r.random()) * SR); out[s:s + len(x)] += x.astype(np.float32) * (.6 if not last else 1)
    return norm(reverb(out, .15, .4), .7)
def suction(n=1, seed=52):
    """signature: tube-foot suction-cup pop (wet rubbery 'thup' with a sucking pitch rise), n quick ones."""
    out = np.zeros(int((n * .09 + .3) * SR), np.float32)
    for i in range(n):
        d = .16; t = t_(d)
        f = 220 + 520 * (1 - np.exp(-t * 40)) + 40 * i
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .002, .06, 3)
        wet = bp(noise(d, seed + i), 600, 3500) * env(len(t), .001, .03) * .4
        s = int(i * .09 * SR); out[s:s + len(t)] += (body + wet).astype(np.float32)
    return norm(reverb(out, .12, .3), .7)
def slurp(d=.7, seed=53):
    """signature: wet stomach slurp, gurgly bubbles riding a rising sucked-in sweep."""
    t = t_(d); x = noise(d, seed)
    y = sweep_bp(x, 300, 2200, q=4)[:len(t)] * np.sin(np.pi * t / d) ** .8
    r = np.random.default_rng(seed); g = np.zeros(len(t), np.float32)
    for i in range(14):
        s = int(r.random() * (d - .08) * SR); bd = .05; tb = t_(bd)
        b = np.sin(2 * np.pi * np.cumsum(300 + 900 * tb / bd + 200 * r.random()) / SR) * np.exp(-tb * 50)
        g[s:s + len(b)] += b.astype(np.float32) * .5
    return norm(reverb((y * .8 + g).astype(np.float32), .15, .4), .8)
def stamp(seed=54):
    """rubber-stamp thud: low body + papery slap."""
    d = .3; t = t_(d)
    body = np.sin(2 * np.pi * np.cumsum(np.linspace(130, 60, len(t))) / SR) * env(len(t), .001, .08, 3)
    slap = bp(noise(.04, seed), 800, 5000) * env(int(.04 * SR), .0005, .012)
    y = pad(slap, d) * .8 + body.astype(np.float32)
    return norm(reverb(y.astype(np.float32), .12, .35), .9)
LIB.update(tumbler=tumbler, suction=suction, slurp=slurp, stamp=stamp)
# ------------------------------------------------------------------ EP10 sounds
def start_beep(go=False, seed=51):
    """race-start beep: square-ish 'beep' (A5) for the countdown lights, a longer higher (A6) 'boop' on GO, with a little room."""
    f = 1760 if go else 880; d = .55 if go else .2; t = t_(d)
    y = np.tanh(3 * np.sin(2 * np.pi * f * t)) * .5 + .3 * np.sin(2 * np.pi * f * 2 * t)
    y = y * env(len(t), .004, d * (.9 if go else .7), 2)
    return norm(reverb(y.astype(np.float32), .18, .5), .6)
def inflate(d=.45, seed=52):
    """cell plumps: rubbery balloon squeak rising in pitch + airy fill + soft 'boing' settle."""
    t = t_(d)
    f = 220 * 2 ** (1.6 * (t / d) ** .7)
    squeak = np.sin(2 * np.pi * np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * 28 * t))) / SR) * np.sin(np.pi * t / d) ** .6
    air = bp(noise(d, seed), 800, 3000)[:len(t)] * np.sin(np.pi * t / d) * .25
    y = squeak * .6 + air
    return norm(reverb(np.concatenate([y, boing(520)[: int(.2 * SR)] * .3]).astype(np.float32), .15, .4), .7)
def deflate(d=.7, seed=53):
    """cell shrivels: wheezy falling squeak + crinkly noise (the raisin wrinkle)."""
    t = t_(d)
    f = 700 * 2 ** (-2.2 * t / d)
    wheeze = np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 17 * t))) / SR) * (1 - t / d) ** .5 * .5
    crinkle = hp(noise(d, seed), 3000)[:len(t)] * (np.random.default_rng(seed).random(len(t)) > .985) * 1.5
    air = bp(noise(d, seed + 1), 500, 2000)[:len(t)] * (1 - t / d) * .3
    return norm(reverb((wheeze + crinkle + air).astype(np.float32), .15, .4), .7)
def finish_bell(seed=54):
    """finish-line bell: two bright inharmonic bell strikes with a long shimmer."""
    d = 1.4; t = t_(d); y = np.zeros(len(t), np.float32)
    for k, off in enumerate((0, .16)):
        tt = np.clip(t - off, 0, None); on = t >= off
        for ratio, amp in ((1, 1), (2.76, .5), (5.4, .25), (8.93, .12)):
            y += (on * amp * np.sin(2 * np.pi * 1320 * ratio * tt) * np.exp(-tt * (3 + ratio))).astype(np.float32)
    return norm(reverb(y, .3, 1.2), .6)
def glug(n=3, seed=55):
    """drink going down: n low bubbly glugs (pitched resonant pops in filtered noise)."""
    d = .16 * n + .2; t = t_(d); y = np.zeros(len(t), np.float32)
    for i in range(n):
        s = int(i * .16 * SR); L = int(.14 * SR); tt = t_(.14)
        g = np.sin(2 * np.pi * np.cumsum(np.linspace(260 - 20 * i, 120, L)) / SR) * env(L, .004, .1, 3)
        g = g + lp(noise(.14, seed + i), 600)[:L] * env(L, .002, .06) * .4
        y[s:s + L] += g.astype(np.float32)
    return norm(reverb(y, .25, .6), .8)
def sparkle(n=6, seed=56):
    """salt crystals: tiny glassy tinkles."""
    d = .6; t = t_(d); y = np.zeros(len(t), np.float32); r = np.random.default_rng(seed)
    for i in range(n):
        s = int(r.random() * .4 * SR); f = 2500 + 3000 * r.random(); L = int(.15 * SR); tt = t_(.15)
        y[s:s + L] += (np.sin(2 * np.pi * f * tt[:L]) * np.exp(-tt[:L] * 30) * (.5 + .5 * r.random())).astype(np.float32)
    return norm(reverb(y, .3, .6), .5)
LIB.update(beep=start_beep, inflate=inflate, deflate=deflate, bell=finish_bell, glug=glug, sparkle=sparkle)

# ================================================================ EP11 (water journey) signature sounds
def ep11_sonar(f=1480, d=1.2, seed=51):
    """Submarine sonar ping: pure tone with a fast attack, a long ringing decay and a soft echo (convolution reverb)."""
    t = t_(d); x = np.sin(2 * np.pi * f * t) * np.exp(-t * 4.5) + .35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 9)
    x = x * np.minimum(1, t / .004)
    e = np.zeros_like(x); k = int(.28 * SR); e[k:] = x[:-k] * .35
    return norm(reverb((x + e).astype(np.float32), wet=.35, d=1.0, decay=3.0, bright=6000), .8)

def ep11_glide(d=1.0, seed=52):
    """Waterslide glide: band-passed noise sweeping down + wet bubbly gurgle body + a rising whee-whistle tail."""
    n = noise(d, seed); body = sweep_bp(n, 2600, 500, q=2.5) * env(len(n), a=.08, d=d * .9, curve=2.0)
    t = t_(d); gurg = np.sin(2 * np.pi * (180 + 60 * np.sin(2 * np.pi * 11 * t)) * t) * .25 * np.exp(-t * 2)
    wh = chirp(d * .6, 700, 1400) * .12; wh = np.pad(wh, (int(d * .4 * SR), 0))[:len(t)]
    return norm(reverb((body + gurg + wh[:len(t)]).astype(np.float32), wet=.2), .8)

def ep11_trickle(d=1.4, seed=53):
    """Kidney sieve trickle: many tiny pitched droplet blips over filtered running-water noise."""
    r = np.random.default_rng(seed); out = np.zeros(int(d * SR), np.float32)
    bed = bp(noise(d, seed), 1500, 5000) * .18 * env(int(d * SR), a=.1, d=d, curve=1.5)
    out += bed
    for i in range(int(d * 26)):
        s = int(r.random() * (d - .08) * SR); f0 = 900 + 1800 * r.random()
        b = chirp(.05, f0, f0 * 1.8) * env(int(.05 * SR), a=.002, d=.05, curve=6) * (.2 + .25 * r.random())
        out[s:s + len(b)] += b[:len(out) - s]
    return norm(reverb(out, wet=.25), .75)

LIB.update(sonar=ep11_sonar, glide=ep11_glide, trickle=ep11_trickle)

# ---------------- EP12 (anteater eating contest): split-flap flutter, tongue flick-slurp, contest buzzer, ant bite, crowd cheer
def ep12_flap(n=6, seed=1201, rate=28):
    """signature: split-flap scoreboard flutter: n plastic flap clicks (bright transient + hollow knock) with slight timing jitter."""
    r = np.random.default_rng(seed); d = n / rate + .08; out = np.zeros(int(d * SR), np.float32)
    for i in range(n):
        s = int((i / rate + .004 * r.random()) * SR)
        clk = hp(noise(.008, seed + i), 2500) * env(int(.008 * SR), .0002, .002) * (.7 + .3 * r.random())
        knock = np.sin(2 * np.pi * (900 + 200 * r.random()) * t_(.03)) * env(int(.03 * SR), .0005, .008) * .35
        out[s:s + len(clk)] += clk; out[s:s + len(knock)] += knock.astype(np.float32)
    return norm(reverb(out, .12, .3), .6)
def ep12_flick(seed=1202):
    """signature: tongue flick-slurp: quick wet 'thwip' out (rising noise band) + sticky smack + slurp back (falling band)."""
    d = .32; x = noise(d, seed)
    out_ = sweep_bp(x[:int(.09 * SR)], 900, 4200, q=4, steps=12) * env(int(.09 * SR), .003, .04)
    smack = lp(noise(.03, seed + 1), 2500) * env(int(.03 * SR), .0004, .008) * 1.2
    back = sweep_bp(x[int(.1 * SR):], 3000, 500, q=5, steps=16) * env(len(x) - int(.1 * SR), .01, .08) * .8
    y = np.zeros(int(d * SR), np.float32); y[:len(out_)] += out_; s = int(.085 * SR); y[s:s + len(smack)] += smack
    y[int(.1 * SR):int(.1 * SR) + len(back)] += back
    return norm(y, .7)
def ep12_buzzer(kind="win"):
    """contest stinger: 'win' = bright brassy triad stab (detuned saws, fast attack); 'oops' = low two-tone buzzer."""
    d = .55 if kind == "win" else .5; t = t_(d)
    if kind == "win":
        fs = [466.16, 587.33, 698.46, 932.33]   # Bb major
        y = sum(((2 * ((t * f * (1 + k * .003)) % 1) - 1) for f in fs for k in (-1, 1)))
        y = lp(y.astype(np.float32), 3500) * env(len(t), .008, .25, 2)
    else:
        y = (np.sign(np.sin(2 * np.pi * 110 * t)) * .6 + np.sign(np.sin(2 * np.pi * 116.5 * t)) * .6) * env(len(t), .005, .35, 1.5)
        y = lp(y.astype(np.float32), 1800)
    return norm(reverb(y.astype(np.float32), .2, .6), .8)
def ep12_bite(seed=1203):
    """tiny ant bite: two quick pinchy clicks + a squeak."""
    y = np.zeros(int(.2 * SR), np.float32)
    for i, s in enumerate((0, .045)):
        k = bp(noise(.01, seed + i), 3000, 9000) * env(int(.01 * SR), .0002, .003); y[int(s * SR):int(s * SR) + len(k)] += k
    sq = chirp(.08, 1800, 2600) * env(int(.08 * SR), .003, .03) * .4; y[int(.07 * SR):int(.07 * SR) + len(sq)] += sq
    return norm(y, .6)
def ep12_cheer(d=1.6, seed=1204):
    """synthesised studio-crowd cheer: many band-passed noise 'voices' swelling and fading + a few whistles."""
    r = np.random.default_rng(seed); n = int(d * SR); out = np.zeros(n, np.float32); t = t_(d)
    for i in range(14):
        f = 350 + 900 * r.random(); v = bp(noise(d, seed + i), f * .7, f * 1.4) * (.5 + .5 * np.sin(2 * np.pi * (3 + 4 * r.random()) * t + i))
        out += v * env(n, .25 + .2 * r.random(), d * .5, 2)
    for i in range(2):
        w = chirp(.35, 1800 + 400 * i, 2600 + 300 * i) * env(int(.35 * SR), .02, .2) * .25; s = int((.2 + .4 * i) * SR); out[s:s + len(w)] += w
    return norm(reverb(out, .3, .8), .6)
LIB.update(ep12_flap=ep12_flap, ep12_flick=ep12_flick, ep12_buzzer=ep12_buzzer, ep12_bite=ep12_bite, ep12_cheer=ep12_cheer)
# ------------------------------------------------------------------ EP13 sounds (wrong pipe)
def ep13_switch(seed=61):
    """signature: brass railway switch - lever ratchet + heavy rail 'ka-CHUNK' + metallic ring tail."""
    d = .7; t = t_(d); y = np.zeros(int(d * SR), np.float32)
    for i, (o, g) in enumerate(((0.0, .35), (.05, .45))):            # ratchet clicks
        c = hp(noise(.025, seed + i), 1800) * env(int(.025 * SR), .0005, .008); s = int(o * SR); y[s:s + len(c)] += c * g
    s = int(.12 * SR); tt = t[:len(y) - s]
    ring = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, k in ((310, 7), (742, 10), (1187, 14), (2210, 22))) * .25
    thud = np.resize(lp(noise(len(tt) / SR + .01, seed + 5), 260), len(tt)) * np.exp(-tt * 28) * 1.2
    y[s:] += (ring + thud).astype(np.float32)
    return norm(reverb(y, .18, .6), .9)
def ep13_bell(d=1.4, rate=14, seed=62):
    """signal-box alarm bell: fast clapper strikes on an inharmonic brass bell."""
    t = t_(d); y = np.zeros(len(t), np.float32)
    for k in range(int(d * rate)):
        s = int(k / rate * SR); tt = t[:len(t) - s]
        y[s:] += (sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * q) for f, q in ((1480, 9), (2310, 12), (3720, 18))) * .2).astype(np.float32)
    y *= env(len(y), .002, d * .55, 1.5)
    return norm(reverb(y, .15, .5), .7)
def ep13_cough(seed=63):
    """cartoon cough gust (never a real cough): short breathy 'kuh' burst + rushing upward wind whoosh."""
    d = .8; y = np.zeros(int(d * SR), np.float32)
    burst = bp(noise(.12, seed), 300, 2400) * env(int(.12 * SR), .004, .05, 3) * 1.2
    y[:len(burst)] += burst
    w = sweep_bp(noise(.7, seed + 1), 400, 3200, q=2.5) * env(int(.7 * SR), .02, .35, 2)
    s = int(.06 * SR); n_ = min(len(w), len(y) - s); y[s:s + n_] += w[:n_] * .8
    return norm(reverb(y, .2, .5), .9)
def ep13_laugh(n=4, seed=64):
    """playful 'ha-ha' made of pitched vowel-ish bursts (formant-filtered buzz), not a real voice."""
    d = .18; y = []
    for i in range(n):
        t = t_(d); f0 = 240 - 18 * i
        buzz = np.sign(np.sin(2 * np.pi * f0 * t)) * .5
        v = (bp(buzz.astype(np.float32), 600, 1400) + .5 * bp(buzz.astype(np.float32), 1800, 2600)) * env(len(t), .01, .08, 2)
        y += [v, np.zeros(int(.04 * SR), np.float32)]
    return norm(reverb(np.concatenate(y).astype(np.float32), .2, .4), .5)
LIB.update(ep13_switch=ep13_switch, ep13_bell=ep13_bell, ep13_cough=ep13_cough, ep13_laugh=ep13_laugh)


# ------------------------------------------------------------------ EP14 deep sea (black swallower)
def ep14_creak(d=.75, seed=1401):
    """signature: creaky jaw hinge: stick-slip friction pulses (rate wobbling 30->70 Hz) through a woody resonant body + damp tail."""
    t = t_(d); rng_ = np.random.default_rng(seed)
    rate = 34 + 30 * np.sin(np.pi * t / d) ** 2 + 6 * np.sin(2 * np.pi * 3.1 * t)
    ph = np.cumsum(rate / SR); clicks = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    clicks *= (0.6 + 0.4 * rng_.random(len(t))).astype(np.float32)
    body = bp(clicks, 380, 1300) * 2.2 + bp(clicks, 1800, 3400) * .8 + lp(clicks, 220) * 1.5
    y = body * env(len(t), .02, d * .9, 1.2)
    return norm(reverb(y.astype(np.float32), .22, .7, 3.5, 3500), .8)
def ep14_stretch(d=.9, seed=1402):
    """signature: rubbery balloon-belly stretch: rising squeaky rubber (pitch-swept sawish tone with jitter) + low elastic groan."""
    t = t_(d); rng_ = np.random.default_rng(seed)
    f = 260 * (2.2 ** (t / d)) * (1 + .03 * np.sin(2 * np.pi * 23 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    squeak = (np.sin(ph) + .4 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * (0.7 + 0.3 * rng_.random(len(t)))
    groan = np.sin(2 * np.pi * np.cumsum(70 + 30 * t / d) / SR)
    y = bp(squeak.astype(np.float32), 300, 2600) * .7 + groan.astype(np.float32) * .5
    y *= env(len(t), .06, d * .8, 1.5)
    return norm(reverb(y.astype(np.float32), .18, .5), .75)
def ep14_burble(n=9, d=1.6, seed=1403):
    """gas burble: rising underwater bubbles (resonant pitch-up blips) over a low wobbly gurgle."""
    y = np.zeros(int(d * SR), np.float32); rng_ = np.random.default_rng(seed)
    for i in range(n):
        s = int((i / n * .8 + .05 * rng_.random()) * d * SR); dd = .07 + .05 * rng_.random()
        f0 = 300 + 500 * rng_.random()
        b = chirp(dd, f0, f0 * 2.4) * env(int(dd * SR), .004, dd * .8, 2)
        y[s:s + len(b)] += b[:len(y) - s] * (.5 + .5 * rng_.random())
    g = lp(noise(d, seed + 1), 260) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t_(d))) * 1.6
    y += (g * env(len(g), .1, d * .7, 1.5)).astype(np.float32)
    return norm(reverb(y, .3, .8), .7)
def ep14_beam(d=1.4, seed=1404):
    """searchlight sweep: airy filtered-noise swell with a faint glassy shimmer (two detuned high sines)."""
    t = t_(d); n_ = sweep_bp(noise(d, seed), 600, 2600, q=3) * env(len(t), d * .45, d * .5, 1.2)
    sh = (np.sin(2 * np.pi * 2093 * t) + np.sin(2 * np.pi * 2101 * t)) * .08 * env(len(t), d * .4, d * .5, 1.2)
    return norm(reverb((n_ + sh).astype(np.float32), .35, 1.0), .6)
LIB.update(ep14_creak=ep14_creak, ep14_stretch=ep14_stretch, ep14_burble=ep14_burble, ep14_beam=ep14_beam)

# ================================================================ EP15 (flamingo makeover) signature sounds
def ep15_shutter(seed=1501):
    """signature: instant-camera shutter 'snap': two sharp mechanical clicks (leaf shutter open/close) + a short motor whirr + flash whine."""
    d = .55; y = np.zeros(int(d * SR), np.float32)
    for k, (s, g) in enumerate(((0.0, 1.0), (.045, .7))):
        cl = bp(noise(.02, seed + k), 1800, 7000) * env(int(.02 * SR), .0003, .005) * g
        thunk = np.sin(2 * np.pi * 180 * t_(.04)) * env(int(.04 * SR), .0005, .012) * .6 * g
        i = int(s * SR); y[i:i + len(cl)] += cl; y[i:i + len(thunk)] += thunk
    t = t_(.22); whirr = bp(noise(.22, seed + 5), 500, 1600) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 60 * t))) * env(len(t), .01, .12, 2) * .35
    i = int(.09 * SR); y[i:i + len(whirr)] += whirr
    whine = chirp(.3, 3000, 7500) * env(int(.3 * SR), .02, .2, 2) * .08; y[:len(whine)] += whine
    return norm(reverb(y, .15, .35, 5, 6000), .85)
def ep15_shimmer(d=1.0, seed=1502, up=True):
    """signature: glitter-shimmer sweep: a rising cascade of tiny glassy pings (Bb major pentatonic) over an airy filtered-noise swish."""
    y = np.zeros(int(d * SR), np.float32); r = np.random.default_rng(seed)
    base = [466.16, 523.25, 587.33, 698.46, 783.99]
    for i in range(22):
        u = i / 22; s = int(u * .75 * d * SR); f = base[i % 5] * 2 ** (2 + (u * 1.6 if up else 1.6 - u * 1.6) // 1 + (i % 5) / 50)
        L = int(.25 * SR); tt = t_(.25)
        y[s:s + L] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 22) * (.35 + .3 * r.random()))[:len(y) - s].astype(np.float32)
    sw = sweep_bp(noise(d, seed + 1), 2500 if up else 9000, 9000 if up else 2500, q=2) * np.sin(np.pi * np.linspace(0, 1, len(y))) * .25
    return norm(reverb(y + sw, .35, .9, 3, 9000), .6)
def ep15_pump(d=.22, seed=1503, f=140):
    """signature: rubbery piston-tongue pump: a wet low 'shlup' (pitch dipping 1.6f -> f) through a bandpassed bubbly squelch."""
    t = t_(d); fr = f * (1.6 - .6 * t / d)
    tone = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(len(t), .01, d * .5, 2) * .7
    wet = bp(noise(d, seed), 300, 1400) * env(len(t), .005, d * .4, 3) * (1 + .6 * np.sin(2 * np.pi * 38 * t))
    return norm(lp((tone + wet * .8).astype(np.float32), 2600), .7)
LIB.update(ep15_shutter=ep15_shutter, ep15_shimmer=ep15_shimmer, ep15_pump=ep15_pump)

# ------------------------------------------------------------------ EP16 (arcade): 8-bit power-up arpeggio, coin chime, heart pump-up, power-down
def _ep16_square(f, d, duty=.5):
    t = t_(d); ph = (np.cumsum(np.full(len(t), f) if np.isscalar(f) else f) / SR) % 1
    return np.where(ph < duty, 1.0, -1.0).astype(np.float32)
def ep16_powerup(n=8, step=.045, seed=1601, root=440.0):
    """signature: 8-bit power-up: fast rising square-wave arpeggio (A minor -> major lift) with a pitch-swept tail; band-limited, soft reverb."""
    semis = [0, 3, 7, 12, 15, 19, 24, 28, 31, 36][:n]; d = n * step + .35
    y = np.zeros(int(d * SR), np.float32)
    for i, s in enumerate(semis):
        f = root * 2 ** (s / 12); L = step + .03; x = _ep16_square(f, L, .25) * env(int(L * SR), .002, L * .6, 2) * (.5 + .5 * i / n)
        a = int(i * step * SR); y[a:a + len(x)] += x[:len(y) - a]
    tail = _ep16_square(root * 2 ** (semis[-1] / 12) * (1 + .03 * np.sin(2 * np.pi * 9 * t_(.35))), .35, .5) * env(int(.35 * SR), .005, .18, 2) * .5
    a = int(n * step * SR); y[a:a + len(tail)] += tail[:len(y) - a]
    return norm(reverb(lp(y, 7000), .18, .5, 5, 7000), .6)
def ep16_coin(seed=1602):
    """coin-insert chime: metallic clink (inharmonic partials) + two-note square 'ba-ding' (B5 -> E6)."""
    d = .55; y = np.zeros(int(d * SR), np.float32); t = t_(d)
    for f, g in ((2490, .5), (3920, .35), (5610, .25)): y += (np.sin(2 * np.pi * f * t) * np.exp(-t * 18) * g).astype(np.float32)
    for k, (f, s) in enumerate(((987.77, .05), (1318.5, .12))):
        L = .4 if k else .07; x = _ep16_square(f, L, .5) * env(int(L * SR), .002, L * .5, 3) * .35; a = int(s * SR); y[a:a + len(x)] += x[:len(y) - a]
    return norm(reverb(lp(y, 9000), .2, .5, 5, 8000), .55)
def ep16_heartpump(n=2, gap=.28, seed=1603, big=1.0):
    """signature: heart 'pump-up' thump: lub-dub low sine thumps (pitch drop) with a rubbery inflating squeak rising per beat."""
    d = n * (gap + .25) + .4; y = np.zeros(int(d * SR), np.float32)
    for i in range(n):
        for k, (dt, f0, g) in enumerate(((0, 95, 1.0), (.14, 120, .7))):
            L = .22; tt = t_(L); fr = f0 * (1.8 - .8 * np.minimum(1, tt / .05))
            x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(len(tt), .002, .09, 3) * g * big
            a = int((i * (gap + .14) + dt) * SR); y[a:a + len(x)] += x.astype(np.float32)[:len(y) - a]
        sq = chirp(.16, 300 + 120 * i, 620 + 200 * i, wave="tri") * env(int(.16 * SR), .02, .08, 2) * .18
        a = int((i * (gap + .14) + .05) * SR); y[a:a + len(sq)] += sq[:len(y) - a]
    return norm(reverb(lp(y, 3000), .12, .4, 6, 3000), .85)
def ep16_powerdown(d=.9, seed=1604):
    """power-down: falling square-wave glide with a slow wobble and a bit-crushed fizz."""
    t = t_(d); f = 880 * (110 / 880) ** (t / d) * (1 + .04 * np.sin(2 * np.pi * 7 * t))
    x = _ep16_square(f, d, .5) * env(len(t), .005, d * .6, 1.5) * .5
    fz = bp(noise(d, seed), 1500, 6000) * env(len(t), .01, d * .3, 3) * .15
    y = np.round((x + fz) * 8) / 8
    return norm(reverb(lp(y.astype(np.float32), 5000), .15, .5, 5, 5000), .6)
def ep16_glitch(d=.35, seed=1605):
    """digital glitch stutter (8 chopped noise/square grains)."""
    y = np.zeros(int(d * SR), np.float32); r = np.random.default_rng(seed); g = int(d * SR / 8)
    for i in range(8):
        if r.random() < .7:
            x = (_ep16_square(r.uniform(200, 1600), g / SR, .5) * .4 + bp(noise(g / SR, seed + i), 800, 5000) * .4) * env(g, .001, g / SR * .5, 2)
            y[i * g:i * g + g] += x[:g]
    return norm(y, .55)
LIB.update(ep16_powerup=ep16_powerup, ep16_coin=ep16_coin, ep16_heartpump=ep16_heartpump, ep16_powerdown=ep16_powerdown, ep16_glitch=ep16_glitch)

# ------------------------------------------------------------------ EP17 owl pellet
def ep17_rewind(d=1.4, seed=1701):
    """signature: clock-hands rewind: a ratchet of ticks speeding up (rate 8 -> 40 Hz) with pitch falling, over a soft gear whirr."""
    t = t_(d); rate = 8 + 32 * (t / d) ** 1.5
    ph = np.cumsum(rate / SR); clicks = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    tick_ = bp(clicks, 2200, 5200) * 3 + bp(clicks, 700, 1400) * 1.2
    f = 520 * (0.55 ** (t / d)); wh = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) * .12
    air = bp(noise(d, seed), 1500, 6000) * .08
    y = (tick_ + wh + air) * env(len(t), .05, d * .95, 1.0)
    return norm(reverb(y.astype(np.float32), .2, .6, 4, 5000), .8)

def ep17_swoop(d=.8, seed=1702):
    """signature: near-silent owl swoop: a soft feathery whoosh (low-passed noise swelling and fading) with a faint fluttering texture."""
    t = t_(d); n = noise(d, seed)
    shape = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    y = sweep_bp(n, 300, 1400, q=1.2) * shape * (1 + .25 * np.sin(2 * np.pi * 11 * t))
    y += lp(noise(d, seed + 1), 260) * shape * .6
    return norm(reverb(y.astype(np.float32), .25, .8, 3.5, 3000), .7)

def ep17_squeeze(n=3, gap=.26, seed=1703):
    """signature: squishy gizzard compactor: n wet squeezes (falling rubbery tone + low-passed squish noise + tiny crackle of bones)."""
    d = n * gap + .4; out = np.zeros(int(d * SR), np.float32); rng_ = np.random.default_rng(seed)
    for i in range(n):
        dd = .3; t = t_(dd)
        f = 180 * (0.6 ** (t / dd)) * (1 + .1 * i)
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * t))
        sq = lp(noise(dd, seed + i), 700) * .8
        cr = (rng_.random(len(t)) > .997).astype(np.float32); cr = bp(cr, 2500, 6000) * 2.5
        y = (tone * .7 + sq + cr) * env(len(t), .02, .22, 2.0)
        s = int(i * gap * SR); out[s:s + len(y)] += y
    return norm(reverb(out, .18, .5, 4, 2500), .85)

def ep17_hack(seed=1704):
    """soft cartoon 'hack' puff: short throaty band-passed noise burst + a little rising pop as the pellet leaves."""
    d = .35; t = t_(d)
    b = bp(noise(d, seed), 350, 1600) * env(len(t), .004, .12, 3.0)
    tone = np.sin(2 * np.pi * np.cumsum(220 * (1.4 ** (t / d))) / SR) * env(len(t), .004, .08, 3) * .4
    p = pop(900, .1)[:int(.2 * SR)]; y = pad((b + tone).astype(np.float32), .45); i0 = int(.12 * SR); y[i0:i0 + len(p)] += p[:len(y) - i0] * .5
    return norm(reverb(y, .15, .4), .85)

LIB.update(ep17_rewind=ep17_rewind, ep17_swoop=ep17_swoop, ep17_squeeze=ep17_squeeze, ep17_hack=ep17_hack)

# ------------------------------------------------------------------ EP18 sounds (eel escape)
def ep18_wriggle(d=.9, seed=1801, n=5):
    """signature: rubbery eel wriggle: n quick squeaky slides (wobbling band-passed tone, alternating up/down) over a slippery wet hiss."""
    out = np.zeros(int(d * SR), np.float32); g = d / n
    for i in range(n):
        dd = g * 1.1; t = t_(dd); up = i % 2 == 0
        f0, f1 = (700, 1150) if up else (1100, 680)
        f = f0 * (f1 / f0) ** (t / dd) * (1 + .06 * np.sin(2 * np.pi * 38 * t))
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        y = bp(tone.astype(np.float32), 500, 2600) * env(len(t), .015, dd * .8, 1.6) * .6
        s = int(i * g * SR); out[s:s + len(y)] += y[:len(out) - s]
    out += bp(noise(d, seed), 2500, 7000) * .05 * env(len(out), .05, d * .9, 1.0)
    return norm(reverb(out, .18, .5, 4, 4000), .75)

def ep18_flup(seed=1802):
    """signature: gill-cover 'flup': a soft fleshy flap (low thump) + a short water-burble out of the slit."""
    d = .4; t = t_(d)
    th = np.sin(2 * np.pi * np.cumsum(150 * (0.6 ** (t / .15))) / SR) * env(len(t), .003, .09, 3.0)
    fl = lp(noise(d, seed), 900) * env(len(t), .002, .05, 4) * .7
    bub = np.zeros(len(t), np.float32)
    for k in range(4):
        s = int((.06 + .05 * k) * SR); dd = .05; tt = t_(dd)
        b = np.sin(2 * np.pi * np.cumsum(500 + 900 * tt / dd + 120 * k) / SR) * np.exp(-tt * 60)
        bub[s:s + len(b)] += b[:len(bub) - s] * .35
    return norm(reverb((th + fl + bub).astype(np.float32), .2, .5, 4, 3000), .85)

def ep18_stopwatch(n=8, gap=.11, seed=1803):
    """signature: mission stopwatch: a clicky start button then n fast mechanical ticks (bright metal) with a tiny ring."""
    d = n * gap + .4; out = np.zeros(int(d * SR), np.float32)
    b = bp(noise(.03, seed), 900, 3000) * env(int(.03 * SR), .001, .02, 3) * 1.2; out[:len(b)] += b
    for i in range(n):
        dd = .05; t = t_(dd)
        y = (np.sin(2 * np.pi * 3400 * t) * .4 + bp(noise(dd, seed + i), 3000, 8000)) * np.exp(-t * 120)
        s = int((.08 + i * gap) * SR); out[s:s + len(y)] += y.astype(np.float32)
    return norm(reverb(out, .12, .4, 5, 6000), .7)

LIB.update(ep18_wriggle=ep18_wriggle, ep18_flup=ep18_flup, ep18_stopwatch=ep18_stopwatch)

# ------------------------------------------------------------------ EP19 pill journey signature sounds
def ep19_chirp(seed=1901):
    """signature: soft two-tone telemetry chirp at each checkpoint (rounded sine blips, 1175 then 1568 Hz, small room)."""
    out = np.zeros(int(.45 * SR), np.float32)
    for i, f in enumerate((1175, 1568)):
        d = .09; t = t_(d); y = (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t)) * env(len(t), .006, .08, 2.5)
        i0 = int(i * .11 * SR); out[i0:i0 + len(y)] += y.astype(np.float32)
    return norm(reverb(out, .18, .5, 4, 6000), .55)

def ep19_fizz(d=1.1, seed=1902):
    """signature: capsule-shell fizz: a dense crackle of tiny bubble pops (random high pitched blips) over hissing noise that fades."""
    t = t_(d); r = np.random.default_rng(seed); out = np.zeros(len(t), np.float32)
    hiss = hp(noise(d, seed), 3500) * .18 * np.exp(-t * 2.2) * np.clip(t / .03, 0, 1)
    for k in range(int(70 * d)):
        t0 = r.random() ** 1.6 * d * .9; f = 1800 + 3500 * r.random(); dd = .02 + .02 * r.random(); tt = t_(dd)
        b = np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * tt / dd)) / SR) * env(len(tt), .001, dd * .9, 3) * (.3 + .5 * r.random())
        i0 = int(t0 * SR); out[i0:i0 + len(b)] += b[:len(out) - i0].astype(np.float32)
    return norm(reverb((out * np.exp(-t * 1.5) + hiss).astype(np.float32), .2, .6, 4, 7000), .7)

def ep19_scan(d=1.0, seed=1903):
    """signature: liver scanner sweep: a gentle rising-then-falling sine glide with a soft tremolo and airy band noise."""
    t = t_(d); f = 520 + 380 * np.sin(np.pi * t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.65 + .35 * np.sin(2 * np.pi * 9 * t))
    y = y * .5 + bp(noise(d, seed), 900, 2600) * .12
    return norm(reverb((y * env(len(t), .08, d * .9, 1.2)).astype(np.float32), .3, .8, 3.5, 5000), .55)

LIB.update(ep19_chirp=ep19_chirp, ep19_fizz=ep19_fizz, ep19_scan=ep19_scan)

# ---------------------------------------------------------------- EP20 (seaside night court)
def ep20_gavel(n=2, gap=.16, seed=2001):
    """signature: wooden gavel knocks: hard click transient + hollow wood body (resonant band 600-900 Hz) + short room tail."""
    r = np.random.default_rng(seed); out = np.zeros(int((n * gap + .6) * SR), np.float32)
    for i in range(n):
        d = .18; t = t_(d)
        click = hp(noise(.012, seed + i), 2500) * env(int(.012 * SR), .0005, .01, 6) * .9
        f = 720 * (1 + .04 * r.standard_normal())
        body = (np.sin(2 * np.pi * f * t) * .7 + np.sin(2 * np.pi * f * 2.31 * t) * .25 + bp(noise(d, seed + 9 + i), 400, 1400) * .5) * env(len(t), .001, .09, 5)
        thump = np.sin(2 * np.pi * 140 * t) * env(len(t), .001, .06, 4) * .6
        y = body + thump; y[:len(click)] += click
        i0 = int(i * gap * SR); out[i0:i0 + len(y)] += (y * (1 if i == n - 1 else .8)).astype(np.float32)
    return norm(reverb(out, .22, .7, 4, 5000), .85)

def ep20_inkstamp(seed=2002):
    """signature: rubber stamp on paper: a soft low thunk + a papery slap + a tiny sticky peel-off."""
    d = .5; t = t_(d)
    thunk = np.sin(2 * np.pi * np.cumsum(170 * np.exp(-t * 9) + 70) / SR) * env(len(t), .001, .12, 4)
    slap = bp(noise(d, seed), 1200, 5000) * env(len(t), .0008, .04, 6) * .8
    peel = np.zeros(len(t)); i0 = int(.22 * SR); pd = int(.07 * SR)
    peel[i0:i0 + pd] = hp(noise(.07, seed + 3), 3000) * env(pd, .01, .06, 2) * .25
    return norm(reverb((thunk + slap + peel).astype(np.float32), .15, .5, 4, 6000), .85)

def ep20_ptoo(d=.9, seed=2003):
    """signature: whale spit 'ptoo': a lip-pop burst (pitch-dropping pop) into a big watery spray burble of bubbles."""
    t = t_(d); r = np.random.default_rng(seed)
    pop_ = np.sin(2 * np.pi * np.cumsum(900 * np.exp(-t * 30) + 180) / SR) * env(len(t), .001, .07, 5)
    spray = bp(noise(d, seed), 700, 4500) * env(len(t), .01, d * .8, 2.2) * .5
    bub = np.zeros(len(t))
    for k in range(40):
        t0 = r.random() * d * .8; f = 300 + 900 * r.random(); dd = .03 + .03 * r.random(); tt = t_(dd)
        b = np.sin(2 * np.pi * np.cumsum(f * (1 + 2 * tt / dd)) / SR) * env(len(tt), .002, dd * .9, 3) * (.2 + .3 * r.random())
        i0 = int(t0 * SR); bub[i0:i0 + len(b)] += b[:len(bub) - i0]
    return norm(reverb((pop_ + spray + bub * np.exp(-t * 2)).astype(np.float32), .25, .8, 3.5, 5000), .8)

LIB.update(ep20_gavel=ep20_gavel, ep20_inkstamp=ep20_inkstamp, ep20_ptoo=ep20_ptoo)

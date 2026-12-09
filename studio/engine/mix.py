"""Mixer: VO + ducked music + SFX cues, loop-wrapped, -14 LUFS, true-peak safe."""
import os, json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly
from engine import sfx as SFX, music as MUS
SR = 48000

def db(x): return 10 ** (x / 20)

def build_mix(d, C, TL, out, report=False):
    END = TL["end"]; N = int(round(END * SR))
    vo, vsr = sf.read(os.path.join(d, "build", "vo.wav"), dtype="float32")
    vo = resample_poly(vo, SR // 8000, vsr // 8000).astype(np.float32)[:N]; vo = np.pad(vo, (0, N - len(vo)))
    # music
    mus = C.music(TL, END)                 # stereo float32 length N
    mus = mus[:N] if len(mus) >= N else np.pad(mus, ((0, N - len(mus)), (0, 0)))
    if hasattr(C, "music_fx"): mus = C.music_fx(mus, TL)
    # sidechain duck from VO envelope (attack 30 ms, release 250 ms)
    e = np.abs(vo); k = int(.03 * SR); e = np.convolve(e, np.ones(k) / k, "same")
    env = np.zeros_like(e); a_r = np.exp(-1 / (.25 * SR)); a_a = np.exp(-1 / (.03 * SR)); v = 0.0
    thr = 0.02
    for i in range(0, N, 64):
        tgt = 1.0 if e[i] > thr else 0.0
        v = tgt + (v - tgt) * (a_a if tgt > v else a_r) ** 64; env[i:i + 64] = v
    duck = db(-C.DUCK_DB * 1.0) ** env
    mus = mus * duck[:, None] * db(C.MUSIC_DB)
    # sfx
    fx = np.zeros((N, 2), np.float32)
    for t, name, gdb, kw, pan in C.cues(TL):
        x = SFX.LIB[name](**kw) if isinstance(name, str) else name
        x = x * db(gdb); s = int(round(t * SR)) % N
        l, r = np.sqrt(.5 * (1 - pan)), np.sqrt(.5 * (1 + pan))
        for j in range(0, len(x), N - s if s else N):
            pass
        idx = (np.arange(len(x)) + s) % N           # wrap past END -> start (seamless loop)
        np.add.at(fx[:, 0], idx, x * l); np.add.at(fx[:, 1], idx, x * r)
    voS = np.stack([vo, vo], 1) * db(C.VO_DB)
    mix = voS + mus + fx
    # loudness to -14 LUFS, then soft limiter at -1.5 dBTP-ish
    meter = pyln.Meter(SR)
    L = meter.integrated_loudness(mix); mix = mix * db(-14 - L)
    lim = db(-1.5); mix = np.tanh(mix / lim) * lim
    L2 = meter.integrated_loudness(mix); mix = mix * db(-14 - L2)
    ceil = getattr(C, "PEAK_CEIL_DB", None)        # optional per-episode ceiling (leaves headroom for AAC/true-peak overshoot)
    if ceil is not None:
        top, thr = db(ceil - 0.3), db(ceil - 3.0)          # soft knee: only peaks above thr are bent toward top
        for _ in range(4):
            a = np.abs(mix); over = a > thr
            mix = np.where(over, np.sign(mix) * (thr + (top - thr) * np.tanh((a - thr) / (top - thr))), mix)
            mix = mix * db(-14 - meter.integrated_loudness(mix))
        mix = np.clip(mix, -db(ceil), db(ceil))
    mix = np.clip(mix, -0.99, 0.99)
    sf.write(out, mix, SR, subtype="PCM_24")
    st = {"lufs": round(meter.integrated_loudness(mix), 2), "peak_db": round(20 * np.log10(np.abs(mix).max() + 1e-9), 2)}
    if report:
        voiced = env > .9
        vo_r = 20 * np.log10(np.sqrt((voS[voiced] ** 2).mean()) + 1e-9); mu_r = 20 * np.log10(np.sqrt((mus[voiced] ** 2).mean()) + 1e-9)
        st["vo_over_music_db"] = round(vo_r - mu_r, 1)
        st["loop_seam_jump"] = round(float(np.abs(mix[0] - mix[-1]).max()), 3)
    return st

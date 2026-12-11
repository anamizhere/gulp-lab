"""EP12: Whisper glues the short 'Gulp!' onto 'Tomorrow?' (zero-length word). Measure those onsets from the VO waveform instead
(first voiced 10 ms frame after the given time, after >= min_gap s of silence). Used by scenes.py and cues.py."""
import os, numpy as np, soundfile as sf
_A = {}
def onset(d, t_from, min_gap=0.15, thr_db=-40):
    if d not in _A: _A[d] = sf.read(os.path.join(d, "build", "vo.wav"))
    a, sr = _A[d]; fr = int(.01 * sr); i = int(t_from * sr) // fr; quiet = 0
    while (i + 1) * fr < len(a):
        on = np.sqrt((a[i * fr:(i + 1) * fr] ** 2).mean()) > 10 ** (thr_db / 20)
        if on and quiet * .01 >= min_gap: return i * .01
        quiet = 0 if on else quiet + 1; i += 1
    return t_from
def gulp_tomorrow(d, thousand_s):
    g = onset(d, thousand_s + .3); return g, onset(d, g + .1, min_gap=.25)

"""Original music: MIDI written with mido, rendered by FluidSynth with FluidR3_GM. Loops exactly over END."""
import os, subprocess, tempfile, numpy as np, soundfile as sf, mido
SR = 48000
def sf2():
    for p in [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sf2", "FluidR3_GM.sf2"), "/usr/share/sounds/sf2/FluidR3_GM.sf2"]:
        if os.path.exists(p): return p
    raise FileNotFoundError("FluidR3_GM.sf2 (run setup.py)")

NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def n(name):  # "F4" -> midi
    return 12 * (int(name[-1]) + 1) + NOTE[name[:-1]]

class Song:
    """events in beats: add(track, beat, dur_beats, note, vel). Tracks: dict name->(channel, program)."""
    def __init__(self, bpm, tracks, tpb=480):
        self.bpm, self.tpb, self.tracks = bpm, tpb, tracks
        self.ev = {k: [] for k in tracks}
    def add(self, tr, beat, dur, note, vel=90):
        self.ev[tr].append((beat, dur, note, vel))
    def write(self, path):
        mf = mido.MidiFile(ticks_per_beat=self.tpb)
        meta = mido.MidiTrack(); meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(self.bpm))); mf.tracks.append(meta)
        for name, (ch, prog, vol, pan, rev) in self.tracks.items():
            t = mido.MidiTrack(); mf.tracks.append(t)
            if ch != 9: t.append(mido.Message("program_change", channel=ch, program=prog, time=0))
            for cc, v in ((7, vol), (10, pan), (91, rev)): t.append(mido.Message("control_change", channel=ch, control=cc, value=v, time=0))
            msgs = []
            for b, d, note, vel in self.ev[name]:
                msgs.append((int(b * self.tpb), 1, note, vel)); msgs.append((int((b + d) * self.tpb), 0, note, 0))
            msgs.sort(key=lambda m: (m[0], m[1]))
            last = 0
            for tk, on, note, vel in msgs:
                t.append(mido.Message("note_on" if on else "note_off", channel=ch, note=note, velocity=vel, time=tk - last)); last = tk
        mf.save(path)

def render(song, seconds, loop=True, gain=0.5):
    """Render to float32 stereo @48k, exactly `seconds` long; reverb/decay tail wrapped to the start for a seamless loop."""
    tmp = tempfile.mkdtemp(); mid = os.path.join(tmp, "m.mid"); wav = os.path.join(tmp, "m.wav")
    song.write(mid)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", str(gain), "-r", str(SR), "-F", wav, sf2(), mid], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    a, sr = sf.read(wav, dtype="float32")
    if a.ndim == 1: a = np.stack([a, a], 1)
    N = int(round(seconds * SR)); out = np.zeros((N, 2), np.float32)
    head = a[:N]; out[:len(head)] += head
    if loop and len(a) > N:
        tail = a[N:N * 2]; out[:len(tail)] += tail
    return out

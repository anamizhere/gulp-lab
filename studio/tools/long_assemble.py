"""Lay the LONG chapters on one timeline: cold open -> title sting -> 6 x (exhibit card + chapter VO) -> outro -> end tail.
Reads episodes/long_deepdive/chN/build/{timeline.json,vo.wav}; writes long_deepdive/build/{timeline.json,vo.wav}.
python tools/long_assemble.py"""
import os, sys, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from build import load, B
D = os.path.join(os.path.dirname(__file__), "..", "episodes", "long_deepdive"); S = load(D, "script")
LEAD = {"ch0": 0.0, "ch7": 1.2}        # pre-roll before a chapter's VO (exhibit chapters use CARD)
CARD, TITLE, END_TAIL, GAP = 3.0, 4.2, 4.0, 0.5
t, parts, lines, words, chapters, temp = 0.0, [], {}, [], [], False
sr = 24000
for i, (cid, card, num, _) in enumerate(S.CHAPTERS):
    cd = os.path.join(D, cid); TL = json.load(open(os.path.join(cd, "build", "timeline.json")))
    a, sr = sf.read(os.path.join(cd, "build", "vo.wav")); temp |= os.path.exists(os.path.join(cd, "build", "TEMP_VO"))
    pre = LEAD.get(cid, CARD); s = t + pre
    chapters.append({"id": cid, "card": card, "num": num, "start": round(t, 3), "vo": round(s, 3), "end": round(s + TL["end"], 3)})
    for lid, L in TL["lines"].items(): lines[lid] = {**L, "s": round(s + L["s"], 3), "e": round(s + L["e"], 3), "ch": cid}
    words += [{**w, "s": round(s + w["s"], 3), "e": round(s + w["e"], 3)} for w in TL["words"]]
    parts.append((s, a)); t = s + TL["end"]
    t += TITLE if cid == "ch0" else GAP
    if cid == "ch0": chapters.append({"id": "title", "card": "", "num": "", "start": round(t - TITLE, 3), "vo": round(t, 3), "end": round(t, 3)})
end = round(round((t - GAP + END_TAIL) * 30) / 30, 4)
vo = np.zeros(int(end * sr) + sr)
for s, a in parts: i = int(s * sr); vo[i:i + len(a)] += a
sf.write(B(D, "vo.wav"), vo[:int(end * sr)], sr)
TL = {"end": end, "frames": int(round(end * 30)), "lines": lines, "words": words, "chapters": chapters, "whole_vo": True, "temp_vo": temp}
json.dump(TL, open(B(D, "timeline.json"), "w"), indent=1)
for c in chapters: print(f"{c['id']:6s} {c['start']:7.2f} vo {c['vo']:7.2f} -> {c['end']:7.2f}  {c['card']}")
print(f"END {end}s ({end/60:.2f} min) frames {TL['frames']}", "TEMP VO" if temp else "")

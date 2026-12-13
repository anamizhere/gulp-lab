"""Write out/long_deepdive_upload.md from the final LONG timeline (chapter timestamps are computed, never typed by hand).
python tools/long_package.py"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from build import B
D = os.path.join(os.path.dirname(__file__), "..", "episodes", "long_deepdive")
TL = json.load(open(B(D, "timeline.json"))); CH = {c["id"]: c for c in TL["chapters"]}
NAMES = [("ch0", "The fish that ate a fish 4× its length"), ("ch1", "Exhibit 1: The pelican's fishing net"), ("ch2", "Exhibit 2: The frog that swallows with its eyes"),
         ("ch3", "Exhibit 3: The sea star's travelling stomach"), ("ch4", "Exhibit 4: 30,000 ants and no teeth"),
         ("ch5", "Exhibit 5: The black swallower's balloon belly"), ("ch6", "Exhibit 6 (new): The python's growing heart"), ("ch7", "Which gulp surprised you most?")]
def ts(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
chap = "\n".join(f"{ts(0 if cid == 'ch0' else CH[cid]['start'])} {name}" for cid, name in NAMES)
desc = f"""How do animals swallow prey whole, even prey bigger than themselves? 😳 Take a night tour of the Hall of Impossible Gulps: six animals, six impossible swallows, from a pelican's 3-gallon pouch to a deep-sea fish that ate one four times its length. Our newest exhibit is a python whose heart grows about 40% after a big meal, and what scientists learned from its blood.

{chap}

Sources:
Audubon, how brown pelicans dive: https://www.audubon.org/news/how-brown-pelicans-dive-after-fish-without-breaking-their-necks
Georgia Tech, the frog tongue is a high-speed adhesive: https://physics.gatech.edu/node/6454
NOAA Ocean Service, sea stars: https://oceanservice.noaa.gov/facts/starfish.html
National Geographic, giant anteater: https://www.nationalgeographic.com/animals/mammals/facts/giant-anteater
Riquelme et al. 2011, Science (python heart growth): https://pmc.ncbi.nlm.nih.gov/articles/PMC3383835

All animation and music are drawn and composed by code; narration is a synthetic voice.

#animalfacts #wildlife #animals #nature #wildlifedocumentary #deepsea #science #biology"""
md = f"""# LONG upload package: Deep Dive, Animals That Swallow the Impossible (16:9, {TL['end'] / 60:.1f} min)

## Title
Animals That Swallow the Impossible 😳

Alternatives: `6 Animals That Swallow Things Way Too Big 😳` · `Animals That Swallow Prey Whole 🐍` (searchable fallback)
Research (12 Dec, YouTube Data API, top videos for 'animals that swallow prey whole' and related): episodes/long_deepdive/research/yt_seo_12dec.json.
Top hashtags there: #wildlife #animals #animalfacts #nature #deepsea #documentary #wildlifedocumentary; top tags: animal facts, wildlife documentary, animal kingdom, deep sea creatures.

## Description
```
{desc}
```

## Tags
animals that swallow prey whole, animals that swallow the impossible, animal facts, wildlife documentary, animal kingdom, deep sea creatures, black swallower, python heart grows, how frogs swallow, giant anteater tongue, animls that swallow, gulp lab

## Settings
Category: 24 (Entertainment) · Language: English · Altered content: No (code-drawn animation + TTS) · Made for kids: No · Playlist: Animals That Gulp 🐾 · Thumbnail: out/long_deepdive_thumbnail.png

## Pinned comment
Which gulp surprised you most: the net, the eyeball, the stomach, the tongue, the balloon or the heart? 👇

## Publish
Sun 3 Jan 2027 14:00 UTC (private + publishAt). EP16 (python heart Short) goes public after this video.
"""
open(os.path.join(os.path.dirname(__file__), "..", "out", "long_deepdive_upload.md"), "w").write(md)
print(chap); print("desc chars", len(desc))

"""EP15 character test sheet (flamingo poses/colours, chick, shrimp, algae, nest, beak cut-away, meter, photo, carrot). python tools/charsheet_ep015.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
PAL = dict(top=hexc("#ffb8c8"), mid=hexc("#ffd6c2"), low=hexc("#fff0e0"), sun=hexc("#fff4c8"), salt=hexc("#fbf6f0"),
           water=hexc("#46d8d0"), water2=hexc("#178f9c"), flock=hexc("#ff8fb4"))
s = skia.Surface(2160, 1920); c = s.getCanvas()
props.ep15_lagoon_bg(c, 1.0, PAL, horizon=600)
chars.ep15_flamingo(c, 300, 560, .55, .7, pink=1.0)
chars.ep15_flamingo(c, 800, 560, .55, .7, pink=.45, head_down=.5)
chars.ep15_flamingo(c, 1300, 560, .55, .7, pink=1.0, head_down=1.0, tuck=0)
chars.ep15_flamingo(c, 1850, 560, .55, .7, pink=.1, base=chars.EP15_WHITE, wide=1, tuck=1.0)
props.ep15_water_fg(c, 1.0, 850, a=.5, ripple_x=1500)
props.ep15_nest(c, 300, 1350, .7, 1)
chars.ep15_chick(c, 300, 1180, .8, .7)
chars.ep15_chick(c, 750, 1250, .7, .7, facing=-1, crop=.6, beak_open=.6, wide=.6)
for i in range(3): chars.ep15_shrimp2(c, 1050 + i * 130, 1100 + 60 * i, 120, .5 + i, rot=20 * i, glow=i / 2)
for i in range(5): props.ep15_algae(c, 1100 + i * 50, 1320, 18, 1, seed=i)
props.ep15_beak_cutaway(c, 1750, 1150, .6, 1, pump=.6)
props.ep15_meter(c, 650, 1600, 600, .62, 1)
props.ep15_photo(c, 1300, 1600, 320, -6, 1, draw_fn=lambda cc, r: chars.ep15_chick(cc, r.centerX(), r.centerY() + 30, .5, .7), label="BEFORE")
props.ep15_carrot(c, 1750, 1650, .8, 1, rot=20)
props.ep15_sparkle(c, 1950, 1500, 50, 1)
p = "out/stills/charsheet_ep015.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

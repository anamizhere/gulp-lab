"""EP19 character test sheet (capsule poses + open, particles, liver + scan, velvet villi, HUD, body map, floor grid). python tools/charsheet_ep019.py"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas(); T = 1.0
props.ep19_stomach_bg(c, T, pool_y=1500)
chars.ep19_capsule(c, 520, 260, .9, T, rot=-10, look=(.5, 0))
chars.ep19_capsule(c, 520, 560, .7, T, rot=20, worried=1, look=(-.3, -.6))
chars.ep19_capsule(c, 520, 850, .8, T, open_=1)
chars.ep19_capsule(c, 520, 1130, .7, T, squash=1, rot=90)
for i in range(8): chars.ep19_particle(c, 120 + i * 90, 1400, 16, T, changed=i / 7)
c.save(); c.translate(1080, 0); c.clipRect(skia.Rect.MakeWH(1080, 1920))
props.ep19_body_map(c, 540, 1100, 1.0, T, k_route=.8, liver_hi=1, spread=.6)
c.restore()
chars.ep19_liver(c, 1600, 330, .8, T, scan=.6, scan_on=1)
for i in range(9): chars.ep19_villus(c, 1170 + i * 60, 1900, 220, 52, T, sway=math.sin(i), soak=(i % 3) / 2, lit=i == 4, gulp=.5 if i == 2 else 0)
props.ep19_floor_grid(c, 1820, 1650, 1, T, cell=50)
props.ep19_hud(c, T, depth=12.3, absorbed=.08, stage=2)
p = "out/stills/charsheet_ep019.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

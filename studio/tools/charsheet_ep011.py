"""EP11 character test sheet (droplet sub poses, villi, red blood cells, tunnel, kidney station, route map, exit door). python tools/charsheet_ep011.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas()
TP = dict(far=hexc("#1a0410"), wall=hexc("#8a1430"), near=hexc("#2a0612"), rib=hexc("#ff5a6e"), glow=hexc("#7ff4ff"))
c.save(); c.scale(1, 1); props.ep11_tunnel(c, 0.4, TP, speed=1.0); c.restore()
chars.ep11_droplet_sub(c, 330, 480, 1.0, 0.7, arms_up=1.0, mouth_open=.8, look=(0, .3))
chars.ep11_droplet_sub(c, 800, 480, .8, 0.7, arms_up=0.0, wave=1.0, mood=1, look=(.6, 0), tilt=.2)
chars.ep11_droplet_sub(c, 1200, 480, .8, 1.3, arms_up=.4, squash=.25, flag=False, look=(-.5, -.5), mouth_open=0)
for i in range(6):
    chars.ep11_villus(c, 1450 + i * 110, 900, 300 + 30 * (i % 3), 90, 0.5 + i, sway=.3 * math.sin(i), soak=1.0 if i % 2 else 0, seed=i, lit=.6 * (i % 2))
for i in range(4):
    chars.ep11_rbc(c, 300 + i * 170, 1000, 70, 0, rot=i * .4, tilt=.3 + .2 * i)
props.ep11_kidney_station(c, 700, 1450, .55, 0.7, filt=1, back=1, out=1, glow=.5)
props.ep11_route_map(c, 1300, 1450, 1.0, 0.7, k=2.4)
props.ep11_exit_door(c, 1650, 1550, .9, 0.7)
props.ep11_curved_arrow(c, [(1800, 1300), (2000, 1100), (1850, 950)], 1, 0)
SP = dict(top=hexc("#3a0a1c"), wall=hexc("#c2405a"), fold=hexc("#ff8a7a"), pool=hexc("#ffb36a"), glow=hexc("#ffd6a0"))
p = "out/stills/charsheet_ep011.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)
s2 = skia.Surface(W, H); c2 = s2.getCanvas()
props.ep11_stomach_bg(c2, .5, SP, slosh=.6)
VP = dict(glow=hexc("#ff6a6a"), plasma=hexc("#8a1022"), dark=hexc("#22040c"), wall=hexc("#5a0a1a"))
c2.save(); c2.clipRect(skia.Rect.MakeXYWH(0, 960, W, 960)); props.ep11_vessel_bg(c2, .5, VP); c2.restore()
s2.makeImageSnapshot().resize(540, 960).save("out/stills/charsheet_ep011_bg.png", skia.kPNG); print("out/stills/charsheet_ep011_bg.png")

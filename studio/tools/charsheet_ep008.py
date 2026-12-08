"""EP08 character test sheet (flytrap open/half/shut/x-ray, plant, fly poses, props). python tools/charsheet_ep008.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas()
pal = dict(top=hexc("#2a1a3a"), mid=hexc("#a1502a"), low=hexc("#1d2a12"), glow=hexc("#ffc46a"), far=hexc("#24182a"), grass=hexc("#4a5a22"), ground=hexc("#2e3a16"))
props.bog_bg(c, 1.0, pal)
chars.flytrap_head(c, 360, 420, .55, 0.7, open_=1.0, hairs_lit=(1,))
chars.flytrap_head(c, 1060, 420, .55, 0.7, open_=.45, squint=.4)
chars.flytrap_head(c, 1760, 420, .55, 0.7, open_=0.0, squint=.6, look=(-.5, .2))
chars.flytrap_head(c, 1760, 900, .55, 0.7, open_=0.0, xray=lambda cc: chars.fly(cc, 0, 0, .9, .7, kick=1, fear=1, xray=True), juices=.5, eyes=False)
chars.flytrap_plant(c, 500, 1850, .55, 0.5, open_=1.0)
chars.fly(c, 1000, 1000, 1.2, 0.3, look=(.5, .5))
chars.fly(c, 1300, 1000, 1.2, 0.3, buzz=1, fear=1, kick=1, look=(-.6, -.4))
props.led_counter(c, 1150, 1500, 1.0, 1.0, 2, t_change=.9, label="TOUCHES")
props.window_ring(c, 1500, 1500, 150, 1.0, 0, 3)
props.twig(c, 1850, 1300, 300, 0)
props.raindrop(c, 1850, 1500, 50, 0)
props.day_dial(c, 1850, 1800, 220, 1.0, .3)
p = "out/stills/charsheet_ep008.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

"""EP12 character test sheet (anteater poses, tongue, ants, mound, scoreboard, meters, stomach). python tools/charsheet_ep012.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
PAL = dict(top=hexc("#141036"), mid=hexc("#3a2a6a"), low=hexc("#2a1a10"), glow=hexc("#ffcf7a"), far=hexc("#0e0a24"), grass=hexc("#8a6a2a"),
           ground=hexc("#5a3e1a"), mound=hexc("#d9762a"), spot1=hexc("#ff4fa8"), spot2=hexc("#ffd86a"), moon=(800, 380))
s = skia.Surface(2160, 1920); c = s.getCanvas()
props.ep12_savanna_bg(c, 1.0, PAL)
chars.ep12_anteater(c, 560, 700, .62, 0.7, walk=1.0)
chars.ep12_anteater(c, 1640, 700, .62, 0.7, droop=1.0, look=(.6, .6))
tx, ty = chars.ep12_snout_tip(1640, 700, .62, droop=1.0)
chars.ep12_tongue(c, [(tx, ty), (tx + 80, ty + 30), (tx + 200, ty + 10), (tx + 260, ty - 40)], 0.7, w=16, ants=4, ant_s=.3)
chars.ep12_anteater(c, 1500, 1300, .5, 0.7, facing=-1, ouch=1.0)
chars.ep12_anteater(c, 600, 1300, .5, 0.7, xray=lambda cc: props.ep12_stomach(cc, 0, 0, .5, .7, squeeze=1))
for i, kw in enumerate([dict(), dict(walk=1), dict(angry=1), dict(angry=1, bite=1), dict(stuck=1)]):
    chars.ep12_ant(c, 200 + i * 220, 1500, 1.0, 0.5 + i * .1, **kw)
props.ep12_mound(c, 1900, 1850, .6, 1.0, hole=1.0, ants=6)
props.ep12_scoreboard(c, 650, 1720, .6, 1.0, 12345, t_change=.95)
props.ep12_flick_meter(c, 1150, 1700, 130, 1.0, 150)
props.ep12_clock(c, 1500, 1720, 110, 1.0, .6)
props.ep12_tape(c, 100, 1880, 900, 1880, 1.0, 0)
props.ep12_check(c, 1350, 1500, 1.0, 1.0)
p = "out/stills/charsheet_ep012.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

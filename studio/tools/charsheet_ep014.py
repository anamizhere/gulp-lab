"""EP14 character test sheet (black swallower poses, snake mackerel, props). python tools/charsheet_ep014.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
PAL = dict(top=hexc("#050818"), mid=hexc("#0a1030"), low=hexc("#04030c"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#0b0f2a"))
s = skia.Surface(2160, 1920); c = s.getCanvas()
c.save(); c.scale(2, 1); props.ep14_abyss_bg(c, .7, PAL); c.restore()
chars.ep14_swallower(c, 420, 330, .9, .3)
chars.ep14_swallower(c, 1200, 330, .9, .3, jaw=1.0, teeth_fold=0.0, mood="shock", look=(1, .3))
def meal(c, cx, cy, R):
    pts = chars.ep14_coil_meal(1.0, R, cx, cy)[::-1]
    chars.ep14_mackerel(c, pts, 26, .3, xray=False)
chars.ep14_swallower(c, 1850, 260, .7, .3, jaw=.6, teeth_fold=1.0, swim=.3)
chars.ep14_swallower(c, 500, 1050, 1.0, .3, belly=1.0, meal=meal, squint=.3)
chars.ep14_swallower(c, 1450, 1050, 1.0, .3, belly=1.0, meal=lambda c, cx, cy, R: chars.ep14_mackerel(c, chars.ep14_coil_meal(1, R, cx, cy)[::-1], 26, .3, xray=True), xray=True)
chars.ep14_mackerel(c, [(1100, 1700), (800, 1720), (400, 1690), (100, 1710)], 34, .3)
chars.ep14_mackerel(c, [(2100, 1500), (1900, 1520), (1700, 1560)], 34, .3, dizzy=1)
props.ep14_ruler(c, 1300, 1820, 700, 0, rot=0)
props.ep14_depth_gauge(c, 2080, 1100, .6, 0, .7)
props.ep14_gas_bubbles(c, .4, 1850, 1600, 160, 1.0)
props.ep14_plankton_burst(c, .6, 0, 300, 1500, seed=2)
os.makedirs("out/stills", exist_ok=True)
s.makeImageSnapshot().resize(1080, 960).save("out/stills/charsheet_ep014.png", skia.kPNG); print("out/stills/charsheet_ep014.png")
s2 = skia.Surface(W, H); c2 = s2.getCanvas()
props.ep14_abyss_bg(c2, .5, PAL); chars.ep14_swallower(c2, 540, 900, 1.2, .5, belly=.6)
props.ep14_darkness(c2, 540, 900, 520, 1.0); props.ep14_beam(c2, 980, 120, 540, 900, 380)
props.ep14_case_card(c2, 540, 1500, .9, .5, stamp_k=1.0)
s2.makeImageSnapshot().resize(540, 960).save("out/stills/charsheet_ep014_bg.png", skia.kPNG); print("ok")

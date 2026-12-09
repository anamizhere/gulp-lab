"""EP09 character test sheet (starfish top/xray, hump over clam with stomach, clam front/side, props). python tools/charsheet_ep009.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas()
pal = dict(top=hexc("#061430"), mid=hexc("#0c3358"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
props.seabed_bg(c, 1.0, pal)
chars.starfish(c, 330, 330, .9, 0.7, look=(.4, .3))
chars.starfish(c, 900, 330, .9, 0.7, mask=True, mouth="o", curl=.5, look=(-.5, 0))
chars.starfish(c, 1500, 330, .9, 0.7, xray=True, stomachs=1, cardiac_out=.4)
chars.clam(c, 400, 1000, 1.0, 1.2, gap=0, look=(.3, -.2))
chars.clam(c, 1000, 1000, 1.0, 1.2, gap=.5, strain=1, fear=1, look=(0, -.6))
chars.clam(c, 1700, 1000, 1.0, 1.2, gap=1, empty=True)
chars.clam(c, 560, 1650, 1.0, 1.2, gap=.35, strain=.6, fear=.6, look=(0,-.8))
chars.starfish_hump(c, 560, 1390, 1.0, 1.2, lift=.35, pull=1, stomach=.8)
chars.clam_side(c, 1500, 1560, .9, 1.0, gap=.6, meat=.8)
props.fatigue_meter(c, 1950, 700, .8, 1, .3, label="MUSCLE")
props.safe_dial(c, 1950, 1250, 110, 1, 40)
props.caliper(c, 1950, 1900, .6, 1, 40)
p = "out/stills/charsheet_ep009.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

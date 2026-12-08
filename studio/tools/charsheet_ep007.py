"""EP07 character test sheet (frog front/side/x-ray, cricket). python tools/charsheet_ep007.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas()
c.drawRect(skia.Rect.MakeWH(2160, 1920), lin((0, 0), (0, 1920), [hexc("#123d2a"), hexc("#06150f")]))
chars.frog_front(c, 520, 520, .55, 0.7)
chars.frog_front(c, 1560, 520, .55, 1.2, sink=1.0, legs_out=1.0, throat=.6)
chars.frog_side(c, 560, 1250, .6, 0.5, mouth=.6, tongue=dict(tx=800, ty=-500, ext=1.0))
chars.cricket(c, 1100, 860, .9, 0.3)
c.save(); c.clipRect(skia.Rect.MakeXYWH(1080, 1000, 1080, 920)); c.translate(1080, 0)
c.drawRect(skia.Rect.MakeXYWH(0, 1000, 1080, 920), P(hexc("#04182b")))
chars.frog_side(c, 280, 1800, .9, 0.5, xray=True, sink=0.0, prey_u=.2)
chars.frog_side(c, 820, 1800, .55, 0.5, xray=True, sink=1.0, prey_u=.8)
c.restore()
chars.frog_side(c, 300, 1880, .35, 0.5, sink=1.0, throat=.6)
p = "out/stills/charsheet_ep007.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

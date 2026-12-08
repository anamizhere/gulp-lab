"""Character test sheet. python tools/charsheet.py <name>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars
def sheet(path):
    s = skia.Surface(2160, 1920); c = s.getCanvas()
    c.drawRect(skia.Rect.MakeWH(2160, 1920), lin((0, 0), (0, 1920), [hexc("#0f3b5c"), hexc("#06192b")]))
    chars.pelican(c, 520, 860, 0.62, 0.7)
    chars.pelican(c, 1560, 860, 0.62, 1.3, head_rot=-8, neck=0.9, pouch=1.0, water=0.8, fish_u=0.4, bill_open=0.3)
    chars.pelican(c, 520, 1760, 0.62, 2.0, head_rot=-55, neck=0.8, pouch=0.4, swallow={"u": 0.5, "scale": 1}, look=(0.3, -1))
    chars.pelican(c, 1560, 1760, 0.62, 2.0, head_rot=-55, neck=0.8, pouch=0.4, swallow={"u": 0.5, "scale": 1}, xray=True)
    chars.gull(c, 1900, 1100, 0.8, 0.5, beak_open=.5)
    chars.pelican_dive(c, 1050, 330, 0.38, 0.3)
    chars.fish(c, 300, 1100, 260, 0.2)
    s.makeImageSnapshot().save(path, skia.kPNG)
if __name__ == "__main__":
    os.makedirs("out/stills", exist_ok=True); sheet("out/stills/charsheet.png"); print("out/stills/charsheet.png")

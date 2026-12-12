"""16:9 scale test for reused characters (LONG). GULP_FMT=16x9 python tools/charsheet_long.py -> out/long_charsheet.png"""
import os, sys, math; os.environ["GULP_FMT"] = "16x9"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import skia
from engine.lib import *
from engine import chars, props, render
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "episodes", "ep016_python"))
def h_spine(x0, y0, L, amp, waves, T, n=48, facing=1):
    return [(x0 - facing * L * i / (n - 1), y0 + amp * min(1, i / (n - 1) * 3) * math.sin(2 * math.pi * waves * i / (n - 1))) for i in range(n)]
def bg(c, col): c.drawRect(skia.Rect.MakeWH(W, H), P(hexc(col)))
def grid(c):
    for x in range(0, W, 120): c.drawLine(x, 0, x, H, P(alpha(skia.ColorWHITE, .12), stroke=2))
    for y in range(0, H, 120): c.drawLine(0, y, W, y, P(alpha(skia.ColorWHITE, .12), stroke=2))
SH = [
 lambda c: (bg(c, "#20304a"), grid(c), chars.pelican(c, 960, 700, 1.0, .5, neck=.6, pouch=.5, water=.4)),
 lambda c: (bg(c, "#18302a"), grid(c), chars.frog_side(c, 960, 640, 1.0, .5, look=(1, 0), throat=.3), chars.cricket(c, 1500, 700, 1.0, .5)),
 lambda c: (bg(c, "#102a3a"), grid(c), chars.starfish(c, 700, 560, 1.0, .5), chars.clam(c, 1400, 640, 1.0, .5, gap=.3, fear=.5)),
 lambda c: (bg(c, "#2a2014"), grid(c), chars.ep12_anteater(c, 960, 760, .6, .5, look=(1, .2))),
 lambda c: (bg(c, "#060a1a"), grid(c), chars.ep14_swallower(c, 960, 540, 1.0, .5, jaw=.4)),
 lambda c: (bg(c, "#1a1030"), grid(c), chars.ep16_python(c, h_spine(1400, 600, 1000, 50, 1.2, .5), 90, .5, bulge_u=.5, bulge=.8)),
 lambda c: (bg(c, "#301018"), grid(c), chars.ep16_heart(c, 700, 540, 160, .5, beat=.5, glow=.5), chars.ep16_rat(c, 1300, 600, 1.0, .5)),
 lambda c: (bg(c, "#20304a"), grid(c), chars.gull(c, 700, 540, 1.0, .5, flap=.5), chars.fish(c, 1300, 540, 200, .5)),
]
def f(t):
    s = skia.Surface(W, H); c = s.getCanvas(); SH[int(round(t))](c); return s.makeImageSnapshot()
render.contact_sheet(f, list(range(len(SH))), os.path.join(os.path.dirname(__file__), "..", "out", "long_charsheet.png"), cols=4, tw=480, th=270)
print("ok")

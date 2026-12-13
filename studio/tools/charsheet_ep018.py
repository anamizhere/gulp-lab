"""EP18 character test sheet (Japanese eel poses + X-ray, dark sleeper poses + X-ray with eel inside, monitor, EXIT sign, stopwatch, tally). python tools/charsheet_ep018.py"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
s = skia.Surface(2160, 1920); c = s.getCanvas(); T = 1.0
props.ep18_river_bg(c, T, props.EP18_PAL_RIVER, blur=10)
c.save(); c.translate(1080, 0); props.ep18_xray_bg(c, T); c.restore()
# eels: straight swim, S-curve, worried
route = [(80, 200), (900, 200)]
chars.ep18_eel(c, chars.ep18_spine(route, 0, 700, T, wig=30), 30, T, look=(-.5, 0))
route2 = [(900, 360), (700, 420), (500, 360), (300, 460), (120, 380)]
chars.ep18_eel(c, chars.ep18_spine(route2, 0, 820, T, wig=10)[::-1][::-1], 34, T, worried=1, mouth=.6)
# dark sleeper: closed, mouth open, gill open
chars.ep18_sleeper(c, 520, 760, .9, T)
chars.ep18_sleeper(c, 520, 1150, .7, T, mouth=1, look=(.6, .2), smug=1)
def out_tail(c):
    sp = chars.ep18_spine(chars.EP18_ROUTE_ESC, 600, 900, T, wig=10)
    chars.ep18_eel(c, sp, 26, T)
chars.ep18_sleeper(c, 520, 1560, .7, T, gill=1, puzzled=1, outside=out_tail)
# X-ray sleeper with the eel inside (tail heading up the oesophagus and out of the gill)
def inside(c):
    chars.ep18_eel(c, chars.ep18_spine(chars.EP18_ROUTE_ESC, 200, 470, T, wig=8)[::-1], 24, T, xray=1, glow=1)
chars.ep18_sleeper(c, 1620, 420, .9, T, xray=1, gill=.6, inside=inside)
def inside2(c):
    chars.ep18_eel(c, chars.ep18_spine(chars.EP18_ROUTE_IN, 0, 420, T, wig=6), 24, T, xray=1)
chars.ep18_sleeper(c, 1620, 800, .7, T, xray=1, inside=inside2)
props.ep18_monitor(c, 1400, 1250, 560, 440, T, draw_inside=lambda c, r: props.ep18_xray_bg(c, T))
props.ep18_exit_sign(c, 1880, 1130, .8, T, lit=1, arrow=-1)
props.ep18_exit_sign(c, 1880, 1300, .6, T, lit=0, arrow=1)
props.ep18_stopwatch(c, 1890, 1600, 150, T, 56)
props.ep18_tally(c, 1380, 1700, T, k=1, hi=1, cell=60)
p = "out/stills/charsheet_ep018.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

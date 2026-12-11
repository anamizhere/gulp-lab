"""EP16 character test sheet (python plain/X-ray/bulge/jaw, heart hero, rat, arcade props). python tools/charsheet_ep016.py"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
PAL = dict(top=hexc("#020a06"), mid=hexc("#06261a"), low=hexc("#010403"), far=hexc("#0b3a24"), near=hexc("#06200f"),
           floor=hexc("#03140c"), grid=hexc("#39ff8a"), star=hexc("#9affc8"))
s = skia.Surface(2160, 1920); c = s.getCanvas()
props.ep16_arcade_bg(c, 1.0, PAL, horizon=900)
def spine(x0, y0, L, amp, ph=0):
    return [(x0 + L * i / 30, y0 + amp * math.sin(i / 30 * 2 * math.pi * 1.2 + ph)) for i in range(31)]
chars.ep16_python(c, spine(80, 250, 900, 60), 55, .7, bulge=0, look=(1, 0))
chars.ep16_python(c, spine(1150, 250, 900, 60)[::-1], 55, .7, bulge=.9, bulge_u=.5, jaw=.0, tongue=1)
chars.ep16_python(c, spine(80, 620, 900, 70), 60, .7, bulge=.9, bulge_u=.5, xray=1, heart=1.0, meal=1, beat=.5)
chars.ep16_python(c, spine(1150, 620, 900, 70)[::-1], 60, .7, bulge=.3, bulge_u=.5, xray=1, heart=1.4, gut=1.6, gut_glow=1, heart_glow=1, jaw=.9)
chars.ep16_heart(c, 250, 1150, 130, 1.0, glow=1, flex=1)
chars.ep16_heart(c, 600, 1150, 100, 1.0, beat=1, mood=1)
chars.ep16_rat(c, 950, 1150, .8, .5)
props.ep16_meter(c, 1250, 1400, 500, .8, 1)
props.ep16_tf_buttons(c, 1600, 1, x0=300, x1=650, press="T", t_press=.9)
props.ep16_stamp(c, 1700, 1150, 2, 1)
props.ep16_calendar(c, 1550, 1600, .6, 1, flip=.4)
props.ep16_coin(c, 1950, 1600, 60, 1, spin=.5)
props.ep16_pixel_text(c, "PLAYER 1  +40%  x40", 1080, 1820, 12, col=props.EP16_GOLD)
p = "out/stills/charsheet_ep016.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

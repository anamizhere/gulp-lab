"""EP13 character test sheet (epiglottis poses, crumb moods, junction, signals, bell, head map, tally). python tools/charsheet_ep013.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine.lib import *
from engine import chars, props
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "episodes", "ep013_wrongpipe"))
from scenes import PAL_A
s = skia.Surface(2160, 1920); c = s.getCanvas()
props.ep13_throat_bg(c, 1.0, PAL_A)
props.ep13_junction(c, 1.0, PAL_A, flap_k=.0)
G = props.EP13_G
chars.ep13_epiglottis(c, *G["hinge"], .9, 1.0, ang=G["flap_up"])
chars.ep13_crumb(c, 540, 600, 1.0, 1.0)
c.save(); c.translate(1080, 0)
props.ep13_junction(c, 1.0, PAL_A, flap_k=1.0, alarm=.7)
chars.ep13_epiglottis(c, *G["hinge"], .9, 1.0, ang=G["flap_down"], mood=1)
chars.ep13_crumb(c, 700, 1100, 1.0, 1.0, rot=40, happy=1)
c.restore()
chars.ep13_epiglottis(c, 1500, 560, 1.0, 1.0, laugh=1, lantern=0)
chars.ep13_epiglottis(c, 1800, 560, 1.0, 1.4, mood=1, wave=1)
chars.ep13_crumb(c, 1350, 1500, 1.3, 1.0, fear=1, look=(.5, .5))
props.ep13_signal(c, 160, 1500, .8, 1.0, "FOOD", "go")
props.ep13_signal(c, 900, 1500, .8, 1.0, "AIR", "stop")
props.ep13_bell(c, 1900, 1100, 1.0, 1.0, ring=1)
props.ep13_head_map(c, 1700, 1500, .7, 1.0, PAL_A)
props.ep13_head_map(c, 2000, 1500, .5, 1.0, PAL_A, laugh=1)
props.ep13_tally(c, 1150, 300, .8, 1.0, 0.0)
p = "out/stills/charsheet_ep013.png"; os.makedirs("out/stills", exist_ok=True)
img = s.makeImageSnapshot(); img.resize(1080, 960).save(p, skia.kPNG); print(p)

"""EP13 thumbnail v2 (chart #23 WRONG/CORRECT split): left = crumb in the windpipe with a red X, right = crumb in the food pipe with a tick."""
from engine.lib import *
from engine import chars, props, thumbkit as K
import importlib.util, os
_sp = importlib.util.spec_from_file_location("ep13s", os.path.join(os.path.dirname(__file__), "scenes.py"))
_S = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_S)
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45; G = props.EP13_G
    props.ep13_throat_bg(c, T, _S.PAL_F, blur=14)
    with camera(c, 1.3, 540, 1250, 0, 0, -120):
        props.ep13_junction(c, T, _S.PAL_F, flap_k=.9, alarm=.9)
        chars.ep13_epiglottis(c, G["hinge"][0], G["hinge"][1], .85, T, ang=lerp(G["flap_up"], G["flap_down"], .2), mood=1, look=(.6, .7), wave=0)
        chars.ep13_crumb(c, 350, 1510, 1.5, T, rot=-10, fear=1, look=(0, -.6))
        chars.ep13_crumb(c, 722, 1510, 1.5, T, rot=8, happy=1, look=(0, .5))
    K.tint_halves(c, hexc("#ff2d3b"), hexc("#2cf07a"), a=.16)
    K.xmark(c, 270, 470, 110); K.check(c, 810, 470, 110)
    text(c, "WRONG", 270, 700, 190, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "RIGHT", 810, 700, 190, fill=hexc("#ffd83a"), rot=4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()

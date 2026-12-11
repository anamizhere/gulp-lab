"""EP13 thumbnail 1080x1920: huge epiglottis operator mid-swing over the fork, scared crumb heading for the AIR tunnel, red ring, 3 words."""
from engine.lib import *
from engine import chars, props
import importlib.util, os
_sp = importlib.util.spec_from_file_location("ep13s", os.path.join(os.path.dirname(__file__), "scenes.py"))
_S = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_S)
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45; G = props.EP13_G
    props.ep13_throat_bg(c, T, _S.PAL_F, blur=14)
    with camera(c, 1.9, 420, 880, 0, 0, 160):
        props.ep13_junction(c, T, _S.PAL_F, flap_k=.35, alarm=.8)
        chars.ep13_epiglottis(c, G["hinge"][0], G["hinge"][1], .92, T, ang=lerp(G["flap_up"], G["flap_down"], .35), mood=1, look=(.6, .7), wave=1)
        chars.ep13_crumb(c, 420, 990, 1.0, T, rot=30, fear=1, look=(-.4, -.6))
    red_ring(c, 545, 1335, 175, 1, 0, sw=16)
    red_arrow(c, 930, 1640, 730, 1440, 1, 0, sw=18)
    props.ep13_signal(c, 900, 880, .9, T, "AIR", "stop")
    text(c, "WRONG", 430, 400, 200, fill=skia.ColorWHITE, rot=-4)
    text(c, "PIPE!", 470, 600, 240, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()

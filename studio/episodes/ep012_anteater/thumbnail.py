"""EP12 thumbnail 1080x1920: huge anteater face + tongue loaded with ants in the mound, red ring on the ant-covered tongue, 3 words."""
from engine.lib import *
from engine import chars, props
import importlib.util, os
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    spec = importlib.util.spec_from_file_location("ep12s", os.path.join(os.path.dirname(__file__), "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    props.ep12_savanna_bg(c, T, S.PAL_B, blur=14, spots=1.0, mounds=False)
    ax, ay, sc = -260, 1820, 1.7
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        props.ep12_mound(c, 900, 1560, 1.8, T, col=S.PAL_A["mound"], hole=1.0, ants=6, seed=1, crumbs=.6)
        chars.ep12_anteater(c, ax, ay, sc, T, head_rot=-22, look=(.7, -.6), squint=0, seed=1)
        tip = chars.ep12_snout_tip(ax, ay, sc, head_rot=-22)
        S.tongue_to(c, T, tip, (1010, 1240), .9, ants=9, w=56, seed=1, ant_s=.85)
    red_ring(c, 860, 1200, 170, 1, 0, sw=16)
    red_arrow(c, 560, 860, 740, 1080, 1, 0, sw=18)
    text(c, "30,000 ANTS", 540, 420, 170, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    text(c, "NO TEETH!", 540, 620, 190, fill=skia.ColorWHITE, rot=-4)
    vignette(c, .45)
    return s.makeImageSnapshot()

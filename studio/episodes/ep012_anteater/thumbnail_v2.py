"""EP12 thumbnail v2 (chart #3 giant number slam): a huge '30,000' over the anteater's loaded tongue, ring on the tongue."""
from engine.lib import *
from engine import chars, props
import importlib.util, os
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    spec = importlib.util.spec_from_file_location("ep12s", os.path.join(os.path.dirname(__file__), "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    props.ep12_savanna_bg(c, T, S.PAL_B, blur=14, spots=1.0, mounds=False)
    ax, ay, sc = -240, 1840, 1.7
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        props.ep12_mound(c, 900, 1580, 1.8, T, col=S.PAL_A["mound"], hole=1.0, ants=6, seed=1, crumbs=.6)
        chars.ep12_anteater(c, ax, ay, sc, T, head_rot=-22, look=(.7, -.6), squint=0, seed=1)
        tip = chars.ep12_snout_tip(ax, ay, sc, head_rot=-22)
        S.tongue_to(c, T, tip, (1010, 1260), .9, ants=9, w=56, seed=1, ant_s=.85)
    red_ring(c, 860, 1220, 170, 1, 0, sw=16)
    text(c, "UP TO", 300, 450, 150, fill=skia.ColorWHITE, rot=-6, name="Bangers-Regular.ttf")
    text(c, "30,000", 520, 760, 350, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf", sw=40)
    text(c, "A DAY", 800, 960, 130, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()

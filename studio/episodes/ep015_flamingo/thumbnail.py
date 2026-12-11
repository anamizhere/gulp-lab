"""EP15 thumbnail 1080x1920: huge hot-pink flamingo beside its fluffy grey chick, red ring on the chick, 3 words."""
from engine.lib import *
from engine import chars, props
import importlib.util, os
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    spec = importlib.util.spec_from_file_location("ep15s", os.path.join(os.path.dirname(__file__), "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    props.ep15_lagoon_bg(c, T, S.PAL_B, horizon=1050, blur=14)
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        chars.ep15_flamingo(c, 700, 1200, 1.1, T, pink=1.0, base=chars.EP15_WHITE, look=(-.8, .7), seed=3, facing=-1, tuck=1.0)
        chars.ep15_chick(c, 300, 1250, 1.25, T, look=(.6, -.7), seed=1, wide=.4)
        props.ep15_water_fg(c, T, 1560, a=.6)
    for i, (x, y, r) in enumerate(((150, 860, 40), (520, 760, 30), (900, 1300, 36))): props.ep15_sparkle(c, x, y, r, T, rot=i * 20)
    red_ring(c, 330, 1170, 250, 1, 0, sw=16)
    red_arrow(c, 120, 760, 220, 930, 1, 0, sw=18)
    text(c, "BORN", 540, 290, 190, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "GREY?!", 540, 490, 220, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()

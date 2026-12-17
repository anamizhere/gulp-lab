"""EP15 thumbnail v2 (chart #35 before / after pair): top = fluffy grey chick 'DAY 1', bottom = hot-pink adult 'YEARS LATER', arrow between."""
from engine.lib import *
from engine import chars, props
import importlib.util, os
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    spec = importlib.util.spec_from_file_location("ep15s", os.path.join(os.path.dirname(__file__), "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    props.ep15_lagoon_bg(c, T, S.PAL_B, horizon=1050, blur=14)
    # panel 1 (top): chick on a cool grey tint
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W, 960))
    c.drawRect(skia.Rect.MakeWH(W, 960), P(alpha(hexc("#34405a"), .78)))
    chars.ep15_chick(c, 520, 900, 2.3, T, look=(.5, -.5), seed=1, wide=.5)
    c.restore()
    # panel 2 (bottom): adult flamingo
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 960, W, 960))
    c.drawCircle(600, 1420, 520, P(alpha(hexc('#ff5fa0'), .28), blur=90))
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        chars.ep15_flamingo(c, 600, 1500, .93, T, pink=1.0, base=chars.EP15_WHITE, look=(-.8, .6), seed=3, facing=-1, tuck=1.0)
        props.ep15_water_fg(c, T, 1700, a=.5)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, 954, W, 12), P(alpha(skia.ColorWHITE, .95)))
    text(c, "DAY 1", 250, 330, 170, fill=skia.ColorWHITE, rot=-5, name="Bangers-Regular.ttf")
    text(c, "YEARS LATER", 300, 1130, 120, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    red_arrow(c, 900, 480, 900, 900, 1, 0, sw=26)
    vignette(c, .42)
    return s.makeImageSnapshot()

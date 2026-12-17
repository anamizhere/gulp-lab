"""EP19 thumbnail v2 (chart #41 map/mission route): navy telemetry body map, amber dotted route from the mouth through the body, capsule at the start, a huge '?' at the end."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.3
    MX, MY, MS = 540, 960, 1.45
    props.ep19_body_map(c, MX, MY, MS, T, k_route=1.0, liver_hi=.5, gut_hi=.5)
    R = props.ep19_route_pts(MX, MY, MS)
    chars.ep19_capsule(c, R["mouth"][0] + 10, R["mouth"][1] + 50, .62, T, rot=-25, look=(.3, .4), mood=.7, glow=.7)
    text(c, "?", R["gut"][0] + 10, R["gut"][1] + 150, 520, fill=hexc("#ffd83a"), rot=-6, name="Bangers-Regular.ttf", sw=40)
    red_ring(c, *R["stomach"], 130, 1, 0, sw=16)
    text(c, "MISSION", 250, 560, 150, fill=skia.ColorWHITE, rot=-8, name="Bangers-Regular.ttf")
    red_arrow(c, 330, 640, 450, 780, 1, 0, sw=18)
    vignette(c, .42)
    return s.makeImageSnapshot()

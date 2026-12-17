"""EP11 thumbnail v2 (chart #43 minimal object + tiny caption): one glowing droplet sub on near-black, small caption."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 900), 1300, [hexc("#10243a"), hexc("#060c18"), hexc("#02040a")], [0, .55, 1]))
    c.drawCircle(540, 800, 520, P(alpha(hexc("#7ff4ff"), .13), blur=90))
    chars.ep11_droplet_sub(c, 540, 800, 2.2, T, arms_up=.0, mouth_open=.5, mood=1, look=(0, .1), glow=.9, wave=1.0)
    text(c, "BLOOD", 540, 1340, 250, fill=hexc("#ffd83a"), name="Bangers-Regular.ttf")
    text(c, "WITHIN 5 MIN", 540, 1490, 150, fill=skia.ColorWHITE, name="Bangers-Regular.ttf")
    vignette(c, .5)
    return s.makeImageSnapshot()

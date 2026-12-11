"""EP13 Wrong pipe: a soap-opera episode at the throat's railway junction. Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55

def _pal(top, mid, low, far, glow, wall, lum0, lum1, lum2, ring, rim, rail, skin="#ffb89a", hair="#6a2a4a"):
    return dict(top=hexc(top), mid=hexc(mid), low=hexc(low), far=hexc(far), glow=hexc(glow), wall=hexc(wall), lum0=hexc(lum0),
                lum1=hexc(lum1), lum2=hexc(lum2), ring=hexc(ring), rim=hexc(rim), rail=hexc(rail), skin=hexc(skin), hair=hexc(hair))
# rose-pink throat + brass/gold railway (a new palette per scene)
PAL_A = _pal("#1a0614", "#3a0c26", "#12040c", "#5a1838", "#ff7aa8", "#6a1838", "#5a0e2a", "#c8406a", "#ff9ab8", "#ffd6e2", "#ffb0c8", "#ffd36a")
PAL_B = _pal("#0c0820", "#24123e", "#08040e", "#3a1a5a", "#8a7aff", "#4a1a4a", "#3a0e2a", "#b03a62", "#ff8fb0", "#ffd6e2", "#ffc0d8", "#ffd36a",
             skin="#ffb48e", hair="#5a2448")
PAL_C = _pal("#2a0a10", "#5a1a1e", "#14060a", "#8a3a2a", "#ffc46a", "#7a2034", "#64122c", "#d24a70", "#ffa8c0", "#ffe2ea", "#ffd8a0", "#ffd36a")
PAL_D = _pal("#160a1a", "#30102e", "#0c040c", "#4a1a40", "#ff8ac8", "#5e1a40", "#500c30", "#c03c74", "#ff9cc4", "#ffd8ea", "#ffb8d8", "#ffcf5a")
PAL_E = _pal("#10041a", "#2a0a30", "#06020a", "#4a1050", "#ff5ad0", "#3a0c3a", "#3a0a2a", "#a83070", "#ff86b8", "#ffd0e6", "#ffa0e0", "#ffd36a",
             skin="#ffa88a", hair="#3a1430")
PAL_F = _pal("#1a0408", "#3a0a14", "#0c0206", "#5a1020", "#ff4a5a", "#6a1424", "#5a0a1e", "#c8344e", "#ff8a9c", "#ffd0d8", "#ffa0a8", "#ffd36a")
PAL_G = _pal("#1a1006", "#3a1c10", "#0c0604", "#5a3418", "#ffd36a", "#6a2a2a", "#5a1424", "#c84a62", "#ffa6b4", "#ffe4d0", "#ffd0a0", "#ffe08a")
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); CYAN = hexc("#7fe8ff"); GREEN = hexc("#5aff8a")
G = props.EP13_G
TM = {}
PATHS = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["tunnels"] = wfind("L1", "tunnels"); TM["trapdoor"] = wfind("L1", "trapdoor"); TM["which"] = wfind("L1", "which")
    TM["air"] = wfind("L2", "^air"); TM["food2"] = wfind("L2", "food"); TM["hallway"] = wfind("L2", "hallway")
    TM["fork"] = wfind("L3", "fork"); TM["epi"] = wfind("L3", "epiglottis"); TM["flap"] = wfind("L3", "flap")
    TM["swallow"] = wfind("L4", "swallow"); TM["swings"] = wfind("L4", "swings"); TM["covers"] = wfind("L4", "covers")
    TM["breathing"] = wfind("L5", "breathing"); TM["pauses"] = wfind("L5", "pauses"); TM["safe"] = wfind("L5", "safe")
    TM["tonight"] = wfind("L6", "tonight"); TM["joke"] = wfind("L6", "joke")
    TM["laugh"] = wfind("L7", "laugh"); TM["late"] = wfind("L7", "late"); TM["beat"] = wfind("L7", "beat")
    TM["wrong"] = wfind("L8", "wrong"); TM["tunnel8"] = wfind("L8", "tunnel")
    TM["alarm"] = wfind("L9", "alarm"); TM["cough"] = wfind("L9", "cough"); TM["shoots"] = wfind("L9", "shoots")
    TM["track"] = wfind("L10", "track"); TM["gulp"] = wfind("L10", "gulp")
    TM["hundreds"] = wfind("L11", "hundreds"); TM["next"] = wfind("L12", "next")
    TM["loop"] = TM["L12"] - 0.1             # the closing shot IS shot A at negative time -> seamless loop
    hall = [(540, -160), (541, 400), (540, 780)]
    for k, br in (("food", [(610, 860), (690, 960)] + G["food"][1:]), ("air", [(470, 860), (380, 960)] + G["air"][1:])):
        p = smooth_path(hall + br, closed=False); PATHS[k] = (skia.PathMeasure(p, False), )
        PATHS[k] = PATHS[k] + (PATHS[k][0].getLength(),)
    PATHS["fork_d"] = PATHS["food"][0].getLength() * 0 + 940      # distance along a path where the fork is (y≈780)
    tc = TM["cough"]
    MBLUR[:] = [(tc - .05, tc + .55, 4), (TM["L3"] - .25, TM["L3"] + .05, 3)]

def on_path(k, d):
    me, L = PATHS[k]; pos, tan = me.getPosTan(clamp(d, 0, L)); return pos.x(), pos.y()

def crumb_at(c, k, d, T, s=1.0, **kw):
    x, y = on_path(k, d); chars.ep13_crumb(c, x, y - 40 * s, s, T, rot=d * .9, **kw); return x, y

def flap(c, T, k, **kw):
    chars.ep13_epiglottis(c, G["hinge"][0], G["hinge"][1], kw.pop("s", .92), T, ang=lerp(G["flap_up"], G["flap_down"], k), **kw)

def fg(c, T, seed=5, a=.45):
    """Foreground layer: drifting saliva droplets + specks (parallax)."""
    bubbles(c, T, (0, 0, W, H), n=14, seed=seed, a=a, rmax=18, speed=-60)
    dust(c, T, n=30, seed=seed + 4, a=.22, color=hexc("#ffd6e6"))

def soap_glow(c, a=.5, col=None):
    """Soft-focus soap-opera haze: warm edge bloom."""
    col = col or hexc("#ffb0d0")
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .75, [alpha(col, 0), alpha(col, 0), alpha(col, .22 * a)], [0, .6, 1]))

def hook(c, T):
    a = 1 - seg(T, 2.1, 2.4)
    s = pop(T, -0.35, .3) if T < -0.05 else 1.0
    text(c, "WRONG WAY?!", W / 2, 430, 150, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-4)

# ---------------------------------------------------------------- A: cold open at the fork (also the loop run-up at negative T)
def flap_A(T):
    """Indecisive swinging flap: swings in whole cycles; settles down (closed) on 'trapdoor'."""
    sw = .5 + .5 * math.sin(2 * math.pi * (T + .1) / 1.25 - .3)
    settle = smooth(seg(T, TM["trapdoor"] - .1, TM["trapdoor"] + .4)) if T > 0 else 0.0
    return lerp(sw, 1.0, settle)

def crumb_d_A(T):
    """Crumb rolls down the hallway (fast at frame 0), brakes at the fork for the dramatic 'Which way?'."""
    t0 = TM["loop"] - TM["END"]              # negative start of the run-up
    u = seg(T, t0, 1.6)
    return lerp(-120, 820, 1 - (1 - u) ** 2.2) + 6 * math.sin(T * 9) * seg(T, 1.6, 2.0)

def shot_A(c, T):
    props.ep13_throat_bg(c, T, PAL_A, blur=12, drift=T * 40)
    z = 1.32 + .1 * seg(T, TM["which"] - .2, TM["L2"]) if T > 0 else 1.32
    sh = shake(T, TM["trapdoor"] + .3, .3, 12) if T > 0 else (0, 0)
    k = flap_A(T)
    with camera(c, z, 520, 760, 0, *sh):
        props.ep13_junction(c, T, PAL_A, flap_k=k, alarm=.25 * (1 - k))
        d = crumb_d_A(T)
        flap(c, T, k, look=(.6, -.4), mood=.6 * (1 - k), jiggle=1)
        crumb_at(c, "food", d, T, 1.0, look=((-1 if (T * 1.3) % 2 < 1 else 1) * .8 if T > TM["which"] else 0, .7), fear=.7 if T < 1.6 else .3)
        if T > TM["trapdoor"]: red_ring(c, G["hinge"][0] + 120, G["hinge"][1] - 10, 170, T, TM["trapdoor"], sw=12)
    # foreground signals (parallax)
    ta = TM["tunnels"] if T > 0 else -9
    lamp_air = "stop" if k > .6 else "go"
    props.ep13_signal(c, 150, 760, .78, T, "AIR", lamp_air, a=1.0, sway=2 * math.sin(T * 2))
    props.ep13_signal(c, 900, 760, .78, T, "FOOD", "go", a=1.0, sway=-2 * math.sin(T * 2 + 1))
    if T > 0 and T < TM["L2"]:
        for i, (x, t) in enumerate(((150, ta), (900, ta + .25))):
            red_ring(c, x, 650, 95, T, t, sw=9) if False else None
    if T > TM["which"] and T > 0:
        text(c, "?", 520, 600, 200, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["which"], .25), rot=8)
    fg(c, T)
    hook(c, T)

# ---------------------------------------------------------------- B: the map - air and food share one hallway
def shot_B(c, T):
    t0, t1 = TM["L2"], TM["L3"]
    props.ep13_throat_bg(c, T, PAL_B, blur=14, drift=-T * 30)
    k = seg(T, t0, t1)
    z = lerp(1.05, 1.25, ease_io(k)) + 2.5 * ease_in(seg(T, t1 - .3, t1))      # push-in, then a zoom-through into the throat
    with camera(c, z, 560, 1000 + 200 * ease_in(seg(T, t1 - .3, t1)), 0, 0, 0):
        props.ep13_head_map(c, 560, 1000, 1.45, T, PAL_B, flow=1.4)
        if T > TM["hallway"]:
            red_ring(c, 560 + 44 * 1.45, 1000 + 200 * 1.45, 110, T, TM["hallway"], sw=10)
    if T > TM["air"]:
        text(c, "AIR", 250, 840, 110, fill=CYAN, scale=pop(T, TM["air"], .25), rot=-4)
        red_arrow(c, 250, 870, 330, 1000, T, TM["air"] + .05, sw=11, color=CYAN)
    if T > TM["food2"]:
        text(c, "FOOD", 250, 1340, 110, fill=YEL, scale=pop(T, TM["food2"], .25), rot=4)
        red_arrow(c, 300, 1270, 360, 1215, T, TM["food2"] + .05, sw=11, color=YEL)
    fg(c, T, seed=9, a=.3)

# ---------------------------------------------------------------- C: our heroine (soap close-up)
def shot_C(c, T):
    t0, t1 = TM["L3"], TM["L4"]
    props.ep13_throat_bg(c, T, PAL_C, blur=14, drift=T * 20)
    k = seg(T, t0, t1)
    z = lerp(2.3, 2.0, ease_out(k))
    hx, hy = G["hinge"]
    with camera(c, z, hx + 20, hy - 130, 0, 0, 0):
        props.ep13_junction(c, T, PAL_C, flap_k=0.0)
        # spotlight
        c.drawCircle(hx, hy - 140, 260, P(alpha(hexc("#ffe2a0"), .28), blur=60))
        bounce = .12 * pulse(T, TM["flap"], .4)
        chars.ep13_epiglottis(c, hx, hy, .92 * (1 + bounce), T, ang=G["flap_up"] + 6 * math.sin(T * 2), look=(-.5, .3),
                              wave=seg(T, TM["fork"], TM["fork"] + .3) * (1 - seg(T, TM["epi"] + .6, TM["epi"] + 1.0)), jiggle=.5)
    soap_glow(c, .8, hexc("#ffc8a0"))
    for i in range(7):   # bokeh
        bx = (130 + i * 150 + 20 * math.sin(T + i)) % W; by = 300 + 180 * math.sin(i * 2.1) + 30 * math.cos(T * .7 + i)
        c.drawCircle(bx, by, 40 + 12 * (i % 3), P(alpha(hexc("#ffd0e0"), .16), blur=10))
    if T > TM["epi"]:
        text(c, "EPIGLOTTIS", W / 2, 470, 120, fill=YEL, scale=pop(T, TM["epi"], .28), rot=-3)
        red_arrow(c, 860, 560, 690, 800, T, TM["epi"] + .1, sw=14)
    fg(c, T, seed=13, a=.25)

# ---------------------------------------------------------------- D: an ordinary swallow (GULP-CAM follows the crumb)
def flap_D(T):
    down = smooth(seg(T, TM["swallow"] - .05, TM["swallow"] + .35))
    up = smooth(seg(T, TM["safe"] + .3, TM["L6"] - .05))
    return clamp(down - up)

def shot_D(c, T):
    t0, t1 = TM["L4"], TM["L6"]
    props.ep13_throat_bg(c, T, PAL_D, blur=12, drift=T * 50)
    k = flap_D(T)
    u = seg(T, t0, TM["safe"])
    d = lerp(-60, 1450, ease_io(u))
    _, cy = on_path("food", d)
    cam_y = clamp(cy, 760, 1250)
    sh = shake(T, TM["swallow"] + .3, .25, 10)
    paused = seg(T, TM["breathing"] - .1, TM["breathing"] + .2) * (1 - seg(T, TM["safe"] + .3, TM["L6"]))
    with camera(c, 1.12, 540, cam_y, 0, *sh):
        props.ep13_junction(c, T, PAL_D, flap_k=k, breathe=1 - .8 * paused)
        flap(c, T, k, look=(.4, .6), mood=0, jiggle=.6)
        crumb_at(c, "food", d, T, 1.0, look=(0, .8), happy=seg(T, TM["safe"], TM["safe"] + .1))
    props.gulpcam_frame(c, T, a=1.0)
    if paused > 0:
        props.pause_icon(c, 230, 700, 1.0, a=paused)
        text(c, "AIR", 230, 830, 80, fill=CYAN, a=paused)
    if T > TM["safe"]:
        props.ep12_check(c, 760, 760, 1.5, seg(T, TM["safe"], TM["safe"] + .3), col=GREEN)
    fg(c, T, seed=17, a=.35)

# ---------------------------------------------------------------- E: But tonight... somebody tells a joke (dinner-table laugh)
def shot_E(c, T):
    t0, t1 = TM["L6"], TM["L7"]
    props.ep13_throat_bg(c, T, PAL_E, blur=14, drift=-T * 20)
    lg = smooth(seg(T, TM["joke"] - .05, TM["joke"] + .2))
    z = lerp(1.0, 1.25, ease_in(seg(T, t0, TM["joke"]))) + .06 * lg * math.sin(T * 26)
    with camera(c, z, 560, 1000, 0, 0, 0):
        props.ep13_head_map(c, 560, 1000, 1.45, T, PAL_E, laugh=lg, flow=1.2)
    flash(c, T, TM["tonight"] - .05, .25, color=hexc("#e0c0ff"), peak=.5)    # melodrama lightning
    if lg > 0:
        props.sound_word(c, T, TM["joke"] + .05, "HA!", 250, 640, 170, color=YEL, rot=-12, t_out=t1 + 1)
        props.sound_word(c, T, TM["joke"] + .25, "HA!", 820, 560, 150, color=hexc("#ff8ad0"), rot=10, t_out=t1 + 1)
    soap_glow(c, .7, hexc("#ff60d0"))
    fg(c, T, seed=21, a=.25)

# ---------------------------------------------------------------- F: she's laughing too... a beat too late -> the wrong tunnel
def shot_F(c, T):
    t0, t1 = TM["L7"], TM["L9"]
    props.ep13_throat_bg(c, T, PAL_F, blur=12, drift=T * 60)
    late = smooth(seg(T, TM["late"] - .05, TM["late"] + .35))                  # she swings, but too late
    k = .55 * late
    u = seg(T, t0, TM["tunnel8"] + .2)
    d = lerp(-40, 1180, ease_in(u) * .6 + u * .4)
    alarm = seg(T, TM["L8"] - .1, TM["L8"] + .3)
    _, cy = on_path("air", d)
    cam_y = clamp(cy, 780, 1150)
    with camera(c, 1.15, 520, cam_y, 0, 0, 0):
        props.ep13_junction(c, T, PAL_F, flap_k=k, alarm=alarm)
        flap(c, T, k, laugh=1 - late, mood=late, look=(.3, .8), lantern=1 - .5 * (1 - late))
        x, y = crumb_at(c, "air", d, T, 1.0, fear=seg(T, TM["late"], TM["late"] + .3), look=(0, .9))
        if T > TM["wrong"]:
            red_arrow(c, x + 300, y - 260, x + 90, y - 70, T, TM["wrong"], sw=16)
            red_ring(c, x, y - 40, 110, T, TM["wrong"] + .05, sw=12)
    if T > TM["late"] - .2 and T < TM["L8"]:
        props.sound_word(c, T, TM["late"] - .1, "HA!", 760, 520, 130, color=YEL, rot=8, t_out=TM["L8"] - .2)
    props.ep13_signal(c, 160, 560, .7, T, "AIR", "stop" if alarm > .3 else "go", blink=4 * (alarm > .3))
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(RED, .12 * alarm * (.5 + .5 * math.sin(T * 14)))))
    fg(c, T, seed=25, a=.3)

# ---------------------------------------------------------------- G: alarm bells! COUGH! the crumb shoots right back out
def shot_G(c, T):
    t0, t1 = TM["L9"], TM["L10"]
    tc = TM["cough"]
    props.ep13_throat_bg(c, T, PAL_F, blur=12, drift=-T * 120 * (T > tc))
    v = ease_out(seg(T, tc, tc + .5))
    d = lerp(1180, 520, v) if T < tc + .5 else 520 + 70 * math.sin(min(1, (T - tc - .5) * 3) * math.pi) * 0
    sh = shake(T, tc, .5, 30)
    alarm = 1 - seg(T, tc + .6, t1)
    with camera(c, 1.1 - .08 * pulse(T, tc, .4), 520, 900, 0, *sh):
        props.ep13_junction(c, T, PAL_F, flap_k=.4 + .3 * seg(T, tc + .5, t1), alarm=alarm)
        props.ep13_gust(c, T, tc - .05, 340, 1700, 300, dur=.7, w=200)
        flap(c, T, .4 + .3 * seg(T, tc + .5, t1), mood=1, look=(.2, .7), wave=1 - seg(T, tc, tc + .4))
        if T < tc + .5: crumb_at(c, "air", d, T, 1.0, fear=1, look=(0, -.9))
        else:
            hx, hy = on_path("air", 520)
            chars.ep13_crumb(c, hx, hy - 40, 1.0, T, rot=200 + 400 * seg(T, tc + .5, tc + .8), fear=.5, look=(.3, .2))
    props.ep13_bell(c, 820, 380, .9, T, ring=alarm)
    flash(c, T, tc, .18, peak=.6)
    props.sound_word(c, T, tc, "COUGH!", W / 2, 640, 230, color=hexc("#bff6ff"), rot=-6, t_out=t1 - .2)
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(RED, .14 * alarm * (.5 + .5 * math.sin(T * 14)))))
    fg(c, T, seed=29, a=.35)

# ---------------------------------------------------------------- H: back on the food track. GULP!
def shot_H(c, T):
    t0, t1 = TM["L10"], TM["L11"]
    gp = TM["gulp"]
    props.ep13_throat_bg(c, T, PAL_D, blur=12, drift=T * 60)
    k = smooth(seg(T, t0 - .1, TM["track"]))
    d = lerp(520, 1600, ease_in(seg(T, TM["track"] - .1, gp + .5)))
    sh = shake(T, gp, .3, 16)
    with camera(c, 1.08 + .05 * pulse(T, gp, .4), 540, 950, 0, *sh):
        props.ep13_junction(c, T, PAL_D, flap_k=k)
        flap(c, T, k, mood=0, look=(.5, .6))
        crumb_at(c, "food", d, T, 1.0, happy=1, look=(0, .6))
    props.gulpcam_frame(c, T, a=1.0)
    props.ep13_signal(c, 900, 640, .7, T, "FOOD", "go")
    props.sound_word(c, T, gp, "GULP!", W / 2, 640, 230, color=YEL, rot=-6, t_out=t1 + .2)
    flash(c, T, gp, .16, peak=.4)
    fg(c, T, seed=33, a=.3)

# ---------------------------------------------------------------- I: she does this hundreds of times a day
def shot_I(c, T):
    t0, t1 = TM["L11"], TM["loop"]
    props.ep13_throat_bg(c, T, PAL_G, blur=14, drift=T * 20)
    hx, hy = G["hinge"]
    z = lerp(1.7, 1.55, seg(T, t0, t1))
    with camera(c, z, hx + 60, hy - 60, 0, 0, 120):
        props.ep13_junction(c, T, PAL_G, flap_k=0.0)
        c.drawCircle(hx, hy - 140, 280, P(alpha(hexc("#ffe2a0"), .3), blur=60))
        chars.ep13_epiglottis(c, hx, hy, .92, T, ang=G["flap_up"] + 4 * math.sin(T * 2), look=(-.3, -.2), wave=.6, jiggle=.4)
    props.ep13_tally(c, W / 2, 560, 1.0, T, TM["hundreds"])
    soap_glow(c, .8, hexc("#ffd8a0"))
    fg(c, T, seed=37, a=.25)

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < TM["L2"]: shot_A(c, T)
    elif T < TM["L3"]: shot_B(c, T)
    elif T < TM["L4"]: shot_C(c, T)
    elif T < TM["L6"]: shot_D(c, T)
    elif T < TM["L7"]: shot_E(c, T)
    elif T < TM["L9"]: shot_F(c, T)
    elif T < TM["L10"]: shot_G(c, T)
    elif T < TM["L11"]: shot_H(c, T)
    else: shot_I(c, T)

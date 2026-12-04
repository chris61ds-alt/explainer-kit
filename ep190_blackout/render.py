"""NOT JUST YOU – No. 190 (STANDARD, 03.12.2026 – scenario series: blackout. "How long it lasts" look).
TAB report for the Bundestag (Drucksache 17/5672, 2011), long large-scale outage: intersections blocked at once, mobile
cells overloaded within minutes, water supply stops after a very short time (emergency power: a few hours), central backup
power exhausted after hours or days, health care badly hit after 24 h, shelves empty within a few days, national
catastrophe by the end of week one. Times on screen are schematic within those ranges.
HOOK in real 3D (Blender, hook3d/*.png): camera glides down over a night city while the lights go out block by block.
Then ONE continuous object: 7 lanes, one per system; each bar runs from the outage until that system fails (grey + cross +
label), while the time axis zooms out from 1 minute to 1 week."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, camera
from stand import stamp_box
import cute; cute.LOUD = -14
from doku import paper_card
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "minutes": .3, "hours": .3, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "minutes", "hours", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 190, "BLACKOUT", order=ORDER, dark=True, label="SCENARIO · TAB REPORT FOR THE BUNDESTAG 2011",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("Deutscher Bundestag, Drucksache 17/5672", "(2011), TAB report on a long blackout"),
                   music=dict(bpm=70, root=2, prog="minor", audio="doku"),
                   cover=dict(words=["THE POWER", "GOES OUT.", "WHAT FAILS FIRST?"], bait=["WATER: WITHIN HOURS."], kicker="Scenario study for Germany's parliament."))
light_look(EP, ORDER, reveal=())
EP.bg["hook"] = "dark"                                   # dark chrome around the 3D city (frame is inverted globally: paste pre-inverted)


# system, fails after (minutes), spoken cue, label
SYS = [("TRAFFIC LIGHTS", 1, ("minutes", "traffic"), "AT ONCE"),
       ("MOBILE NETWORK", 15, ("minutes", "Mobile"), "MINUTES"),
       ("TAP WATER", 240, ("hours", "water"), "HOURS"),
       ("BACKUP POWER", 720, ("hours", "Backup"), "HOURS–DAYS"),
       ("HEALTH CARE", 1440, ("reveal", "twenty"), "24 HOURS"),
       ("FOOD SHELVES", 4320, ("reveal", "shelves"), "DAYS"),
       ("THE COUNTRY", 10080, ("why", "week"), "WEEK 1")]
LANE_Y0, LANE_DY = 560, 86
def lane_y(i): return LANE_Y0 + i * LANE_DY
XL, XR = 380, 930
AXIS_Y = lane_y(6) + 60
TICKS = [(1, "1 MIN"), (60, "1 HOUR"), (1440, "1 DAY"), (10080, "1 WEEK")]

T_PULL = S("setup") - .15
T_GROW = cue("setup", "Here") - .1
T_STOP = [cue(b, w) - .05 for _, _, (b, w), _ in SYS]
KEYS = [(T_GROW, 0.0), (T_STOP[0] - .6, .5)] + [(T_STOP[i], float(SYS[i][1])) for i in range(7)] + [(TL.total, 11500.0)]
def mins(t):
    if t <= KEYS[0][0]: return 0.0
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t < t1:
            k = ease_io(clamp((t - t0) / max(.01, t1 - t0)))
            return math.expm1(math.log1p(a) + (math.log1p(b) - math.log1p(a)) * k)
    return KEYS[-1][1]
def span(t): return max(1.6, mins(t) * 1.18)
def xm(t, m): return XL + (XR - XL) * m / span(t)
def fmt(m):
    if m < 60: return f"{int(m)} MIN"
    if m < 1440: return f"{int(m // 60)} H"
    return f"{int(m // 1440)} DAY" + ("S" if m >= 2880 else "")

def objects(L, d, t):
    mm = mins(t)
    for i, (name, life, _, lab) in enumerate(SYS):
        y = lane_y(i); k = ease(clamp((t - T_PULL - .05 * i) / .35)); ox = (1 - k) * -80
        d.text((60 + ox, y), name, font=F(MONO, 30), fill=SIG if i == 6 else INK, anchor="lm")
        d.line([XL, y, XR + 40, y], fill=(222, 222, 216), width=2)
        if t < T_GROW: d.ellipse([XL - 7, y - 7, XL + 7, y + 7], fill=INK); continue
        end = min(mm, life); x1 = xm(t, end); dead = mm >= life
        d.rounded_rectangle([XL - 7, y - 13, max(XL + 7, x1), y + 13], radius=13, fill=MID if dead else INK)
        if dead:
            kk = ease(clamp((t - T_STOP[i]) / .25)); sz = 11 * kk
            d.line([x1 - sz, y - sz, x1 + sz, y + sz], fill=SIG, width=5); d.line([x1 - sz, y + sz, x1 + sz, y - sz], fill=SIG, width=5)
            fresh = t - T_STOP[i] < 1.2
            tx = min(x1 + 20, 1040 - 9 * len(lab) * (1.15 if fresh else 1))
            d.text((tx, y - (30 if tx < x1 + 20 else 0)), lab, font=F(BLK if fresh else MONO, 32 if fresh else 26), fill=SIG if fresh else MID, anchor="lm")
    d.line([XL, AXIS_Y, XR + 40, AXIS_Y], fill=INK, width=3)
    d.text((XL, AXIS_Y + 32), "POWER OFF", font=F(MONO, 24), fill=MID, anchor="mm")
    lastx = XL + 70
    for tv, tl in TICKS:
        x = xm(t, tv)
        if x > XR + 40 or x - lastx < 110: continue
        d.line([x, AXIS_Y - 8, x, AXIS_Y + 8], fill=INK, width=3)
        d.text((x, AXIS_Y + 32), tl, font=F(MONO, 24), fill=MID, anchor="mm"); lastx = x
    if t >= T_GROW:
        x = xm(t, mm); d.line([x, LANE_Y0 - 50, x, AXIS_Y], fill=SIG, width=4)

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (8, 10))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255 * .2
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def labels(d, t):
    if T_STOP[6] <= t: stamp_box(d, (640, lane_y(4) - 10), "NATIONAL CATASTROPHE", t, T_STOP[6] + .05, size=54, ang=-7)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if t < T_GROW: return
    d.text((X0, 400), "WITHOUT POWER", font=F(MONO, 34), fill=MID)
    d.text((X0 + 300, 386), fmt(mins(t)), font=F(BLK, 64), fill=SIG)

NOTE = "scenario study · times schematic within the study's ranges"
def draw(img, d, t, line, note=NOTE):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)
def view(img, t, line, zoom, focus=(540, 860), note=NOTE):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))

FR = sorted(f for f in os.listdir(os.path.join(HERE, "hook3d")) if f.endswith(".png")) if os.path.isdir(os.path.join(HERE, "hook3d")) else []
_cache = {}
def frame3d(t):
    if not FR: return None
    i = min(len(FR) - 1, max(0, int(14 + (len(FR) - 15) * t / T_PULL)))   # starts at frame 14: the first block goes dark at ~0.2 s, the last at the cut
    if i not in _cache:
        _cache.clear(); _cache[i] = Image.open(os.path.join(HERE, "hook3d", FR[i])).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    return _cache[i]
def sc_hook(img, d, t):
    f = frame3d(t)
    if f is not None:                                   # pre-invert the lightness (keeps the hue): the global dark mapping flips it back
        a = np.asarray(f).astype(np.int16); a = a + 255 - a.max(axis=2, keepdims=True) - a.min(axis=2, keepdims=True)
        img.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (0, 0))
    d = ImageDraw.Draw(img)
    d.text((X0, 300), "POWER OUT.", font=F(BLK, 110), fill=(10, 10, 15))
    d.text((X0, 425), "YOUR TAP WATER: GONE IN HOURS.", font=F(BLK, 44), fill=(213, 48, 23))
def sc_setup(img, d, t):
    view(img, t, "WHAT FAILS FIRST?", 1.03 - .03 * prog(t, "setup"), note="Bundestag Drucksache 17/5672 · 2011")
    paper_card(img, t, cue("setup", "parliament") - .3, E("setup") + .1, "DEUTSCHER BUNDESTAG · TAB · 2011",
               "Gefährdung und Verletzbarkeit moderner Gesellschaften", "Verletzbarkeit", (cue("setup", "parliament") - .1, cue("setup", "say") + .2),
               foot="DRUCKSACHE 17/5672 · LONG, LARGE BLACKOUT", y=520)
def sc_minutes(img, d, t): view(img, t, "MINUTES", 1.0 + .03 * prog(t, "minutes"))
def sc_hours(img, d, t): view(img, t, "HOURS", 1.03 - .03 * prog(t, "hours"))
def sc_reveal(img, d, t): view(img, t, "DAY 1: HEALTH CARE" if t < T_STOP[5] else "DAYS: SHELVES EMPTY", 1.0 + .04 * prog(t, "reveal"))
def sc_why(img, d, t):                     # payoff: slow push toward the last lane, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    view(img, t, "WEEK 1" if t >= T_STOP[6] else "AND THEN?", 1.0 + .05 * k, focus=(560, 860 + 120 * k))

EP.cuts = {k: "stay" for k in ORDER[2:]}
EP.cuts["setup"] = "cut"
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "minutes": sc_minutes, "hours": sc_hours, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.6, .05), 0), (.6, thud(.5), -.3), (1.5, thud(.45), .3), (2.4, thud(.5), 0), (T_PULL, whoosh(.5, .04), 0),
      *[(T_STOP[i], thud(.35) if i >= 4 else pop(.16), -.4 + .13 * i) for i in range(7)]]
if __name__ == "__main__": EP.run(FX)

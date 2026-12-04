"""NOT JUST YOU – No. 186 (STANDARD, 03.12.2026 – series "How long it lasts", inspired by a zoom-out storage chart).
How long opened food lasts in the fridge (US guidelines, 4 °C, upper end of each range): raw chicken 2 days, leftovers
4 days, milk 1 week, eggs 5 weeks, mayonnaise 2 months, ketchup 6 months, mustard 1 year (USDA FoodKeeper,
FoodSafety.gov, FDA 2019).
ONE continuous object: 7 lanes, one per food. Each bar grows from the day it is opened and stops (grey + label) when
its time is up. The time axis zooms OUT the whole time (1 day → 1 week → 1 month → 1 year), so the early stops shrink
to dots. Hook: camera close on the ketchup lane, stamp "OPENED: TODAY", ring around the bottle, then pull back."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, is_light, camera
from stand import stamp_box
import cute; cute.LOUD = -14
from doku import paper_card
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "explain": .3, "fast": .35, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "explain", "fast", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 186, "THE FRIDGE", order=ORDER, dark=True, label="GUIDELINE · USDA / FDA · OPENED, 4 °C",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("USDA FoodKeeper · FoodSafety.gov ·", "FDA Refrigerator Storage Chart (2019)"),
                   music=dict(bpm=84, root=5, prog="major", audio="doku"),
                   cover=dict(words=["HOW LONG", "DOES OPEN", "KETCHUP LAST?"], bait=["6 MONTHS. MAYO: 2."], kicker="Your fridge, by the US guidelines."))
light_look(EP, ORDER, reveal=())

# food, life in days, spoken cue (beat, word) where its bar stops, label
FOODS = [("RAW CHICKEN", 2, ("fast", "two"), "2 DAYS"),
         ("LEFTOVERS", 4, ("fast", "four"), "4 DAYS"),
         ("MILK", 7, ("fast", "week"), "1 WEEK"),
         ("EGGS", 35, ("fast", "five"), "5 WEEKS"),
         ("MAYO", 60, ("reveal", "two"), "2 MONTHS"),
         ("KETCHUP", 180, ("reveal", "six"), "6 MONTHS"),
         ("MUSTARD", 365, ("why", "year"), "1 YEAR")]
KET, MUS = 5, 6
LANE_Y0, LANE_DY = 545, 88
def lane_y(i): return LANE_Y0 + i * LANE_DY
XL, XR = 330, 930                         # time axis: x of day 0 and of the right edge of the view
AXIS_Y = lane_y(6) + 62
TICKS = [(1, "1 DAY"), (7, "1 WEEK"), (30, "1 MONTH"), (91, "3 MONTHS"), (182, "6 MONTHS"), (365, "1 YEAR")]

T_SET = S("setup") - .1
T_GROW = cue("explain", "open") - .2      # bars start growing from day 0
T_STOP = [cue(b, w) - .05 for _, _, (b, w), _ in FOODS]
T_OPEN = .1; T_RING = .95; T_PULL = S("setup") - .15
# time keys (t, day): the clock runs so that each bar stops exactly on its spoken word
KEYS = [(T_GROW, 0.0), (E("explain"), 1.0)] + [(T_STOP[i], float(FOODS[i][1])) for i in range(7)] + [(TL.total, 400.0)]

def day(t):
    if t <= KEYS[0][0]: return 0.0
    for (t0, d0), (t1, d1) in zip(KEYS, KEYS[1:]):
        if t < t1:
            k = ease_io(clamp((t - t0) / max(.01, t1 - t0)))
            a, b = math.log1p(d0), math.log1p(d1)
            return math.expm1(a + (b - a) * k)
    return KEYS[-1][1]

def span(t):
    """visible days on the axis: zooms out with the clock (the cursor sits at ~85 % of the axis)"""
    return max(1.4, day(t) * 1.18)

def xd(t, dd): return XL + (XR - XL) * dd / span(t)

# ---------- small pictograms (drawn, no brands) ----------
def icon(d, i, x, y, s=1.0, col=INK):
    if i == 0:                                   # drumstick
        d.ellipse([x - 20 * s, y - 20 * s, x + 8 * s, y + 6 * s], fill=(196, 120, 70) if col == INK else col)
        d.line([x + 2 * s, y + 2 * s, x + 16 * s, y + 16 * s], fill=(235, 230, 220) if col == INK else col, width=int(6 * s))
        for ox, oy in ((14, 20), (20, 14)): d.ellipse([x + (ox - 4) * s, y + (oy - 4) * s, x + (ox + 4) * s, y + (oy + 4) * s], fill=(235, 230, 220) if col == INK else col)
    elif i == 1:                                 # take-away box
        d.polygon([(x - 18 * s, y - 6 * s), (x + 18 * s, y - 6 * s), (x + 13 * s, y + 18 * s), (x - 13 * s, y + 18 * s)], fill=col)
        d.line([x - 8 * s, y - 6 * s, x - 2 * s, y - 20 * s, x + 4 * s, y - 6 * s], fill=col, width=int(4 * s))
    elif i == 2:                                 # milk carton
        d.rectangle([x - 12 * s, y - 8 * s, x + 12 * s, y + 22 * s], fill=col); d.polygon([(x - 12 * s, y - 8 * s), (x, y - 20 * s), (x + 12 * s, y - 8 * s)], fill=col)
    elif i == 3:                                 # egg
        d.ellipse([x - 13 * s, y - 18 * s, x + 13 * s, y + 18 * s], fill=col)
    elif i == 4:                                 # jar with lid
        d.rounded_rectangle([x - 15 * s, y - 10 * s, x + 15 * s, y + 20 * s], radius=int(6 * s), fill=col); d.rectangle([x - 12 * s, y - 18 * s, x + 12 * s, y - 12 * s], fill=col)
    elif i == 5:                                 # squeeze bottle
        d.rounded_rectangle([x - 12 * s, y - 8 * s, x + 12 * s, y + 22 * s], radius=int(7 * s), fill=SIG if col == INK else col)
        d.polygon([(x - 7 * s, y - 8 * s), (x + 7 * s, y - 8 * s), (x + 2 * s, y - 22 * s), (x - 2 * s, y - 22 * s)], fill=col)
    else:                                        # mustard bottle, pointy cap
        d.rounded_rectangle([x - 11 * s, y - 6 * s, x + 11 * s, y + 22 * s], radius=int(6 * s), fill=(214, 170, 40) if col == INK else col)
        d.polygon([(x - 6 * s, y - 6 * s), (x + 6 * s, y - 6 * s), (x, y - 24 * s)], fill=col)


LINEUP = [(200, 640), (420, 640), (640, 640), (860, 640), (310, 930), (540, 930), (770, 930)]
HOPS = []                                  # roulette ring: hop times, slowing down (a guessing game)
_t, _dt = .25, .14
while _t < 3.4: HOPS.append(_t); _t += _dt; _dt *= 1.12
HOP_ORDER = [3, 0, 5, 2, 6, 1, 4, 3, 5, 0, 2, 1, 4, 5, 3, 0, 2, 4]
def big_bottle(d, t):
    """frame 0: the 7 foods in a big line-up, stamp "OPENED 1 YEAR AGO", a red ring hops from food to food (slowing
    down: which one is still fine?); from T_PULL each food flies to its lane icon"""
    if t >= T_PULL + .55: return
    m = ease_io(clamp((t - T_PULL) / .5))
    for i in range(7):
        k0 = ease(clamp((t + .12 - .02 * i) / .25))
        px, py = LINEUP[i]; tx, ty = 92, lane_y(i)
        x = px + (tx - px) * m; y = py + (ty - py) * m - (1 - k0) * 40
        s = (3.2 * k0) * (1 - m) + 1.0 * m
        if s <= .05: continue
        icon(d, i, x, y, s=s)
        if m < .3: d.text((x, y + 92), FOODS[i][0].split()[-1], font=F(MONO, 30), fill=INK, anchor="mm")
    if t < T_PULL:
        n = sum(1 for h in HOPS if h <= t)
        if n:
            j = HOP_ORDER[(n - 1) % len(HOP_ORDER)]; px, py = LINEUP[j]
            k = ease(clamp((t - HOPS[n - 1]) / .12)); rr = 95 * (1.12 - .12 * k)
            d.ellipse([px - rr, py - rr - 10, px + rr, py + rr - 10], outline=(232, 67, 42), width=12)

def objects(L, d, t):
    dd = day(t)
    if t < T_PULL: big_bottle(d, t); return
    for i, (name, life, _, lab) in enumerate(FOODS):
        y = lane_y(i)
        k = ease(clamp((t - .04 * i) / .4))                                   # lanes slide in: motion from frame 0
        ox = (1 - k) * -60
        if t >= T_PULL + .55: icon(d, i, 92 + ox, y)
        d.text((128 + ox, y), name, font=F(MONO, 30), fill=INK, anchor="lm")
        d.line([XL, y, XR + 40, y], fill=(222, 222, 216), width=2)              # lane track
        if t < T_GROW: d.ellipse([XL - 7, y - 7, XL + 7, y + 7], fill=INK); continue
        end = min(dd, life); x1 = xd(t, end)
        dead = dd >= life
        col = MID if dead else INK
        d.rounded_rectangle([XL - 7, y - 13, max(XL + 7, x1), y + 13], radius=13, fill=col)
        if dead:                                                              # stopped: cross at the end + label
            kk = ease(clamp((t - T_STOP[i]) / .25))
            sz = 11 * kk
            d.line([x1 - sz, y - sz, x1 + sz, y + sz], fill=SIG, width=5); d.line([x1 - sz, y + sz, x1 + sz, y - sz], fill=SIG, width=5)
            fresh = t - T_STOP[i] < 1.2
            d.text((x1 + 20, y), lab, font=F(BLK if fresh else MONO, 34 if fresh else 28), fill=SIG if fresh else MID, anchor="lm")
    # axis + ticks (zooming out)
    d.line([XL, AXIS_Y, XR + 40, AXIS_Y], fill=INK, width=3)
    d.text((XL, AXIS_Y + 34), "OPENED", font=F(MONO, 26), fill=MID, anchor="mm")
    lastx = XL + 60
    for tv, tl in TICKS:
        x = xd(t, tv)
        if x > XR + 40 or x - lastx < 120: continue
        d.line([x, AXIS_Y - 8, x, AXIS_Y + 8], fill=INK, width=3)
        d.text((x, AXIS_Y + 34), tl, font=F(MONO, 26), fill=MID, anchor="mm"); lastx = x
    if t >= T_GROW:                                                           # "now" cursor
        x = xd(t, dd); d.line([x, LANE_Y0 - 50, x, AXIS_Y], fill=SIG, width=4)
    big_bottle(d, t)

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (10, 12))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * .22
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def ring(d, t, x, y, rx, ry, t0, t1, w=10):
    if not (t0 <= t < t1): return
    k = ease(clamp((t - t0) / .6)); m = max(2, int(60 * k))
    pts = [(x + rx * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1)), y + ry * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1))) for j in range(m)]
    d.line(pts, fill=(232, 67, 42), width=w, joint="curve")

def labels(d, t):
    if T_OPEN <= t < T_PULL: stamp_box(d, (540, 1130), "OPENED 1 YEAR AGO", t, T_OPEN, size=52, ang=-6)
    ring(d, t, 92, lane_y(KET), 34, 38, T_PULL + .5, S("setup") + .3, w=6)
    ring(d, t, xd(t, 365) if day(t) >= 365 else xd(t, day(t)), lane_y(MUS), 44, 40, cue("why", "Your") - .1, TL.total + 1, w=7)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if t < T_GROW: return
    dd = day(t); n = int(dd + .5)
    d.text((X0, 400), "DAYS SINCE OPENING", font=F(MONO, 34), fill=MID)
    d.text((X0 + 410, 386), f"{n}", font=F(BLK, 64), fill=SIG)

def draw(img, d, t, line, note="US guideline · upper end of range · opened, at 4 °C"):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)

def view(img, t, line, zoom, focus, note="US guideline · upper end of range · opened, at 4 °C"):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)

FOC_HOOK = (400, lane_y(KET))
def sc_hook(img, d, t):                    # close on the ketchup lane, then pull back to all lanes
    view(img, t, "1 YEAR. WHICH ONE?", 1.0 + .05 * clamp(t / S("setup")), (540, 860))
def sc_setup(img, d, t):
    k = clamp((t - S("setup")) / max(.5, E("setup") + .3 - S("setup")))
    view(img, t, "AT 4 °C", 1.0 + .04 * k, (540, 860), note="FoodSafety.gov · USDA FoodKeeper")
    paper_card(img, t, cue("setup", "safety") - .3, E("setup") + .1, "USDA FSIS · FOODSAFETY.GOV",
               "Cold Food Storage Chart", "Storage Chart", (cue("setup", "four") - .2, cue("setup", "four") + .3),
               foot="REFRIGERATOR · 40 °F (4 °C) OR BELOW", y=520)
def sc_explain(img, d, t):
    k = clamp((t - S("explain")) / max(.5, E("explain") + .3 - S("explain")))
    view(img, t, "1 BAR = 1 FOOD", 1.04 - .04 * k, (540, 860))
def last_stop(t):
    n = [i for i in range(7) if t >= T_STOP[i]]
    return n[-1] if n else None
def sc_fast(img, d, t):
    i = last_stop(t); line = "THE CLOCK RUNS" if i is None or i < 0 else f"{FOODS[i][0].split()[-1]}: {FOODS[i][3]}"
    k = clamp((t - S("fast")) / max(.5, E("fast") + .3 - S("fast")))
    view(img, t, line, 1.0 + .03 * k, (540, 860))
def sc_reveal(img, d, t):
    line = "KETCHUP: 6 MONTHS" if t >= T_STOP[KET] else "MAYO: 2 MONTHS"
    k = clamp((t - S("reveal")) / max(.5, E("reveal") + .3 - S("reveal")))
    view(img, t, line, 1.03 + .03 * k, (560, 900))
def sc_why(img, d, t):                     # payoff: slow push toward the mustard bar, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    line = "MUSTARD: 1 YEAR" if t >= T_STOP[MUS] else "AND MUSTARD?"
    view(img, t, line, 1.0 + .1 * k, (540 + 120 * k, 860 + 140 * k))

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "explain": sc_explain, "fast": sc_fast, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), (T_OPEN, thud(.45), 0), *[(h, tick(.014), -.4 + .1 * (k % 8)) for k, h in enumerate(HOPS)], (T_PULL, whoosh(.6, .04), 0),
      (T_GROW, pop(.12), 0), *[(T_STOP[i], thud(.35) if i >= 4 else pop(.16), -.4 + .13 * i) for i in range(7)]]
if __name__ == "__main__": EP.run(FX)

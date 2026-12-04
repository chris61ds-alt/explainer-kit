"""NOT JUST YOU – No. 186 v2 (STANDARD, 04.12.2026 – series "How long it lasts" #1: the fridge).
Chris 04.12.: no question hook, just show it; at least twice as many items; the longer-lasting ones only come in when
others drop out. 18 foods, opened today, fridge at 4 °C, upper end of each US guideline range (FoodSafety.gov chart,
USDA FoodKeeper, FoodKeeper via Consumer Reports). v1 is kept in _v1/.
ONE continuous object: 7 lanes. Each bar runs from the day the food is opened; when its time is up it turns grey with a
cross and its label, then slides out, and the next (longer-lasting) food slides into that lane – its bar already as long
as the days that have passed. The time axis zooms out the whole time (1 day → 1 week → 1 month → 1 year). Last one
standing: mustard."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, camera
from stand import stamp_box
import cute; cute.LOUD = -14
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "week": .3, "weeks": .3, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "week", "weeks", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 186, "THE FRIDGE", order=ORDER, dark=True, label="GUIDELINE · USDA / FOODSAFETY.GOV · OPENED, 4 °C",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("FoodSafety.gov storage chart ·", "USDA FoodKeeper"),
                   music=dict(bpm=84, root=5, prog="major", audio="doku"),
                   cover=dict(words=["YOUR FRIDGE,", "OPENED TODAY.", "18 CLOCKS."], bait=["CHICKEN: 2 DAYS. MUSTARD: 1 YEAR."], kicker="US food safety guidelines."))
light_look(EP, ORDER, reveal=())

# name, life in days, label (upper end of each range)
FOODS = [("RAW CHICKEN", 2, "2 DAYS"), ("MINCE", 2, "2 DAYS"), ("LEFTOVERS", 4, "4 DAYS"), ("PIZZA", 4, "4 DAYS"),
         ("SOUP", 4, "4 DAYS"), ("LUNCH MEAT", 5, "5 DAYS"), ("STEAK", 5, "5 DAYS"), ("MILK", 7, "1 WEEK"),
         ("BACON", 7, "1 WEEK"), ("SOFT CHEESE", 7, "1 WEEK"), ("SOUR CREAM", 21, "3 WEEKS"), ("HARD CHEESE", 28, "4 WEEKS"),
         ("EGGS", 35, "5 WEEKS"), ("MAYO", 60, "2 MONTHS"), ("BUTTER", 90, "3 MONTHS"), ("KETCHUP", 180, "6 MONTHS"),
         ("MARGARINE", 180, "6 MONTHS"), ("MUSTARD", 365, "1 YEAR")]
N = len(FOODS); LANES = 7; MUS = N - 1
LANE_Y0, LANE_DY = 560, 86
def lane_y(i): return LANE_Y0 + i * LANE_DY
XL, XR = 370, 930
AXIS_Y = lane_y(6) + 62
TICKS = [(1, "1 DAY"), (7, "1 WEEK"), (30, "1 MONTH"), (91, "3 MONTHS"), (182, "6 MONTHS"), (365, "1 YEAR")]

T_GO = .1                                   # the clock starts right away (hours tick in the hook)
KEYS = [(0.0, 1.6), (1.0, 2.0), (cue("setup", "four") - .05, 4.0),
        (cue("week", "week") - .05, 7.0), (cue("week", "five") - .05, 35.0), (cue("weeks", "two") - .05, 60.0),
        (cue("weeks", "three") - .05, 90.0), (cue("reveal", "six") - .05, 180.0), (cue("why", "year") - .05, 365.0),
        (TL.total, 380.0)]
def day(t):
    if t <= KEYS[0][0]: return KEYS[0][1]
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t < t1:
            k = ease_io(clamp((t - t0) / max(.01, t1 - t0)))
            return math.expm1(math.log1p(a) + (math.log1p(b) - math.log1p(a)) * k)
    return KEYS[-1][1]
def span(t): return max(2.6, day(t) * 1.18)
def xd(t, dd): return XL + (XR - XL) * dd / span(t)
def t_of(dd):
    lo, hi = 0.0, TL.total
    for _ in range(40):
        mid = (lo + hi) / 2
        if day(mid) >= dd: hi = mid
        else: lo = mid
    return hi
T_DIE = [t_of(f[1]) for f in FOODS]
HOLD, OUT, IN = .8, .3, .35                  # a dead bar stays HOLD s, slides out in OUT s, the next slides in in IN s
# lane assignment by simulation: the first 7 foods fill the lanes; each freed lane takes the next food in the queue
LANE, T_IN, T_OUT = {}, {}, {}
for i in range(LANES): LANE[i] = i; T_IN[i] = 0.0
queue = list(range(LANES, N)); active = list(range(LANES))
while queue:
    active.sort(key=lambda i: T_DIE[i]); i = active.pop(0)
    T_OUT[i] = T_DIE[i] + HOLD
    j = queue.pop(0); LANE[j] = LANE[i]; T_IN[j] = T_OUT[i] + OUT; active.append(j)
for i in range(N): T_OUT.setdefault(i, 1e9)


BROWN, RED, CREAM, YEL, PINK = (150, 95, 55), (200, 60, 45), (246, 240, 222), (230, 190, 70), (226, 150, 140)
def icon(d, name, x, y, s=1.0):
    """small drawn pictogram per food (no brands)"""
    k = lambda v: v * s
    if name == "RAW CHICKEN":
        d.ellipse([x - k(16), y - k(16), x + k(8), y + k(8)], fill=PINK); d.line([x + k(2), y + k(2), x + k(15), y + k(15)], fill=CREAM, width=int(k(6)))
        for ox, oy in ((13, 18), (18, 13)): d.ellipse([x + k(ox - 4), y + k(oy - 4), x + k(ox + 4), y + k(oy + 4)], fill=CREAM)
    elif name == "MINCE":
        for ox, oy in ((-8, -4), (6, -6), (-2, 6), (9, 6), (-10, 8)): d.ellipse([x + k(ox - 8), y + k(oy - 7), x + k(ox + 8), y + k(oy + 7)], fill=RED)
    elif name == "LEFTOVERS":
        d.polygon([(x - k(16), y - k(4)), (x + k(16), y - k(4)), (x + k(12), y + k(16)), (x - k(12), y + k(16))], fill=CREAM, outline=INK)
        d.line([x - k(6), y - k(4), x - k(1), y - k(16), x + k(4), y - k(4)], fill=INK, width=int(k(3)))
    elif name == "PIZZA":
        d.polygon([(x - k(16), y - k(14)), (x + k(16), y - k(14)), (x, y + k(18))], fill=YEL); d.line([x - k(16), y - k(14), x + k(16), y - k(14)], fill=BROWN, width=int(k(5)))
        for ox, oy in ((-5, -6), (5, -4), (0, 4)): d.ellipse([x + k(ox - 3), y + k(oy - 3), x + k(ox + 3), y + k(oy + 3)], fill=RED)
    elif name == "SOUP":
        d.chord([x - k(18), y - k(10), x + k(18), y + k(22)], 0, 180, fill=INK); d.line([x - k(18), y + k(6), x + k(18), y + k(6)], fill=INK, width=int(k(3)))
        for q in range(2): d.arc([x - k(8) + k(10) * q, y - k(14), x + k(2) + k(10) * q, y + k(2)], 200, 340, fill=MID, width=int(k(3)))
    elif name == "LUNCH MEAT":
        for q in range(3): d.ellipse([x - k(16) + k(6) * q, y - k(12) + k(3) * q, x + k(6) + k(6) * q, y + k(10) + k(3) * q], fill=PINK, outline=CREAM)
    elif name == "STEAK":
        d.ellipse([x - k(18), y - k(12), x + k(18), y + k(14)], fill=RED); d.ellipse([x - k(6), y - k(6), x + k(6), y + k(6)], fill=CREAM)
    elif name == "MILK":
        d.rectangle([x - k(11), y - k(8), x + k(11), y + k(20)], fill=CREAM, outline=INK); d.polygon([(x - k(11), y - k(8)), (x, y - k(20)), (x + k(11), y - k(8))], fill=INK)
    elif name == "BACON":
        for q in range(2): d.line([(x - k(18), y - k(6) + k(12) * q), (x - k(6), y - k(10) + k(12) * q), (x + k(6), y - k(2) + k(12) * q), (x + k(18), y - k(6) + k(12) * q)], fill=RED, width=int(k(6)))
    elif name in ("SOFT CHEESE", "HARD CHEESE"):
        d.polygon([(x - k(18), y + k(14)), (x + k(18), y + k(14)), (x + k(18), y - k(10))], fill=CREAM if name == "SOFT CHEESE" else YEL, outline=INK)
        if name == "HARD CHEESE":
            for ox, oy in ((6, 6), (12, -1)): d.ellipse([x + k(ox - 3), y + k(oy - 3), x + k(ox + 3), y + k(oy + 3)], fill=(200, 160, 50))
    elif name in ("SOUR CREAM", "MARGARINE"):
        d.polygon([(x - k(16), y - k(10)), (x + k(16), y - k(10)), (x + k(12), y + k(16)), (x - k(12), y + k(16))], fill=CREAM if name == "SOUR CREAM" else YEL, outline=INK)
        d.rectangle([x - k(18), y - k(16), x + k(18), y - k(10)], fill=INK)
    elif name == "EGGS":
        d.ellipse([x - k(12), y - k(17), x + k(12), y + k(17)], fill=CREAM, outline=INK)
    elif name == "MAYO":
        d.rounded_rectangle([x - k(14), y - k(10), x + k(14), y + k(20)], radius=int(k(6)), fill=CREAM, outline=INK); d.rectangle([x - k(11), y - k(18), x + k(11), y - k(11)], fill=INK)
    elif name == "BUTTER":
        d.polygon([(x - k(18), y), (x + k(8), y), (x + k(18), y - k(10)), (x - k(8), y - k(10))], fill=(250, 230, 150), outline=INK)
        d.rectangle([x - k(18), y, x + k(8), y + k(12)], fill=YEL, outline=INK)
    elif name == "KETCHUP":
        d.rounded_rectangle([x - k(11), y - k(8), x + k(11), y + k(20)], radius=int(k(6)), fill=SIG); d.polygon([(x - k(6), y - k(8)), (x + k(6), y - k(8)), (x + k(2), y - k(20)), (x - k(2), y - k(20))], fill=INK)
    elif name == "MUSTARD":
        d.rounded_rectangle([x - k(10), y - k(6), x + k(10), y + k(20)], radius=int(k(6)), fill=(214, 170, 40)); d.polygon([(x - k(6), y - k(6)), (x + k(6), y - k(6)), (x, y - k(22))], fill=INK)

def gone(t): return sum(1 for i in range(N) if t >= T_DIE[i] and i != MUS)   # mustard reaching a year is the survivor, not a loss

def objects(L, d, t):
    dd = day(t)
    for k in range(LANES):
        y = lane_y(k); d.line([XL, y, XR + 40, y], fill=(222, 222, 216), width=2)
    for i, (name, life, lab) in enumerate(FOODS):
        if t < T_IN[i] or t >= T_OUT[i] + OUT: continue
        y = lane_y(LANE[i])
        if T_IN[i] == 0: ox = 0                         # the first 7 lanes are there from frame 0
        else: kin = ease(clamp((t - T_IN[i]) / IN)); ox = (1 - kin) * 700
        if t >= T_OUT[i]: ox = -ease_io(clamp((t - T_OUT[i]) / OUT)) * 900
        dead = dd >= life; last = i == MUS
        xf = xd(t, life) + ox                                   # faint red finish line: this lane's deadline, if in view
        if not dead and xf <= XR + 40:
            for yy in range(int(y - 34), int(y + 34), 12): d.line([xf, yy, xf, yy + 7], fill=SIG, width=8)
        if dd >= life and t - T_DIE[i] < .35:                          # full-lane red flash at the moment it dies
            fa = 1 - (t - T_DIE[i]) / .35
            d.rectangle([40 + ox, y - 34, 1040 + ox, y + 34], fill=tuple(int(BG[c] + ((250, 205, 196)[c] - BG[c]) * fa) for c in range(3)))
        icon(d, name, 76 + ox, y, 1.15)
        d.text((112 + ox, y), name, font=F(BLK if last else MONO, 28), fill=SIG if last else INK, anchor="lm")
        end = min(dd, life); x1 = xd(t, end) + ox
        d.rounded_rectangle([XL - 7 + ox, y - 13, max(XL + 7 + ox, x1), y + 13], radius=13, fill=MID if dead else (SIG if last else INK))
        if dead:
            kk = ease(clamp((t - T_DIE[i]) / .25)); sz = 11 * kk
            d.line([x1 - sz, y - sz, x1 + sz, y + sz], fill=SIG, width=5); d.line([x1 - sz, y + sz, x1 + sz, y - sz], fill=SIG, width=5)
            d.text((min(x1 + 20, 880), y), lab, font=F(BLK, 30), fill=SIG, anchor="lm")
    d.line([XL, AXIS_Y, XR + 40, AXIS_Y], fill=INK, width=3)
    d.text((XL, AXIS_Y + 34), "OPENED", font=F(MONO, 26), fill=MID, anchor="mm")
    lastx = XL + 60
    for tv, tl in TICKS:
        x = xd(t, tv)
        if x > XR + 40 or x - lastx < 120: continue
        d.line([x, AXIS_Y - 8, x, AXIS_Y + 8], fill=INK, width=3)
        d.text((x, AXIS_Y + 34), tl, font=F(MONO, 26), fill=MID, anchor="mm"); lastx = x
    if t >= T_GO:
        x = xd(t, dd); d.line([x, LANE_Y0 - 50, x, AXIS_Y], fill=SIG, width=4)

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (10, 12))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * .22
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def labels(d, t):
    if T_DIE[0] <= t < T_DIE[0] + 1.4: stamp_box(d, (700, lane_y(0) + 44), "2 DAYS", t, T_DIE[0], size=80, ang=-8)
    if t >= T_DIE[MUS] + .1:
        stamp_box(d, (620, lane_y(LANE[MUS]) - 110), "LAST ONE STANDING", t, T_DIE[MUS] + .1, size=54, ang=-7)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    dd = day(t)
    d.text((X0, 400), "DAYS OPEN", font=F(MONO, 34), fill=MID)
    d.text((X0 + 210, 386), f"{int(dd)}" if dd >= 1 else f"{int(dd * 24)} H", font=F(BLK, 64), fill=SIG)
    d.text((X1 - 190, 400), "GONE", font=F(MONO, 34), fill=MID, anchor="ra")
    d.text((X1, 386), f"{gone(t)}/{N}", font=F(BLK, 64), fill=SIG, anchor="ra")

NOTE = "US guideline · upper end of range · opened, at 4 °C"
def draw(img, d, t, line, note=NOTE):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)
def view(img, t, line, zoom, focus=(540, 860), note=NOTE):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))
def live_line(t, default):
    n = [i for i in range(N) if t >= T_DIE[i]]
    if n and t - T_DIE[n[-1]] < 2.5:
        f = FOODS[n[-1]]; return f"{f[0].split()[-1]}: {f[2]}"
    return default

def sc_hook(img, d, t): view(img, t, "18 FOODS. 1 SURVIVES.", 1.06 - .06 * clamp(t / S("setup")))
def sc_setup(img, d, t): view(img, t, live_line(t, "US GUIDELINES"), 1.0 + .03 * prog(t, "setup"))
def sc_week(img, d, t): view(img, t, live_line(t, "DAY 3"), 1.03 - .03 * prog(t, "week"))
def sc_weeks(img, d, t): view(img, t, live_line(t, "WEEKS"), 1.0 + .03 * prog(t, "weeks"))
def sc_reveal(img, d, t): view(img, t, live_line(t, "MONTHS"), 1.03 - .03 * prog(t, "reveal"))
def sc_why(img, d, t):                     # payoff: slow push toward the mustard bar, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    view(img, t, "MUSTARD: 1 YEAR" if t >= T_DIE[MUS] else "LAST ONE?", 1.0 + .06 * k, focus=(560, 860 + (lane_y(LANE[MUS]) - 860) * .5 * k))

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "week": sc_week, "weeks": sc_weeks, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), *[(.03 * i, tick(.01), -.4 + .1 * (i % 8)) for i in range(LANES)], (T_GO, pop(.14), 0),
      *[(T_DIE[i], thud(.3) if FOODS[i][1] >= 60 else pop(.12), -.4 + .05 * i) for i in range(N)],
      *[(T_IN[i], whoosh(.25, .02), .3) for i in range(LANES, N)]]
if __name__ == "__main__": EP.run(FX)

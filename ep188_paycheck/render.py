"""NOT JUST YOU – No. 188 (STAND, 03.12.2026 – series "How long it lasts" #3: no paycheck).
Bankrate / SSRS, May 2025, 1,030 US adults: no emergency savings 24 %, less than 3 months 30 %, 3–5 months 19 %,
6 months or more 27 %.
ONE continuous object: 100 dots (1 dot = 1 in 100) ride along a time axis that zooms out (day 1 → 1 week → 1 month →
3 months → 6 months). When someone's savings run out, their dot drops into the "OUT" pile (schematic: inside each range
the drop days are spread evenly). Hook: a paycheck slides in, stamp "STOPPED", the 100 dots pour in, YOU? marker."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, camera
from stand import stamp_box, you_marker
import cute; cute.LOUD = -14
from doku import paper_card
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "explain": .3, "drop": .35, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "explain", "drop", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 188, "NO PAYCHECK", order=ORDER, dark=True, label="SURVEY · BANKRATE / SSRS 2025 · 1,030 US ADULTS",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("Bankrate Emergency Savings Survey 2025,", "SSRS, May 16–19, 2025 (n = 1,030)"),
                   music=dict(bpm=76, root=9, prog="minor", audio="doku"),
                   cover=dict(words=["IF YOUR PAYCHECK", "STOPPED TODAY,", "HOW LONG?"], bait=["HALF ARE OUT BY MONTH 3."], kicker="US survey, 2025."))
light_look(EP, ORDER, reveal=())

# drop day per dot (schematic inside each range): 24 at day 0, 30 spread 3..90, 19 spread 90..180, 27 survive
rng = np.random.default_rng(188)
DROP = [0.0] * 24 + list(np.linspace(3, 88, 30)) + list(np.linspace(92, 178, 19)) + [1e9] * 27
SLOT = list(rng.permutation(100))                   # which grid slot each dot sits in (mixes the groups)
YOU = SLOT.index(57)                                # the dot under the YOU? marker (a survivor slot is not implied)
PITCH, R = 32, 11
AX_Y, XL, XR = 960, 130, 950
TICKS = [(1, "DAY 1"), (7, "1 WEEK"), (30, "1 MONTH"), (90, "3 MONTHS"), (180, "6 MONTHS")]

T_PULL = S("setup") - .15
T_DOTS = 1.15
KEYS = [(cue("explain", "drop") - .2, 0.0), (cue("drop", "twenty") - .1, 0.4), (cue("reveal", "half") - .3, 90.0), (S("why") - .1, 90.0),
        (cue("why", "six") - .05, 180.0), (TL.total, 200.0)]
T_D0 = KEYS[1][0]; T_M3 = KEYS[2][0]; T_M6 = KEYS[4][0]
def day(t):
    if t <= KEYS[0][0]: return 0.0
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t < t1:
            k = ease_io(clamp((t - t0) / max(.01, t1 - t0)))
            return math.expm1(math.log1p(a) + (math.log1p(b) - math.log1p(a)) * k)
    return KEYS[-1][1]
def span(t): return max(2.0, day(t) * 1.18)
def xd(t, dd): return XL + (XR - XL) * dd / span(t)
def drop_t(i):
    """moment dot i falls: the first frame its drop day is reached (day-0 dots fall at T_D0)"""
    if DROP[i] > 1e8: return 1e9
    if DROP[i] == 0: return T_D0 + .02 * (i % 24)
    lo, hi = T_D0, TL.total
    for _ in range(30):
        mid = (lo + hi) / 2
        if day(mid) >= DROP[i]: hi = mid
        else: lo = mid
    return hi
DT = [drop_t(i) for i in range(100)]
OUT_ORDER = sorted(range(100), key=lambda i: DT[i])
OUT_RANK = {i: k for k, i in enumerate(OUT_ORDER)}

def standing(t): return sum(1 for i in range(100) if t < DT[i])

def paycheck(d, t):
    if t >= 1.6: return
    m = ease_io(clamp((t - 1.05) / .5)); k0 = ease(clamp(t / .3))
    cx = 540 - (1 - k0) * 500; cy = 760 - m * 500; a = 1 - m
    if a <= 0: return
    w, h = 760, 300
    col = tuple(int(BG[c] + ((250, 248, 238)[c] - BG[c]) * a) for c in range(3))
    ink = tuple(int(BG[c] + (INK[c] - BG[c]) * a) for c in range(3))
    d.rectangle([cx - w / 2 + 12, cy - h / 2 + 14, cx + w / 2 + 12, cy + h / 2 + 14], fill=tuple(int(BG[c] * .93) for c in range(3)) if a > .5 else BG)
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=col, outline=ink, width=4)
    d.text((cx - w / 2 + 30, cy - h / 2 + 26), "PAYCHECK", font=F(MONO, 30), fill=ink)
    d.text((cx - w / 2 + 30, cy - h / 2 + 70), "PAY TO: YOU", font=F(MONO, 30), fill=ink)
    d.text((cx + w / 2 - 30, cy - h / 2 + 60), "$ ••••", font=F(BLK, 64), fill=ink, anchor="ra")
    for j in range(2): d.line([cx - w / 2 + 30, cy + 40 + 40 * j, cx + w / 2 - 30 - 140 * j, cy + 40 + 40 * j], fill=ink, width=3)

def block_xy(t, i):
    """grid slot of dot i in the riding block (10 x 10), left of the cursor"""
    r, c = divmod(SLOT[i], 10)
    cx = xd(t, day(t)) if t >= KEYS[0][0] else XL
    x0 = max(70, min(cx - 10 * PITCH + R, 600))
    return x0 + c * PITCH, AX_Y - 40 - (9 - r) * PITCH

def out_xy(i):
    k = OUT_RANK[i]; r, c = divmod(k, 25)
    return 190 + c * 30, AX_Y + 56 + r * 30

def objects(L, d, t):
    paycheck(d, t)
    # axis + ticks (zooming out)
    if t >= T_DOTS:
        d.line([XL, AX_Y, XR + 30, AX_Y], fill=INK, width=3)
        lastx = -999
        for tv, tl in TICKS:
            x = xd(t, tv)
            if x > XR + 20 or x - lastx < 130: continue
            d.line([x, AX_Y - 8, x, AX_Y + 8], fill=INK, width=3)
            d.text((x, AX_Y - 26), tl, font=F(MONO, 24), fill=MID, anchor="mm"); lastx = x
        if t >= KEYS[0][0]:
            x = xd(t, day(t)); d.line([x, 560, x, AX_Y], fill=SIG, width=4)
        d.text((60, AX_Y + 56), "OUT", font=F(MONO, 24), fill=MID, anchor="lm")
    for i in range(100):
        k = ease(clamp((t - T_DOTS - .008 * SLOT[i]) / .35))          # dots pour in from above
        if k <= 0: continue
        if t < DT[i]:
            x, y = block_xy(t, i); y -= (1 - k) * 200
            d.ellipse([x - R, y - R, x + R, y + R], fill=SIG if i == YOU and t < S("drop") else INK)
        else:
            kk = ease_io(clamp((t - DT[i]) / .45))
            x0, y0 = block_xy(DT[i], i); x1, y1 = out_xy(i)
            x = x0 + (x1 - x0) * kk; y = y0 + (y1 - y0) * kk - 60 * math.sin(math.pi * kk)
            d.ellipse([x - R + 2, y - R + 2, x + R - 2, y + R - 2], fill=MID)

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (8, 10))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255 * .22
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def labels(d, t):
    if .3 <= t < 1.1: stamp_box(d, (560, 780), "STOPPED", t, .3, size=110, ang=-12)
    if T_DOTS + .6 <= t < S("drop"):
        x, y = block_xy(t, YOU); you_marker(d, x, y - 16, t, T_DOTS + .6)
    if T_M3 <= t < S("why"): stamp_box(d, (700, 760), "54 OUT", t, T_M3 + .1, size=80, ang=-8)
    if t >= T_M6 + .3 and t >= cue("why", "twenty") - .1: stamp_box(d, (720, 700), "27 LEFT", t, T_M6 + .3, size=80, ang=-8)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if t < T_DOTS: return
    d.text((X0, 400), "STILL STANDING", font=F(MONO, 34), fill=MID)
    d.text((X0 + 330, 386), f"{standing(t)}", font=F(BLK, 64), fill=SIG)

NOTE = "1 dot = 1 in 100 · drop days within each range: schematic"
def draw(img, d, t, line, note=NOTE):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)
def view(img, t, line, zoom, focus=(540, 860), note=NOTE):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))

def sc_hook(img, d, t): view(img, t, "NO PAYCHECK. NOW?", 1.0 + .05 * clamp(t / T_PULL))
def sc_setup(img, d, t):
    view(img, t, "1,030 ADULTS", 1.03 - .03 * prog(t, "setup"), note="Bankrate / SSRS · May 2025")
    paper_card(img, t, cue("setup", "Bankrate") - .2, E("setup") + .1, "BANKRATE · SSRS · MAY 2025",
               "Emergency Savings Survey", "Emergency Savings", (cue("setup", "Bankrate") - .05, cue("setup", "survey") + .2),
               foot="SURVEY · 1,030 U.S. ADULTS", y=520)
def sc_explain(img, d, t): view(img, t, "1 DOT = 1 IN 100", 1.0 + .04 * prog(t, "explain"))
def sc_drop(img, d, t): view(img, t, "DAY 1: 24 OUT" if t >= T_D0 else "DAY 1", 1.04 - .04 * prog(t, "drop"))
def sc_months(img, d, t): view(img, t, "30 MORE: < 3 MONTHS", 1.0 + .03 * prog(t, "months"))
def sc_reveal(img, d, t): view(img, t, "MONTH 3: 54 OUT" if t >= T_M3 else "30 MORE: < 3 MONTHS", 1.0 + .04 * prog(t, "reveal"))
def sc_why(img, d, t):                     # payoff: slow pull back onto the whole picture, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    view(img, t, "6 MONTHS: 27 LEFT" if t >= T_M6 else "SIX MONTHS IN", 1.06 - .06 * k, focus=(560 - 20 * k, 880 - 20 * k))

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "explain": sc_explain, "drop": sc_drop, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), -.4), (.3, thud(.5), 0), *[(T_DOTS + .08 * j, tick(.012), -.5 + .1 * j) for j in range(10)], (T_DOTS + .6, pop(.16), .2),
      (T_PULL, whoosh(.5, .04), 0), *[(T_D0 + .02 * j, tick(.01), -.4 + .03 * j) for j in range(0, 24, 2)], (T_D0, thud(.4), -.3),
      (T_M3 + .1, thud(.45), .2), (T_M6 + .3, thud(.45), .3)]
if __name__ == "__main__": EP.run(FX)

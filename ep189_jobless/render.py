"""NOT JUST YOU – No. 189 (STANDARD, 03.12.2026 – scenario series: how many jobs until it breaks?).
Real anchors: normal ~5 %, Germany early 1932 24 % (Dimsdale et al. 2006), USA 1933 one in four (CRS R40655),
South Africa Q1 2026 32.7 % (Stats SA), Greece youth April 2013 58.7 % (Eurostat). 50 % for a whole country: SCENARIO.
ONE continuous object: 100 dots (1 dot = 1 worker in 100) that turn grey as jobs go, plus a "ladder" on the right with
the real cases. Beyond one in three for a whole country the dots turn into dashed "?" circles: no data, only scenario.
Hook: the counter races up from 5 %, the dots fall grey row by row and freeze at "50 %?" with a red ring."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, camera
from stand import stamp_box, you_marker
import cute; cute.LOUD = -14
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "history": .3, "reveal": .8, "youth": .3, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "history", "reveal", "youth", "why", "end"]
EP = ThreadEpisode(TL, 189, "JOBLESS", order=ORDER, dark=True, label="DATA + SCENARIO · NATIONAL STATISTICS",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("Dimsdale et al. 2006 · CRS R40655 ·", "Stats SA QLFS 2026 · Eurostat 2013"),
                   music=dict(bpm=72, root=4, prog="minor", audio="doku"),
                   cover=dict(words=["IF HALF OF US", "LOST OUR JOBS,", "WHAT BREAKS?"], bait=["GERMANY 1932: 24%."], kicker="Real crises, then a scenario."))
light_look(EP, ORDER, reveal=())

ORDER_G = list(np.random.default_rng(189).permutation(100))
RANK = {p: k for k, p in enumerate(ORDER_G)}
YOUDOT = ORDER_G[30]                                    # the viewer's dot in the hook (goes grey at 2.0 s)
GX0, GY0, P, RD = 96, 560, 62, 22                     # 10 x 10 grid, x 96–654, y 560–1118
def xy(i): r, c = divmod(i, 10); return GX0 + c * P, GY0 + r * P
LX, LY0, LY1 = 760, 1130, 560                         # ladder: 0 % at LY0, 100 % at LY1
def ly(p): return LY0 + (LY1 - LY0) * p / 100

T_PULL = S("setup") - .1
J_KEYS = [(0.0, 5.0), (2.2, 50.0), (T_PULL, 50.0), (cue("setup", "Gray") - .2, 0.0), (cue("history", "Five") - .1, 5.0),
          (cue("history", "twenty") - .1, 24.0), (cue("reveal", "four") - .15, 25.0), (cue("reveal", "three") - .15, 33.0),
          (cue("youth", "six") - .15, 58.0), (E("youth") + .1, 58.0), (S("why") + .3, 33.0), (cue("why", "Half") - .1, 33.0),
          (cue("why", "Half") + .8, 50.0), (TL.total, 50.0)]
def J(t):
    if t <= J_KEYS[0][0]: return J_KEYS[0][1]
    for (t0, a), (t1, b) in zip(J_KEYS, J_KEYS[1:]):
        if t < t1: return a + (b - a) * ease_io(clamp((t - t0) / max(.01, t1 - t0)))
    return J_KEYS[-1][1]
T_HALF = cue("why", "Half") - .1
CASES = [(5, "NORMAL YEAR", cue("history", "Five") - .1), (24, "GERMANY 1932", cue("history", "twenty") - .1),
         (25, "USA 1933", cue("reveal", "four") - .15), (33, "S. AFRICA TODAY", cue("reveal", "three") - .15),
         (58, "GREECE 2013 · YOUNG", cue("youth", "six") - .15)]

def scenario(t): return t >= T_HALF or t < T_PULL       # in the hook and from "Half of everyone?": beyond 33 = no data

def objects(L, d, t):
    j = J(t); n = int(round(j)); real_max = 33 if scenario(t) else 100
    youth = S("youth") - .1 <= t < S("why") + .3
    for i in range(100):
        x, y = xy(i)
        k = ease(clamp((t - .012 * i) / .3)); y -= (1 - k) * 40                   # dots drop in: motion from frame 0
        g = RANK[i] < n
        if g and RANK[i] >= real_max:                                              # beyond the data: dashed "?"
            for a in range(0, 360, 40): d.arc([x - RD, y - RD, x + RD, y + RD], a, a + 22, fill=SIG, width=5)
            continue
        col = (178, 178, 172) if g else (INK if not youth else (90, 90, 90))
        if i == YOUDOT and t < T_PULL: col = (178, 178, 172) if t >= 2.0 else SIG
        d.ellipse([x - RD, y - RD, x + RD, y + RD], fill=col)
    # ladder with the real cases
    d.line([LX, LY0, LX, LY1], fill=INK, width=6)
    for p in (0, 50, 100):
        d.line([LX - 12, ly(p), LX + 12, ly(p)], fill=INK, width=4)
        d.text((LX - 20, ly(p)), f"{p}%", font=F(MONO, 24), fill=MID, anchor="rm")
    for p, lab, tc in CASES:
        if t >= tc:
            kk = ease(clamp((t - tc) / .3)); yy = ly(p); ty = yy + {5: 0, 24: 16, 25: -14, 33: -34, 58: 0}[p]
            d.line([LX, yy, LX + 24 * kk, yy, LX + 32 * kk, ty], fill=SIG if p == 58 else INK, width=4)
            d.text((LX + 38, ty), f"{p}% {lab}", font=F(MONO, 22), fill=SIG if p == 58 else INK, anchor="lm")
    if scenario(t) and t >= T_PULL:                                               # the dashed zone above the data
        y0, y1 = ly(33), ly(100)
        for yy in range(int(y1), int(y0), 22): d.line([LX + 14, yy, LX + 14, yy + 10], fill=SIG, width=4)
        d.text((LX + 38, ly(70)), "NO DATA:", font=F(BLK, 26), fill=SIG, anchor="lm")
        d.text((LX + 38, ly(70) + 32), "SCENARIO", font=F(BLK, 26), fill=SIG, anchor="lm")
    yy = ly(j); d.polygon([(LX - 6, yy), (LX - 28, yy - 14), (LX - 28, yy + 14)], fill=SIG)   # level marker

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (8, 10))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255 * .22
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def ring(d, x, y, rx, ry, t, t0, t1, w=12):
    if not (t0 <= t < t1): return
    k = ease(clamp((t - t0) / .6)); m = max(2, int(60 * k))
    pts = [(x + rx * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * k * q / (m - 1)), y + ry * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * k * q / (m - 1))) for q in range(m)]
    d.line(pts, fill=(232, 67, 42), width=w, joint="curve")

def labels(d, t):
    if t < 2.2: you_marker(d, xy(YOUDOT)[0], xy(YOUDOT)[1] - 22, t, 0.0, label="YOU")
    if 2.2 <= t < T_PULL:
        stamp_box(d, (375, 840), "50%?", t, 2.2, size=150, ang=-8)
    ring(d, 375, 840, 330, 330, t, 1.5, T_PULL, w=14)
    if cue("history", "democracy") - .2 <= t < S("reveal"):
        stamp_box(d, (375, 840), "1933: DEMOCRACY GONE", t, cue("history", "democracy") - .2, size=52, ang=-6)
    if t >= cue("why", "country") - .1:
        stamp_box(d, (375, 840), "SCENARIO", t, cue("why", "country") - .1, size=90, ang=-8)
    if t >= cue("why", "dot") - .1:
        you_marker(d, xy(ORDER_G[49])[0], xy(ORDER_G[49])[1] - 20, t, cue("why", "dot") - .1)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    d.text((X0, 400), "YOUNG PEOPLE JOBLESS" if S("youth") - .1 <= t < S("why") + .3 else "JOBLESS", font=F(MONO, 34), fill=MID)
    off = 450 if S("youth") - .1 <= t < S("why") + .3 else 170
    d.text((X0 + off, 386), f"{int(round(J(t)))}%", font=F(BLK, 64), fill=SIG)

NOTE = "1 dot = 1 worker in 100 · rates not perfectly comparable · beyond 33 %: scenario"
def draw(img, d, t, line, note=NOTE):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)
def view(img, t, line, zoom, focus=(540, 860), note=NOTE):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))

def sc_hook(img, d, t): view(img, t, "WHEN DOES IT BREAK?", 1.0 + .06 * clamp(t / T_PULL))
def sc_setup(img, d, t): view(img, t, "1 DOT = 1 IN 100", 1.04 - .04 * prog(t, "setup"))
def sc_history(img, d, t): view(img, t, "GERMANY 1932: 24%" if t >= CASES[1][2] else "NORMAL: ~5%", 1.0 + .04 * prog(t, "history"))
def sc_reveal(img, d, t): view(img, t, "S. AFRICA: 1 IN 3" if t >= CASES[3][2] else "USA 1933: 1 IN 4", 1.04 - .02 * prog(t, "reveal"))
def sc_youth(img, d, t): view(img, t, "GREECE 2013: 58%", 1.02 + .04 * prog(t, "youth"))
def sc_why(img, d, t):                     # payoff: slow pull back to the whole picture, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    view(img, t, "50%? NO DATA." if t >= T_HALF else "HALF OF EVERYONE?", 1.07 - .07 * k, focus=(540, 860))

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "history": sc_history, "reveal": sc_reveal, "youth": sc_youth, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), *[(.1 + .2 * q, tick(.014), -.5 + .1 * q) for q in range(10)], (1.5, pop(.14), 0), (2.2, thud(.55), 0),
      (T_PULL, whoosh(.5, .04), 0), *[(tc, pop(.14), .3) for _, _, tc in CASES], (cue("history", "democracy") - .2, thud(.45), 0),
      (T_HALF, thud(.5), 0), (cue("why", "country") - .1, thud(.4), 0), (cue("why", "dot") - .1, pop(.16), 0)]
if __name__ == "__main__": EP.run(FX)

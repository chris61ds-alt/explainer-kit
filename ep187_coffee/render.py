"""NOT JUST YOU – No. 187 (STANDARD, 03.12.2026 – series "How long it lasts" #2: caffeine in you).
Caffeine half-life about 5 h on average (range 1.5–9.5 h; IOM 2001, NCBI NBK223808). Own math (schematic): cups at
8:00, 12:00, 16:00, 1 cup = 1 unit, absorbed over 45 min → at 23:00 0.72 cups still in you, at 8:00 next day 0.21.
ONE continuous object: a stacked "caffeine in you" chart – each cup is a brown hill that decays; the time axis zooms out
(8 AM … next 8 AM). Hook: a big mug, the coffee level sloshes and settles at a "?" line, clock "11 PM", ring."""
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
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "explain": .35, "reveal": .85, "compare": .4, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "explain", "reveal", "compare", "why", "end"]
EP = ThreadEpisode(TL, 187, "COFFEE IN YOU", order=ORDER, dark=True, label="MATH · AVG HALF-LIFE 5 H · SCHEMATIC",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("Institute of Medicine (2001), Caffeine,", "ch. 2 Pharmacology (NCBI NBK223808)"),
                   music=dict(bpm=80, root=2, prog="major", audio="doku"),
                   cover=dict(words=["3 COFFEES.", "HOW MUCH IS LEFT", "AT BEDTIME?"], bait=["ALMOST ¾ OF A CUP."], kicker="Average half-life: 5 hours."))
light_look(EP, ORDER, reveal=())

HL = 5.0; CUPS = [0.0, 4.0, 8.0]                     # hours after 8:00
BROWN = [(96, 60, 34), (140, 92, 54), (186, 136, 88)]
def cup(h): return 0.0 if h <= 0 else min(h / .75, 1.0) * 0.5 ** (h / HL)
def layers(tau): return [cup(tau - c) for c in CUPS]
def total(tau): return sum(layers(tau))

PX0, PX1, BASE, UNIT = 150, 950, 1130, 300           # plot area; 1 cup = 300 px high
T_PULL = S("setup") - .15
KEYS = [(T_PULL, 0.0), (cue("explain", "Eight") - .1, 0.6), (cue("explain", "noon") - .1, 4.6),
        (cue("explain", "four") - .1, 8.6), (cue("reveal", "eleven") - .05, 15.0), (S("why") - .1, 15.0), (cue("why", "eight") - .05, 24.0), (TL.total, 25.0)]
T_BED = KEYS[4][0]; T_MORN = KEYS[6][0]
def tau(t):
    if t <= KEYS[0][0]: return 0.0
    for (t0, a), (t1, b) in zip(KEYS, KEYS[1:]):
        if t < t1: return a + (b - a) * ease_io(clamp((t - t0) / max(.01, t1 - t0)))
    return KEYS[-1][1]
def span(t): return min(25.5, max(4.5, tau(t) * 1.15))
def xh(t, h): return PX0 + (PX1 - PX0) * h / span(t)
def clock(h):
    hh = int(round(8 + h)) % 24
    return "NOON" if hh == 12 else ("MIDNIGHT" if hh == 0 else f"{(hh - 1) % 12 + 1} {'AM' if hh < 12 else 'PM'}")

def mug(d, cx, cy, s, level, t):
    """a big mug, coffee at `level` (0..1) with a slosh"""
    w, h = 300 * s, 340 * s
    d.rounded_rectangle([cx - w / 2 + 12 * s, cy - h / 2 + 16 * s, cx + w / 2 + 12 * s, cy + h / 2 + 16 * s], radius=int(40 * s), fill=(206, 206, 200))
    d.ellipse([cx + w / 2 - 40 * s, cy - 90 * s, cx + w / 2 + 110 * s, cy + 80 * s], outline=INK, width=max(2, int(26 * s)))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=int(40 * s), fill=(250, 248, 242), outline=INK, width=max(2, int(12 * s)))
    top = cy + h / 2 - 16 * s - (h - 40 * s) * level
    pts = [(cx - w / 2 + 12 * s, cy + h / 2 - 14 * s)]
    for k in range(21):
        x = cx - w / 2 + 12 * s + (w - 24 * s) * k / 20
        pts.append((x, top + 9 * s * math.sin(k / 3 + t * 9) * clamp(1.4 - t / 1.6)))
    pts.append((cx + w / 2 - 12 * s, cy + h / 2 - 14 * s))
    d.polygon(pts, fill=BROWN[1])

def objects(L, d, t):
    if t < T_PULL + .5:                                              # hook: the big mug
        m = ease_io(clamp((t - T_PULL) / .5)); s = 1.0 - .85 * m
        k0 = ease(clamp(t / .35)); cy = 860 + (1 - k0) * 220
        cx = 540 + (PX0 - 540) * m; cy = cy + (BASE - 80 - cy) * m
        fill = .32 * sum(ease(clamp((t - t0 - .25) / .25)) for t0 in (-.2, .15, .5))     # three cups pour in
        lvl = fill - .5 * ease_io(clamp((t - 1.2) / 1.4))           # then it drains while the clock runs to 11 PM
        mug(d, cx, cy, s, max(.05, lvl), t)
        if m < .2:
            for j, (t0, lab) in enumerate(((-.2, "8 AM"), (.15, "NOON"), (.5, "4 PM"))):   # small cups dropping in
                kk = clamp((t - t0) / .35)
                if 0 < kk < 1:
                    yy = 560 + 260 * ease(kk); xx = cx - 120 + 120 * j
                    d.ellipse([xx + 40, yy - 34, xx + 96, yy + 30], outline=INK, width=12); d.rounded_rectangle([xx - 64, yy - 56, xx + 64, yy + 56], radius=14, fill=(250, 248, 242), outline=INK, width=8); d.rectangle([xx - 54, yy - 40, xx + 54, yy + 46], fill=BROWN[j])
                    for q in range(3): d.arc([xx - 40 + 28 * q, yy - 120, xx - 16 + 28 * q, yy - 70], 200, 340, fill=MID, width=5)
            hh = (8 if t < .15 else 12 if t < .5 else 16) + 7 * ease_io(clamp((t - 1.2) / 1.4))
            d.text((cx, cy - 315), clock(hh - 8), font=F(BLK, 64), fill=SIG if hh >= 22.95 else INK, anchor="mm")
            if t >= 1.0:
                ly = cy + 170 - (340 - 40) * (fill - .5) - 16; ps = 1 + .12 * math.sin((t - 2.6) * 8)
                d.line([cx - 210, ly, cx - 160, ly], fill=SIG, width=6)
                d.text((cx - 235, ly), "?", font=F(BLK, int(80 * ps)), fill=SIG, anchor="rm")
        if t < T_PULL: return
    tu = tau(t)
    # axis + clock ticks
    d.line([PX0, BASE, PX1 + 30, BASE], fill=INK, width=3)
    d.line([PX0, BASE, PX0, BASE - 2.0 * UNIT], fill=(210, 210, 204), width=2)
    for c in (1, ): d.line([PX0, BASE - c * UNIT, PX1 + 30, BASE - c * UNIT], fill=(222, 222, 216), width=2)
    d.text((PX0 - 14, BASE - UNIT), "1 CUP", font=F(MONO, 24), fill=MID, anchor="rm")
    step = 2 if span(t) < 9 else 4
    lastx = -999
    for h in range(0, 25, step):
        x = xh(t, h)
        if x > PX1 + 20 or x - lastx < 110: continue
        d.line([x, BASE - 6, x, BASE + 6], fill=INK, width=3)
        d.text((x, BASE + 30), clock(h), font=F(MONO, 24), fill=MID, anchor="mm"); lastx = x
    # stacked hills
    if tu > 0:
        n = 90; hs = [tu * i / n for i in range(n + 1)]
        below = [0.0] * (n + 1)
        for j in range(3):
            vals = [cup(h - CUPS[j]) for h in hs]
            if max(vals) <= 0: continue
            top = [(xh(t, h), BASE - (below[i] + vals[i]) * UNIT) for i, h in enumerate(hs)]
            bot = [(xh(t, h), BASE - below[i] * UNIT) for i, h in enumerate(hs)][::-1]
            d.polygon(top + bot, fill=BROWN[j])
            below = [below[i] + vals[i] for i in range(n + 1)]
        for j, c in enumerate(CUPS):                                    # small cup marker above each hill
            if tu >= c:
                x = xh(t, c + .75); y = BASE - total(c + .75) * UNIT - 40
                d.text((x, y), f"CUP {j + 1}", font=F(MONO, 22), fill=BROWN[0], anchor="mm")
        x = xh(t, tu); y = BASE - total(tu) * UNIT                      # now cursor
        d.line([x, BASE, x, 560], fill=SIG, width=4); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=SIG)
        d.text((x, 540), clock(tu) if tu < 24.5 else "8 AM", font=F(BLK, 34), fill=SIG, anchor="mm")
    for hb, lab, tb in ((15.0, "BED", T_BED), (24.0, "MORNING", T_MORN)):   # dashed markers once reached
        if t >= tb - .05:
            x = xh(t, hb)
            for yy in range(600, BASE, 26): d.line([x, yy, x, yy + 12], fill=INK, width=3)
            d.text((x - 12, 610), lab, font=F(MONO, 26), fill=INK, anchor="rm")

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (10, 12))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * .2
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def ring(d, x, y, rx, ry, t, t0, t1, w=10):
    if not (t0 <= t < t1): return
    k = ease(clamp((t - t0) / .6)); m = max(2, int(60 * k))
    pts = [(x + rx * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1)), y + ry * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1))) for j in range(m)]
    d.line(pts, fill=(232, 67, 42), width=w, joint="curve")

def labels(d, t):
    ring(d, 540, 860, 230, 250, t, .5, T_PULL, w=14)                   # hook: ring around the mug
    if T_BED <= t < S("why") - .1:
        x = xh(t, 15.0); y = BASE - total(15.0) * UNIT
        ring(d, x, y, 50, 50, t, T_BED, S("why") - .1)
        stamp_box(d, (x - 170, y - 140), "≈ 0.7 CUP", t, T_BED + .15, size=56, ang=-8)
    if t >= T_MORN:
        x = xh(t, 24.0); y = BASE - total(24.0) * UNIT
        ring(d, x, y, 44, 44, t, T_MORN, TL.total + 1, w=8)

def head(d, t, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if t < T_PULL: return
    d.text((X0, 400), "CUPS STILL IN YOU", font=F(MONO, 34), fill=MID)
    d.text((X0 + 400, 386), f"{total(tau(t)):.2f}", font=F(BLK, 64), fill=SIG)

NOTE = "own math · avg half-life 5 h (1.5–9.5 h) · 1 cup = 1 unit · schematic"
def draw(img, d, t, line, note=NOTE):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)
def view(img, t, line, zoom, focus=(540, 860), note=NOTE):
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))

def sc_hook(img, d, t): view(img, t, "CAFFEINE AT 11 PM?", 1.0 + .06 * clamp(t / T_PULL))
def sc_setup(img, d, t):
    view(img, t, "HALF GONE EVERY 5 H", 1.0 + .03 * prog(t, "setup"), note="IOM 2001 · NCBI NBK223808")
    paper_card(img, t, cue("setup", "researchers") - .2, E("setup") + .1, "INSTITUTE OF MEDICINE · 2001",
               "Pharmacology of Caffeine", "Pharmacology", (cue("setup", "half") - .1, cue("setup", "five") + .2),
               foot="MEAN HALF-LIFE ≈ 5 H · RANGE 1.5–9.5 H", y=520)
def sc_explain(img, d, t): view(img, t, "1 HILL = 1 CUP", 1.03 - .03 * prog(t, "explain"))
def sc_reveal(img, d, t): view(img, t, "11 PM: ≈ 0.7 CUP", 1.0 + .05 * prog(t, "reveal"), focus=(600, 900))
def sc_compare(img, d, t): view(img, t, "≈ A FRESH CUP IN BED", 1.05 + .03 * prog(t, "compare"), focus=(600, 900))
def sc_why(img, d, t):                     # payoff: camera pulls back to the whole day, linear to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    line = "8 AM: STILL 0.2" if t >= T_MORN else "NEXT MORNING?"
    view(img, t, line, 1.05 - .05 * k, focus=(600 - 60 * k, 900 - 40 * k))

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "explain": sc_explain, "reveal": sc_reveal, "compare": sc_compare, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), (.05, pop(.16), -.3), (.4, pop(.16), 0), (.75, pop(.16), .3), *[(1.2 + j * .2, tick(.012), .2) for j in range(7)], (2.6, pop(.14), -.2), (T_PULL, whoosh(.6, .04), 0),
      (KEYS[1][0], pop(.14), -.3), (KEYS[2][0], pop(.14), 0), (KEYS[3][0], pop(.14), .3), (T_BED, thud(.45), 0), (T_BED + .15, thud(.35), 0),
      (T_MORN, pop(.16), .2)]
if __name__ == "__main__": EP.run(FX)

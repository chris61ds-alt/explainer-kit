"""NOT JUST YOU – No. 192 v2 (STANDARD, 06.12.2026 – style G: real 3D via three.js). Series: "Where it really comes from".
Story told BACKWARDS ("rewind"): your phone probably flew in from China (Counterpoint: China largest smartphone base; Flexport:
iPhones go by air) → the chip: ~9 in 10 of the most advanced made in Taiwan (industry estimates) → the machine that prints it:
only one Dutch company (ASML), one system = 3 cargo jets (ASML) → the cobalt: 73 % mined in Congo (USGS MCS 2026), trucked ~2,000 km
to Dar es Salaam, then shipped (AFP, Fastmarkets) → payoff: one island, one company, one country; cut one thread, phones could stall.
Picture band = frames from three/index.html (three.js, NASA Blue Marble / Black Marble, PD), rendered by three/shoot.py all.
Each transport mode looks different: air = high glowing arc with a plane, road = line on the ground with a truck, sea = dotted
wake with a ship. Whole episode dark (STYLE night3d): 3D frames are pre-inverted in lightness, the dark pipeline flips them back.
v1 (python orthographic globe, fact list) is kept in _v1/."""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
from tips import *
from fx2 import camera
from stand import stamp_box
import cute; cute.LOUD = -14
from cute import ease_io, clamp, ease
from cues import TL, S, E, cue, C
STYLE = "night3d"                       # style mix (REGELN 04.12.): dark by design
ORDER = ["hook", "chip", "machine", "cobalt", "why", "end"]
EP = ThreadEpisode(TL, 192, "YOUR PHONE", order=ORDER, dark=True, label="DATA · USGS · ASML · INDUSTRY EST. · 2025",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("USGS MCS 2026 · ASML · Counterpoint ·", "Flexport · Fastmarkets · NASA imagery"),
                   music=dict(bpm=92, root=3, prog="minor", audio="doku"),
                   cover=dict(words=["YOUR PHONE", "FLEW IN", "FROM CHINA?"], bait=["THAT WAS THE LAST STOP."], kicker="Where it really comes from"))

BY0, BY1 = 470, 1180                    # picture band (three.js frames are 1080 x 710)
FPS = 30
_cache = {}
def frame3d(t):
    i = int(round(t * FPS)); p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
    while not os.path.exists(p) and i > 0: i -= 1; p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
    if i in _cache: return _cache[i]
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.int16).copy()
    if C["S_CHIP"] <= t < C["S_CHIP"] + .8:                         # rewind glitch: slices jump, scanlines
        rng = random.Random(i)
        for _ in range(7):
            y0 = rng.randrange(0, 700); h = rng.randrange(8, 60)
            a[y0:y0 + h] = np.roll(a[y0:y0 + h], rng.randrange(-90, 90), axis=1)
        a[::4] = (a[::4] * .55).astype(np.int16)
    a = a + 255 - a.max(-1, keepdims=True) - a.min(-1, keepdims=True)   # pre-invert lightness (dark pipeline flips back)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    _cache.clear(); _cache[i] = im; return im

def steps(t):
    return 0 if t < C["S_CHIP"] else 1 if t < C["S_MACH"] else 2 if t < C["S_COB"] else 3

def head(d, t, line, counter=True):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if counter:
        d.text((X0, 400), "STEPS BACK", font=F(MONO, 34), fill=MID)
        d.text((X0 + 250, 386), f"{steps(t)}", font=F(BLK, 64), fill=SIG)

def big(d, txt, t, t0, col=None, y=BY0 + 105, size=150):
    if t < t0: return
    k = ease(clamp((t - t0) / .35)); s = int(size * (1.25 - .25 * k))
    d.text((540, y), txt, font=F(BLK, s), fill=col or SIG, anchor="mm")

def mode(d, t, t0, txt, t1=99):
    """pill at the bottom of the picture: how this leg travels"""
    if not (t0 <= t < t1): return
    k = ease(clamp((t - t0) / .25)); f = F(MONO, 38); w = d.textlength(txt, font=f) + 60
    x0, y0 = X0, BY1 - 110 + int(30 * (1 - k))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 64], radius=32, fill=BG, outline=INK, width=3)
    d.text((x0 + 30, y0 + 32), txt, font=f, fill=INK, anchor="lm")

def rewind_sign(d, t):
    t0 = C["S_CHIP"]
    if not (t0 <= t < t0 + .8) or (t - t0) % .3 >= .2: return
    cx, cy = 540, BY0 + 330
    for dx in (-35, 35):
        d.polygon([(cx + dx - 35, cy), (cx + dx + 35, cy - 50), (cx + dx + 35, cy + 50)], fill=INK)
    d.text((cx, cy + 110), "REWIND", font=F(BLK, 72), fill=INK, anchor="mm")

def view(img, t, line, note, overlay=None, zoom=1.0, stamps=(), counter=True):
    gim = frame3d(t)
    def draw(L, dL):
        L.paste(gim, (0, BY0))
        if overlay: overlay(dL)
        for (txt, pos, t0, size) in stamps:
            if t >= t0: stamp_box(dL, pos, txt, t, t0, size=size, ang=-7)
        fig(dL, note)
    camera(img, draw, zoom=zoom, focus=(540, 830))
    head(ImageDraw.Draw(img), t, line, counter)

def sc_hook(img, d, t):
    view(img, t, "YOUR PHONE.", "Counterpoint: China = largest phone maker · Flexport: flown, not shipped",
         overlay=lambda dL: mode(dL, t, C["FLEW"] + .2, "BY AIR"),
         stamps=[("LAST STOP", (760, 1000), C["LAST"] - .05, 66)])
def sc_chip(img, d, t):
    view(img, t, "THE CHIP: TAIWAN" if t >= C["S_CHIP"] + .9 else "REWIND.", "industry estimates · most advanced chips (5 nm and below)",
         overlay=lambda dL: (rewind_sign(dL, t), big(dL, "9 IN 10", t, max(cue("chip", "Nine") - .1, C["S_CHIP"] + .85))))
def sc_machine(img, d, t):
    view(img, t, "THE MACHINE: NL", "ASML: sole EUV maker · 1 system = 3 cargo jets, 20 trucks",
         overlay=lambda dL: (big(dL, "1 COMPANY", t, C["DUTCH"] - .1, size=120), big(dL, "3 CARGO JETS", t, C["JETS"] - .1, col=INK, y=BY0 + 225, size=84),
                             mode(dL, t, C["DUTCH"] + .2, "BY AIR")))
def sc_cobalt(img, d, t):
    view(img, t, "THE COBALT: CONGO", "USGS MCS 2026 · AFP, Fastmarkets · route schematic",
         overlay=lambda dL: (big(dL, "73%", t, cue("cobalt", "Three") - .1),
                             mode(dL, t, C["TRUCK"] - .1, "BY ROAD · 2,000 KM", C["SHIP"] - .1), mode(dL, t, C["SHIP"] - .1, "BY SEA")))
def sc_why(img, d, t):
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    st = [("1 ISLAND", (790, 760), C["ISLAND"] - .05, 58), ("1 COMPANY", (300, 690), C["COMPANY"] - .05, 58),
          ("1 COUNTRY", (300, 1060), C["COUNTRY"] - .05, 58)]
    line = "PULL ONE THREAD" if t < C["CUT"] - .1 else ("PHONES STALL" if t >= C["STALL"] - .6 else "CUT.")
    view(img, t, line, "schematic routes · single points of failure", stamps=st, zoom=1.0 + .05 * k, counter=False)

EP.cuts = {"chip": "stay", "machine": "stay", "cobalt": "stay", "why": "stay"}
EP.scenes = {"hook": sc_hook, "chip": sc_chip, "machine": sc_machine, "cobalt": sc_cobalt, "why": sc_why}
FX = [(0.02, whoosh(.4, .05), 0), (C["FLEW"] - .2, whoosh(.6, .05), -.2), (C["LAST"] - .05, thud(.55), 0),
      (C["S_CHIP"], whoosh(.8, .06), .3), *[(C["S_CHIP"] + .05 + .2 * j, tick(.04), 0) for j in range(4)],
      (max(cue("chip", "Nine") - .1, C["S_CHIP"] + .85), thud(.5), 0), (C["DUTCH"] - .1, thud(.5), 0),
      *[(C["DUTCH"] + .2 + .35 * j, whoosh(.5, .03), -.3 + .3 * j) for j in range(3)],
      (cue("cobalt", "Three") - .1, thud(.5), 0), (C["TRUCK"] - .1, whoosh(.5, .03), 0), (C["SHIP"] - .1, whoosh(.7, .04), 0),
      (C["ISLAND"] - .05, thud(.5), .3), (C["COMPANY"] - .05, thud(.5), -.3), (C["COUNTRY"] - .05, thud(.55), 0),
      (C["CUT"] + .1, pop(.45), 0)]
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 193 (STANDARD, 06.12.2026 – style G: real 3D via three.js). Series: "Where it really comes from" #2.
Dig anywhere, refine in China: Chile's copper (about two thirds of its concentrate exports go to China, Cochilco 2026),
Australia's lithium rock (close to 94 % to China, H1 2025, Argus/ABS), Congo's cobalt (trucked to the coast, shipped to China,
AFP/Fastmarkets) – and China, which digs little copper or cobalt, is the top refiner for 19 of 20 strategic minerals (IEA GCMO 2026).
Picture band = frames from three/index.html (three.js, NASA Blue Marble / Black Marble, PD), rendered by three/shoot.py all.
Hook: the globe spins, mines pop up on three continents, on "Watch where they sail" every convoy casts off – destination unknown.
All routes converge on one glowing hub; on "cooks" refined metal flows out to the world (schematic).
Whole episode dark (STYLE night3d): 3D frames are pre-inverted in lightness, the dark pipeline flips them back."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
from tips import *
from fx2 import camera
from stand import stamp_box
import cute; cute.LOUD = -14
from cute import clamp, ease
from cues import TL, S, E, cue, C
STYLE = "night3d"                       # style mix (REGELN 04.12.): dark by design
ORDER = ["hook", "copper", "lithium", "cobalt", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 193, "THE METALS", order=ORDER, dark=True, label="DATA · IEA 2026 · COCHILCO · ABS · 2025",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("IEA GCMO 2026 · Cochilco · Argus/ABS ·", "USGS · AFP · NASA imagery"),
                   music=dict(bpm=92, root=5, prog="minor", audio="doku"),
                   cover=dict(words=["DUG UP EVERYWHERE.", "BUT WHERE", "DOES IT SAIL?"], bait=["19 OF 20."], kicker="Where it really comes from"))

BY0, BY1 = 470, 1180
FPS = 30
_cache = {}
def frame3d(t):
    i = int(round(t * FPS)); p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
    while not os.path.exists(p) and i > 0: i -= 1; p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
    if i in _cache: return _cache[i]
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
    a = a + 255 - a.max(-1, keepdims=True) - a.min(-1, keepdims=True)   # pre-invert lightness (dark pipeline flips back)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    _cache.clear(); _cache[i] = im; return im

def head(d, line):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)

def big(d, txt, t, t0, col=None, y=BY0 + 105, size=150):
    if t < t0: return
    k = ease(clamp((t - t0) / .35)); s = int(size * (1.25 - .25 * k))
    d.text((540, y), txt, font=F(BLK, s), fill=col or SIG, anchor="mm")

def pill(d, t, t0, txt, t1=99):
    if not (t0 <= t < t1): return
    k = ease(clamp((t - t0) / .25)); f = F(MONO, 38); w = d.textlength(txt, font=f) + 60
    x0, y0 = X0, BY1 - 110 + int(30 * (1 - k))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 64], radius=32, fill=BG, outline=INK, width=3)
    d.text((x0 + 30, y0 + 32), txt, font=f, fill=INK, anchor="lm")

def dots20(d, t, t0):
    """19 of 20: twenty dots, nineteen filled one by one"""
    if t < t0: return
    x0, y = 120, BY1 - 150; step = 44
    for i in range(20):
        x = x0 + i * step
        on = i < 19 and t >= t0 + .04 * i
        if on: d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=SIG)
        else: d.ellipse([x - 16, y - 16, x + 16, y + 16], outline=INK, width=4)

def view(img, t, line, note, overlay=None, zoom=1.0, stamps=()):
    gim = frame3d(t)
    def draw(L, dL):
        L.paste(gim, (0, BY0))
        if overlay: overlay(dL)
        for (txt, pos, t0, size) in stamps:
            if t >= t0: stamp_box(dL, pos, txt, t, t0, size=size, ang=-7)
        fig(dL, note)
    camera(img, draw, zoom=zoom, focus=(540, 830))
    head(ImageDraw.Draw(img), line)

NOTE = "routes and ships schematic"
def hook_words(dL, t):
    seq = [("COPPER", "IN YOUR CHARGING CABLE", 0.0, .75), ("COBALT", "IN YOUR PHONE BATTERY", .75, 1.75), ("LITHIUM", "IN YOUR CAR BATTERY", 1.75, C["WORLD"] - .05)]
    for w, sub, a, b in seq:
        if a <= t < b:
            k = ease(clamp((t - a) / .2)); s = int(150 * (1.2 - .2 * k))
            dL.text((540, BY0 + 100), w, font=F(BLK, s), fill=SIG, anchor="mm")
            dL.text((540, BY0 + 195), sub, font=F(BLK, 46), fill=INK, anchor="mm")
    if t >= C["WORLD"] - .05:
        k = ease(clamp((t - C["WORLD"] + .05) / .3)); s = int(220 * (1.3 - .3 * k))
        dL.text((540, BY0 + 130), "?", font=F(BLK, s), fill=SIG, anchor="mm")
def sc_hook(img, d, t):
    line = "DUG UP HERE." if t < C["WORLD"] - .05 else "WHERE TO?"
    view(img, t, line, NOTE, overlay=lambda dL: (hook_words(dL, t), pill(dL, t, C["WORLD"] + .1, "BY SEA")))
def sc_copper(img, d, t):
    view(img, t, "COPPER: CHILE", "Cochilco 2026 · share of concentrate exports",
         overlay=lambda dL: (big(dL, "2/3 TO CHINA", t, C["THIRDS"] - .1, size=120), pill(dL, t, C["PACIFIC"] - .3, "ACROSS THE PACIFIC")))
def sc_lithium(img, d, t):
    view(img, t, "LITHIUM: AUSTRALIA", "Argus / ABS · spodumene exports, H1 2025",
         overlay=lambda dL: big(dL, "94%", t, C["NINETY"] - .1))
def sc_cobalt(img, d, t):
    view(img, t, "COBALT: CONGO", "AFP, Fastmarkets · route schematic",
         overlay=lambda dL: (pill(dL, t, C["TRUCKED"] - .1, "BY ROAD · TO THE COAST", C["SHIPPED"] - .1), pill(dL, t, C["SHIPPED"] - .1, "BY SEA · TO CHINA")))
def sc_reveal(img, d, t):
    view(img, t, "CHINA REFINES" if t >= C["YET"] - .2 else "CHINA DIGS LITTLE", "IEA GCMO 2026 · top refiner, 19 of 20 strategic minerals",
         overlay=lambda dL: (big(dL, "19 OF 20", t, C["NINETEEN"] - .1), dots20(dL, t, C["NINETEEN"])))
def sc_why(img, d, t):
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    st = [("THE WORLD DIGS", (330, 700), C["DIGS"] - .1, 54), ("ONE COUNTRY COOKS", (650, 1080), C["COOKS"] - .1, 54)]
    view(img, t, "DIG. SHIP. REFINE.", "schematic flows · IEA GCMO 2026", stamps=st, zoom=1.0 + .05 * k)

EP.cuts = {k: "stay" for k in ORDER[1:-1]}
EP.scenes = {"hook": sc_hook, "copper": sc_copper, "lithium": sc_lithium, "cobalt": sc_cobalt, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), (.05, thud(.45), 0), (.75, thud(.45), -.3), (1.75, thud(.45), .3),
      (C["WORLD"] - .05, whoosh(.8, .06), 0), (C["THIRDS"] - .1, thud(.5), 0), (C["NINETY"] - .1, thud(.5), 0),
      (C["TRUCKED"] - .1, whoosh(.5, .03), 0), (C["SHIPPED"] - .1, whoosh(.6, .04), 0),
      (C["NINETEEN"] - .1, thud(.6), 0), *[(C["NINETEEN"] + .04 * i, tick(.02), 0) for i in range(0, 19, 3)],
      (C["DIGS"] - .1, thud(.45), -.3), (C["COOKS"] - .1, thud(.55), .3)]
if __name__ == "__main__": EP.run(FX)

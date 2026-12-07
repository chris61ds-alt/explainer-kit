"""NOT JUST YOU – No. 194 (STANDARD, 07.12.2026 – style G: real 3D via three.js). Series: "Where it really comes from" #3.
A world tour in a jar of hazelnut spread (no brand shown): hazelnuts – almost two in three from Turkey's Black Sea coast
(FreshPlaza 2025), cocoa – about half from Ivory Coast and Ghana (49 %, 2024/25, ICCO via Kakaoplattform), palm oil – four in five
from Indonesia and Malaysia (82.7 %, 2023, UNCTAD). Payoff: in April 2025 frost hit that one coast; the 2025/26 crop fell 36 %
(INC). One coast, one frost, every jar felt it.
Picture band = frames from three/index.html (three.js, NASA Blue Marble / Black Marble, PD), rendered by three/shoot.py all.
A flat jar (python overlay) is the one bold element: big and empty in the hook, then it sits in the corner and fills layer by
layer as each ship arrives; on "fell" the hazelnut layer shrinks by 36 %.
Whole episode dark (STYLE night3d): 3D frames are pre-inverted in lightness; overlay colours are pre-inverted with inv()."""
import os, sys, math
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
ORDER = ["hook", "nuts", "cocoa", "palm", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 194, "ONE JAR", order=ORDER, dark=True, label="DATA · INC · ICCO · UNCTAD · 2023-2025",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("INC · FreshPlaza · ICCO · UNCTAD ·", "Tridge/EastFruit · NASA imagery"),
                   music=dict(bpm=92, root=0, prog="minor", audio="doku"),
                   cover=dict(words=["YOUR JAR OF", "HAZELNUT SPREAD", "CROSSED THE WORLD"], bait=["ONE FROST HIT IT."], kicker="Where it really comes from"))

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
def inv(c): return tuple(v + 255 - max(c) - min(c) for v in c)

HZC, CCC, POC = (201, 138, 75), (110, 64, 38), (242, 182, 50)     # true colours: hazelnut, cocoa, palm oil
SHARE = (.38, .22, .25)                                               # schematic layer heights

def pours(): return (cue("hook", "hazelnut") - .05, C["CROSSED"] - .1, C["WORLD"] - .1)

def levels(t):
    """the hook fills the jar (one pour per ingredient); later beats only highlight their layer"""
    P0 = pours()
    hz, cc, po = (ease(clamp((t - p) / (C["FILL"] + .3 - p))) for p in P0)
    cut = 1 - .36 * ease(clamp((t - C["FELL"]) / .8))
    return hz * cut, cc, po

FOCUS = (("nuts", 0), ("cocoa", 1), ("palm", 2))
def focus_layer(t):
    for beat, i in FOCUS:
        if S(beat) <= t < E(beat) + .3: return i
    if C["FROST"] - .2 <= t < S("why"): return 0
    return None

def jar(d, t):
    # drop in from above (frame 0), big in the centre while it fills, then into the corner
    k = ease(clamp((t - C["FILL"] - .5) / .7))
    drop = 1 - ease(clamp(t / .35)); bounce = 18 * math.sin(clamp(t / .6) * math.pi) * (1 - clamp(t / .6))
    cx, cy, s = 540 + (880 - 540) * k, 830 + (1010 - 830) * k - 500 * drop + bounce, 1.0 + (.42 - 1.0) * k
    w, h = 300 * s, 360 * s; x0, y0 = cx - w / 2, cy - h / 2 + 30 * s
    lv = levels(t); ih = h - 24 * s; yb = y0 + h - 12 * s; fl = focus_layer(t); boxes = []
    for i, (frac, share, col) in enumerate(zip(lv, SHARE, (HZC, CCC, POC))):
        lh = ih * share * frac
        if lh > 1:
            d.rectangle([x0 + 12 * s, yb - lh, x0 + w - 12 * s, yb], fill=inv(col)); boxes.append((i, yb - lh, yb))
        yb -= lh
    for i, ya, yb2 in boxes:                                   # highlight the layer this beat talks about
        if i == fl and (t * 3) % 1 < .7:
            red = C["FELL"] <= t < S("why")
            d.rectangle([x0 + 6 * s, ya, x0 + w - 6 * s, yb2], outline=SIG if red else INK, width=max(3, int(10 * s)))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=int(40 * s), outline=INK, width=max(3, int(9 * s)))
    d.rounded_rectangle([x0 - 8 * s, y0 - 60 * s, x0 + w + 8 * s, y0 - 4 * s], radius=int(14 * s), fill=INK)
    if t < C["WATCH"]:
        d.text((cx, cy + 20), "?", font=F(BLK, int(200 * s)), fill=SIG, anchor="mm")
    # three pours on "Watch the jar fill": from the left, the top and the right
    for j, (col, sx, sy) in enumerate(((HZC, x0 - 260, y0 - 260), (CCC, cx, y0 - 330), (POC, x0 + w + 260, y0 - 260))):
        a0 = pours()[j]
        if a0 - .05 <= t < C["FILL"] + .3:
            p = ease(clamp((t - a0 + .05) / .25)); ex, ey = cx + (j - 1) * 50 * s, y0 + 40 * s
            d.line([sx, sy, sx + (ex - sx) * p, sy + (ey - sy) * p], fill=inv(col), width=max(6, int(26 * s)))
def head(d, line): d.text((X0, 300), line, font=F(BLK, 84), fill=INK)

def big(d, txt, t, t0, col=None, y=BY0 + 105, size=150):
    if t < t0: return
    k = ease(clamp((t - t0) / .35)); s = int(size * (1.25 - .25 * k))
    d.text((540, y), txt, font=F(BLK, s), fill=col or SIG, anchor="mm")

def view(img, t, line, note, overlay=None, zoom=1.0, stamps=(), show_jar=True):
    gim = frame3d(t)
    def draw(L, dL):
        L.paste(gim, (0, BY0))
        if overlay: overlay(dL)
        for (txt, pos, t0, size) in stamps:
            if t >= t0: stamp_box(dL, pos, txt, t, t0, size=size, ang=-7)
        if show_jar: jar(dL, t)
        fig(dL, note)
    camera(img, draw, zoom=zoom, focus=(540, 830))
    head(ImageDraw.Draw(img), line)

NOTE = "routes, ships and jar schematic · no brand"
def sc_hook(img, d, t):
    view(img, t, "ONE JAR." if t < C["WATCH"] - .1 else "WATCH IT FILL.", NOTE,
         overlay=lambda dL: [dL.text(((250, 540, 840)[j], BY0 + (210, 50, 210)[j]), w_, font=F(BLK, 56), fill=inv(c_), anchor="mm") for j, (w_, c_, a_) in enumerate((("HAZELNUTS", HZC, 0), ("COCOA", CCC, .35), ("PALM OIL", POC, .7))) if pours()[j] <= t < C["FILL"] + .6])
def sc_nuts(img, d, t):
    view(img, t, "HAZELNUTS: TURKEY", "FreshPlaza 2025 · Turkey's share of world supply",
         overlay=lambda dL: big(dL, "2 IN 3", t, C["TWO"] - .1))
def sc_cocoa(img, d, t):
    view(img, t, "COCOA: WEST AFRICA", "ICCO via Kakaoplattform · 2024/25",
         overlay=lambda dL: big(dL, "1 IN 2", t, C["HALF"] - .1))
def sc_palm(img, d, t):
    view(img, t, "PALM OIL: SE ASIA", "UNCTAD · share of output, 2023",
         overlay=lambda dL: big(dL, "4 IN 5", t, C["FOUR"] - .1))
def sc_reveal(img, d, t):
    view(img, t, "APRIL 2025: FROST" if t >= C["FROST"] - .2 else "THEN...", "INC · Turkish crop 2025/26 vs 2024/25",
         overlay=lambda dL: big(dL, "-36%", t, C["THIRD"] - .2))
def sc_why(img, d, t):
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    st = [("ONE COAST", (330, 690), C["ONE1"] - .05, 58), ("ONE FROST", (620, 870), C["FROST2"] - .05, 58),
          ("EVERY JAR", (330, 1050), C["EVERY"] - .05, 58)]
    view(img, t, "ONE COAST.", "Tridge/EastFruit · INC · prices peaked Oct 2025", stamps=st, zoom=1.0 + .05 * k)

EP.cuts = {k: "stay" for k in ORDER[1:-1]}
EP.scenes = {"hook": sc_hook, "nuts": sc_nuts, "cocoa": sc_cocoa, "palm": sc_palm, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.4, .05), 0), (.05, pop(.3), 0), (C["CROSSED"] - .3, whoosh(.8, .05), 0), (C["WATCH"], whoosh(.5, .04), .3),
      *[(pours()[j], pop(.35), -.4 + .4 * j) for j in range(3)], (.3, thud(.4), 0),
      (C["TWO"] - .1, thud(.5), 0), (C["HALF"] - .1, thud(.5), 0), (C["FOUR"] - .1, thud(.5), 0),
      (C["FROST"] - .2, whoosh(1.0, .05), 0), (C["THIRD"] - .2, thud(.6), 0),
      (C["ONE1"] - .05, thud(.5), -.3), (C["FROST2"] - .05, thud(.5), .3), (C["EVERY"] - .05, thud(.55), 0)]
if __name__ == "__main__": EP.run(FX)

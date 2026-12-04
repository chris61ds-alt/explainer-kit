"""NOT JUST YOU – No. 192 (STANDARD, 04.12.2026 – style G: real 3D globe, night look). Series: "Where it really comes from".
Your phone's supply chain: cobalt (Congo ~73 % of mined cobalt 2025, USGS MCS 2026), rare earth refining (top supplier China
85 % in 2025, IEA GCMO 2026), advanced chips (~9 in 10 made in Taiwan, industry estimates), EUV machines (one company, ASML,
Netherlands), lithium (Australia largest producer 2025, on screen only).
ONE continuous object: an orthographic 3D globe (globe.py, Natural Earth 110m, public domain). Frame 0: a phone floats over
Europe and comes apart; each part shoots a glowing arc to where it starts, a COUNTRIES counter ticks up. The camera flies
Congo → China → Taiwan; the Dutch machine arc lands on Taiwan; pull-back: three points turn red. Routes are schematic.
Whole episode dark (STYLE night3d): globe frames are pre-inverted in lightness, the dark pipeline flips them back."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
from tips import *
from fx2 import camera
from stand import stamp_box
import cute; cute.LOUD = -14
from cute import ease_io, clamp, ease
import globe as G
STYLE = "night3d"                       # style mix (REGELN 04.12.): dark by design
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .35, "metals": .45, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "metals", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 192, "YOUR PHONE", order=ORDER, dark=True, label="DATA · USGS · IEA · INDUSTRY EST. · 2025",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("USGS MCS 2026 · IEA 2026 ·", "EE Times Asia · CNBC"),
                   music=dict(bpm=92, root=3, prog="minor", audio="doku"),
                   cover=dict(words=["WHERE DOES", "YOUR PHONE", "REALLY COME FROM?"], bait=["ONE ISLAND. ONE COMPANY."], kicker="Where it really comes from"))

BY0, BY1 = 470, 1180                    # picture band
GW_, GH_ = 1080, BY1 - BY0
YOU = (10.5, 50.5)                      # Europe (schematic "you")
PLACES = {  # code: (lon, lat, label, true-domain rgb)
    "COD": (23.6, -2.9, "COBALT · CONGO", (255, 138, 40)),
    "CHN": (104.0, 34.0, "RARE EARTHS · CHINA", (255, 86, 70)),
    "TWN": (120.9, 23.7, "CHIPS · TAIWAN", (70, 200, 255)),
    "AUS": (134.0, -25.0, "LITHIUM · AUSTRALIA", (255, 214, 90)),
    "NLD": (5.3, 52.2, "CHIP MACHINES · NETHERLANDS", (190, 140, 255)),
}
RED = (255, 52, 40)
T_BRK = cue("hook", "apart") - .25                               # phone breaks on "apart"
LAUNCH = {"COD": .45, "CHN": cue("hook", "around") - .1, "TWN": cue("hook", "world") - .1, "AUS": T_BRK + .1}      # arcs from you to the origins (hook)
FLY = .7
T_NLD = cue("why", "machines") - .2                             # machine arc NL → Taiwan
T_RED = cue("why", "country") - .15

# camera keys on the globe: (t, lon0, lat0, R)
KEYS = [(0.0, 10.5, 50.5, 1500), (T_BRK, 18, 46, 860), (T_BRK + 1.4, 62, 18, 360),
        (S("metals") - .2, 66, 14, 360), (cue("metals", "cobalt") - .3, 28, 0, 560), (cue("metals", "Congo") + .1, 30, 2, 600),
        (cue("metals", "eighty") - .4, 100, 30, 560), (cue("metals", "China") + .5, 104, 31, 600),
        (S("reveal") - .1, 112, 26, 640), (cue("reveal", "Taiwan") - .3, 119, 24, 1000), (E("reveal") + .2, 119, 24, 1080),
        (T_NLD + .9, 62, 36, 520), (T_RED - .2, 60, 25, 380), (TL.total, 62, 22, 340)]
def gcam(t):
    if t <= KEYS[0][0]: return KEYS[0][1:]
    for a, b in zip(KEYS, KEYS[1:]):
        if t < b[0]:
            k = ease_io((t - a[0]) / max(1e-6, b[0] - a[0]))
            return tuple(a[i] + (b[i] - a[i]) * k for i in (1, 2, 3))
    return KEYS[-1][1:]

def FOCUS(t):
    if S("metals") - .2 <= t < cue("metals", "eighty") - .1: return "COD"
    if cue("metals", "eighty") - .1 <= t < S("reveal") - .1: return "CHN"
    if S("reveal") - .1 <= t < T_NLD: return "TWN"
    return None

def landed(code, t):
    if code == "NLD": return t >= T_NLD + 1.1
    return t >= LAUNCH[code] + FLY
def countries(t): return sum(landed(c, t) for c in PLACES)

def phone(base, t, cx, cy, R):
    """true-domain phone over Europe; it comes apart from t=.2 (parts fly outward and fade)"""
    d = ImageDraw.Draw(base)
    tb = t - T_BRK + .2
    if tb > 2.0: return
    s = (1.0 + .06 * math.sin(t * 9)) * max(.35, 1.0 - .45 * clamp(tb / 1.4)) * 1.15
    shake = 7 * math.sin(t * 70) * (clamp(1 - abs(tb - .2) / .15) + .35 * (tb < .2))
    w, h = 190 * s, 380 * s; x0, y0 = cx - w / 2 + shake, cy - h / 2
    k = ease(clamp((tb - .2) / .7))                                  # break-apart progress
    if k < .02:
        d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=34 * s, fill=(18, 20, 28), outline=(200, 210, 230), width=5)
        d.rounded_rectangle([x0 + 12 * s, y0 + 16 * s, x0 + w - 12 * s, y0 + h - 16 * s], radius=22 * s, fill=(40, 90, 170))
        fl = max([clamp(1 - (t - lt) / .25) for lt in LAUNCH.values() if t >= lt] + [0])
        if fl > 0: d.rounded_rectangle([x0 + 12 * s, y0 + 16 * s, x0 + w - 12 * s, y0 + h - 16 * s], radius=22 * s, fill=tuple(int(40 + (255 - 40) * fl * .7) for _ in range(1)) + (int(90 + 165 * fl * .7), int(170 + 85 * fl * .7)))
        d.text((cx + shake, cy - 50 * s), "MADE IN", font=F(BLK, int(40 * s)), fill=(255, 255, 255), anchor="mm")
        d.text((cx + shake, cy + 40 * s), "?", font=F(BLK, int(150 * s)), fill=(255, 210, 90), anchor="mm")
        return
    fade = 1 - clamp((tb - 1.3) / .6)
    def c(rgb): return tuple(int(v * fade) for v in rgb)
    parts = [  # (dx, dy direction, size, draw)
        ("glass", (-1.0, -.7)), ("battery", (.9, -.5)), ("chip", (1.0, .6)), ("magnet", (-.9, .7))]
    for name, (ux, uy) in parts:
        px, py = cx + ux * 260 * k + shake, cy + uy * 260 * k
        if name == "glass":
            d.rounded_rectangle([px - w / 2, py - h / 2, px + w / 2, py + h / 2], radius=30 * s, outline=c((200, 210, 230)), width=5)
        elif name == "battery":
            d.rounded_rectangle([px - 60, py - 90, px + 60, py + 90], radius=12, fill=c((40, 160, 90)), outline=c((230, 240, 230)), width=4)
            d.text((px, py), "Co · Li", font=F(BLK, 30), fill=c((255, 255, 255)), anchor="mm")
        elif name == "chip":
            d.rectangle([px - 50, py - 50, px + 50, py + 50], outline=c((120, 220, 255)), width=4)
            d.rectangle([px - 22, py - 22, px + 22, py + 22], fill=c((120, 220, 255)))
            for j in range(5):
                o = -40 + j * 20
                for (a, b, e, f) in [(px + o, py - 50, px + o, py - 66), (px + o, py + 50, px + o, py + 66), (px - 50, py + o, px - 66, py + o), (px + 50, py + o, px + 66, py + o)]:
                    d.line([a, b, e, f], fill=c((120, 220, 255)), width=4)
        else:
            d.arc([px - 50, py - 50, px + 50, py + 50], 0, 180, fill=c((255, 90, 80)), width=22)
            d.rectangle([px - 50, py - 22, px - 28, py], fill=c((255, 90, 80))); d.rectangle([px + 28, py - 22, px + 50, py], fill=c((255, 90, 80)))

def globe_frame(t):
    lon0, lat0, R = gcam(t)
    cx, cy = GW_ / 2, GH_ / 2 + 20
    lit = {}
    for code, (lo, la, lab, rgb) in PLACES.items():
        if landed(code, t): lit[code] = (.95 if FOCUS(t) in (None, code) else .3, rgb)
    if t >= T_RED:                                                   # the three single points of failure turn red
        k = clamp((t - T_RED) / .5)
        for code, tt in (("COD", 0), ("TWN", .9), ("NLD", 1.8)):
            if t >= T_RED + tt: lit[code] = (1.0, RED)
    base, proj = G.render((GW_, GH_), R, cx, cy, lon0, lat0, lit=lit, t=t)
    glow = Image.new("RGB", base.size); sharp = Image.new("RGB", base.size)
    for code, t0 in LAUNCH.items():
        lo, la, lab, rgb = PLACES[code]
        G.draw_arc(glow, sharp, proj, YOU, (lo, la), (t - t0) / FLY, RED if (t >= T_RED and code in ("COD", "TWN")) else rgb)
    lo, la, lab, rgb = PLACES["NLD"]
    G.draw_arc(glow, sharp, proj, (lo, la), PLACES["TWN"][:2], (t - T_NLD) / 1.1, RED if t >= T_RED + 1.8 else rgb, width=6)
    # landing pulses
    dg = ImageDraw.Draw(glow)
    for code in PLACES:
        lo, la, lab, rgb = PLACES[code]
        tl = (LAUNCH.get(code, T_NLD + .25 - FLY) + FLY) if code != "NLD" else T_NLD
        if t >= tl:
            x, y, v = proj(G.vec(lo, la))
            if v:
                p = (t - tl) % 1.6; r = 10 + 60 * p
                dg.ellipse([x - r, y - r, x + r, y + r], outline=tuple(int(c * (1 - p / 1.6)) for c in rgb), width=6)
    if FOCUS(t) == "TWN" or (t >= T_RED + .9):
        x, y, v = proj(G.vec(*PLACES["TWN"][:2]))
        if v:
            r = 46 + 6 * math.sin(t * 8)
            dg.ellipse([x - r, y - r, x + r, y + r], outline=PLACES["TWN"][3] if t < T_RED else RED, width=10)
            ImageDraw.Draw(sharp).ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=3)
    you = proj(G.vec(*YOU))
    phone(base, t, you[0], you[1], R)
    img = G.composite(base, glow, sharp)
    return G.pre_invert(img), proj

def labels(d, t, proj, show=(), big=None):
    for code in show:
        lo, la, lab, rgb = PLACES[code]
        x, y, v = proj(G.vec(lo, la))
        if v and 60 < x < 1020:
            dy = {"CHN": -80, "NLD": -80}.get(code, 36)
            d.text((min(max(x, 260), 820), y + BY0 + dy), lab, font=F(MONO, 30), fill=INK, anchor="ma")
    if big:
        txt, t0, col = big
        if t >= t0:
            k = ease(clamp((t - t0) / .35)); s = int(170 * (1.25 - .25 * k))
            d.text((540, BY0 + 150), txt, font=F(BLK, s), fill=col, anchor="mm")

def head(d, t, line, counter=True):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if counter:
        d.text((X0, 400), "COUNTRIES", font=F(MONO, 34), fill=MID)
        d.text((X0 + 230, 386), f"{countries(t)}", font=F(BLK, 64), fill=SIG)

NOTE = "schematic routes · 5 of many countries"
def view(img, t, line, show=(), big=None, note=NOTE, zoom=1.0, stamps=(), counter=True):
    gim, proj = globe_frame(t)
    def draw(L, dL):
        L.paste(gim, (0, BY0))
        labels(dL, t, proj, show, big)
        for (txt, pos, t0, size) in stamps:
            if t >= t0: stamp_box(dL, pos, txt, t, t0, size=size, ang=-7)
        fig(dL, note)
    camera(img, draw, zoom=zoom, focus=(540, 830))
    head(ImageDraw.Draw(img), t, line, counter)

def sc_hook(img, d, t):
    view(img, t, "YOUR PHONE.", show=[c for c in LAUNCH if landed(c, t)])
def sc_setup(img, d, t):
    view(img, t, "1 LINE = 1 PART", show=list(LAUNCH))
def sc_metals(img, d, t):
    if t < cue("metals", "eighty") - .1:
        view(img, t, "COBALT: CONGO", show=["COD"], big=("73%", cue("metals", "three") - .1, SIG), note="USGS MCS 2026 · share of mined cobalt, 2025 (est.)")
    else:
        view(img, t, "RARE EARTHS: CHINA", show=["CHN"], big=("85%", cue("metals", "eighty") - .1, SIG), note="IEA 2026 · share of rare earth refining, 2025")
def sc_reveal(img, d, t):
    view(img, t, "THE CHIP: TAIWAN", show=["TWN"], big=("9 IN 10", cue("reveal", "Nine") - .1, SIG),
         stamps=[("1 ISLAND", (760, 1040), cue("reveal", "Taiwan") - .05, 70)], note="industry estimates · most advanced chips (≤5 nm)".replace("≤", "<="))
def sc_why(img, d, t):
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    st = [("1 COUNTRY", (300, 900), T_RED, 58), ("1 ISLAND", (790, 760), T_RED + .9, 58), ("1 COMPANY", (520, 1090), T_RED + 1.8, 58)]
    line = "ONE DUTCH MAKER" if t < T_RED else ("IN YOUR POCKET" if t >= cue("why", "pocket") - .3 else "1 · 1 · 1")
    view(img, t, line, show=["NLD"] if t < T_RED else (), stamps=st, zoom=1.0 + .06 * k, note="ASML: sole EUV machine maker · routes schematic")

EP.cuts = {"setup": "stay", "metals": "stay", "reveal": "stay", "why": "stay"}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "metals": sc_metals, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.4, .05), 0), *[(.05 + .35 * j, tick(.03), 0) for j in range(int(T_BRK / .35))], (T_BRK, thud(.55), 0),
      *[(t0, whoosh(.35, .03), -.4 + .25 * j) for j, t0 in enumerate(LAUNCH.values())],
      *[(t0 + FLY, pop(.25), 0) for t0 in LAUNCH.values()],
      (cue("metals", "three") - .1, thud(.5), 0), (cue("metals", "eighty") - .1, thud(.5), 0),
      (cue("reveal", "Taiwan") - .3, whoosh(.6, .04), 0), (cue("reveal", "Nine") - .1, thud(.6), 0),
      (T_NLD, whoosh(.5, .04), .3), (T_NLD + 1.1, pop(.3), 0),
      (T_RED, thud(.5), -.3), (T_RED + .9, thud(.5), .3), (T_RED + 1.8, thud(.55), 0)]
if __name__ == "__main__": EP.run(FX)

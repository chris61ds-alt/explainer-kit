"""NOT JUST YOU – No. 203 (DOKULONG, 21.12.2026): "Where your curve bends" – city vs countryside: happiness, money, health.
Chris 21.12.2026: three topics in the No. 201 pattern. Story: you moved to the city for a better life – your happiness curve may have bent
the other way (cold: YOU walks the commute path from the village into a city of light, the ribbon above bends down) → BUT the city pays
more (stakes) → four curves → WHR 2020: city advantage shrinks/turns negative in rich countries → NW Europe: rural households more
satisfied with finances, housing costs → commute: 1 h each way ≈ +40 % pay to break even (Stutzer & Frey, key) → commuting paradox →
noise 1 in 4 vs 1 in 10 → life expectancy NW vs east → myth: lonely city? 89 vs 87 % → punchline: your curve bends with your hours.
Plant "curve". Landscape and curves schematic."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
from doku import *
from swiss import pop, tick, thud, whoosh, boom
import cute; cute.LOUD = -14; cute.CRF = 27              # particles are noisy: keeps the file under 95 MiB
from maps import MapInsert, CREDIT as MAPCREDIT
from board import insert_fx
from cues import TL, S, E, cue, C, ORDER, SHOTS

ANIM = "ANIMATION · SCHEMATIC · NOT JUST YOU"
FPS3 = 30


class AnimEpisode(DokuEpisode):
    """DokuEpisode whose 'pictures' are the frames of one three.js film (template: ep196_dreamads)."""
    _last = (None, None)
    def frame(self, t):
        i = max(0, int(round(t * FPS3))); p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
        while not os.path.exists(p) and i > 0: i -= 1; p = os.path.join(HERE, "three", "frames", f"{i:04d}.png")
        if self._last[0] == i: return self._last[1]
        im = Image.open(p).convert("RGB").resize((W, H), Image.BICUBIC); self._last = (i, im); return im
    def render_shot(self, s, k, t):
        if getattr(self, "_cover_t", None) is not None: t = self._cover_t
        im = self.frame(t)
        if s.img.endswith("@sketch"): im = sketch(im)
        a = np.asarray(im, np.float32); b, warm, sep = s.grade
        if warm: a = a * np.array([1 + .08 * warm, 1 + .01 * warm, 1 - .12 * warm], np.float32)
        return a * b
    def screen_xy(self, t, u, v):
        zp = self.pulse_zoom(t); return W / 2 + (u * W - W / 2) * zp, H / 2 + (v * H - H / 2) * zp
    def make_cover(self, path, words=None, kicker=None):
        self._cover_t = C["OTHER"]
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None





EP = AnimEpisode(TL, 203, "WHERE YOUR CURVE BENDS", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("World Happiness Report 2020 (Burger et al.; Dijkstra & Papadimitriou) · EU 8th Cohesion Report 2022 ·",
                          "Stutzer & Frey 2008 · Eurostat 2020 · landscape and curves schematic"),
                 music=dict(bpm=66, root=7, prog="minor", audio="doku"),
                 cover=dict(words=["CITY", "OR COUNTRYSIDE?"], bait=["+40% PAY FOR 1 HOUR"], kicker="Where your curve bends"))
EP.accent = {"cold": ["forty percent more pay"], "stakes": ["your paycheck"], "question": ["quietly eats it"], "happy": ["it fades"],
             "money": ["satisfied with their finances"], "commute": ["systematically lower"], "paradox": ["doesn't make up for it"], "noise": ["one in four"],
             "health": ["or higher"], "myth": ["eighty-nine"], "why": ["how you spend your hours"]}
TAGS = dict(hk1="YOUR COMMUTE · SCHEMATIC", hk2="THE PRICE OF AN HOUR", pay="CITY INCOMES", whynot="THE PUZZLE", four="FOUR CURVES",
            four2="FOUR CURVES", happy="HAPPINESS · ~150 COUNTRIES", happyrich="POORER VS RICHER", happyend="RICH COUNTRIES", money="MONEY", rent="HOUSING COSTS",
            commute="THE COMMUTE", pay40="THE PRICE OF AN HOUR", paradox="THE COMMUTING PARADOX", paradox2="LOWER WELL-BEING", noise="NOISE",
            noise2="NOISE · EU", health="HEALTH", health2="LIFE EXPECTANCY", east="EASTERN EUROPE", myth="THE LONELY CITY?", myth1="THE LONELY CITY?",
            myth2="RICH COUNTRIES", why="YOUR CURVE", vanish="WHERE THE MONEY GOES", hours="YOUR HOURS")
SKETCH = {"happy"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
t0m, t1m = SH["map_eu"], nxt["map_eu"]
EP.inserts = [(t0m, t1m, MapInsert(cam=[(0, 8.0, 54.0, 3.6), (t1m - t0m, 7.0, 55.0, 4.4)],
               marks=[dict(lon=-1.5, lat=52.5, t=.2, label="UK"), dict(lon=4.5, lat=50.8, t=.35, label="BENELUX"), dict(lon=10.4, lat=51.2, t=.5, label="GERMANY"),
                      dict(lon=9.5, lat=56.0, t=.65, label="DENMARK"), dict(lon=2.3, lat=47.0, t=.8, label="FRANCE")],
               grade=(.95, .2, .15)), "NORTH-WESTERN EUROPE", MAPCREDIT)]
EP.payoff = (C["HOURS"] - .3, 1.1)
EP.hook_caption = dict(beat="cold", y=1000, size=112)

def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)



def hook_spark(img, t):
    """cold: a small happiness line top of frame – expected up (dashed), yours bends down after 'curve'"""
    t0, t1 = .0, C["E_COLD"] + .4
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); dd = ImageDraw.Draw(lay); a = clamp((t1 - t) / .3)
    x0, x1, yb = 150, 930, 720
    def Y(v): return yb - v * 300
    def hap(s): return .35 + .25 * s if s < .55 else .35 + .25 * .55 - .55 * ((s - .55) / .45) ** 1.4 * clamp((t - 1.0) / .8)
    def exp(s): return .35 + .25 * s + (.25 * (s - .55) if s > .55 else 0)
    soft_scrim(lay, 340, 780, a); soft_scrim(lay, 340, 780, .6 * a)
    dd.line([(x0, yb), (x1, yb)], fill=(138, 150, 192, int(200 * a)), width=3); dd.line([(x0, yb), (x0, yb - 320)], fill=(138, 150, 192, int(200 * a)), width=3)
    dd.text((x0 + 10, yb - 345), "HAPPINESS IN THE CITY", font=F(MONO, 30), fill=GOLD + (int(255 * a),), anchor="ls")
    dd.text((x0, yb + 36), "YOUR PAYCHECK →", font=F(MONO, 26), fill=(200, 206, 230, int(230 * a)), anchor="ls")
    gr = clamp((t + .3) / 2.2); n = 80
    pts = [(x0 + (x1 - x0) * i / n * gr, Y(hap(i / n * gr))) for i in range(n + 1)]
    if t > .6:
        ka = clamp((t - .6) / .5)
        for i in range(0, n, 2):
            s0, s1 = i / n, (i + 1) / n
            dd.line([(x0 + (x1 - x0) * s0, Y(exp(s0))), (x0 + (x1 - x0) * s1, Y(exp(s1)))], fill=(154, 168, 216, int(170 * a * ka)), width=4)
        dd.text((x1, Y(exp(1)) - 18), "EXPECTED", font=F(MONO, 26), fill=(154, 168, 216, int(220 * a * ka)), anchor="rs")
    dd.line(pts, fill=WHITE + (int(255 * a),), width=8, joint="curve")
    hx, hy = pts[-1]; dd.ellipse([hx - 16, hy - 16, hx + 16, hy + 16], fill=GOLD + (int(255 * a),))
    if t > 1.6:
        kk = clamp((t - 1.6) / .3); dd.text((hx, hy + 50), "YOU", font=F(BLK, 44), fill=(232, 67, 42, int(255 * a * kk)), anchor="rm")
    img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    glass_grid(img, t, [(C["S_NOISE"] + .2, 100, "100 people in EU cities · white = suffer from noise")] + [(C["S_NOISE"] + .2 + 1.3 * j, 100, "EU cities · about 1 in 4 suffer from noise") for j in range(1, 6) if C["S_NOISE"] + .2 + 1.3 * j < C["TEN"] - .5], C["TEN"] - .3, icon="dot", new_from=24)
    glass_grid(img, t, [(C["TEN"] - .3, 100, "100 people in rural EU · white = suffer from noise"), (C["TEN"] + 1.0, 100, "rural areas · about 1 in 10"), (C["TEN"] + 2.3, 100, "rural areas · about 1 in 10 suffer from noise")], C["E_NOISE"] + .5, icon="dot", new_from=11)
    paper_card(img, t, C["PARADOXW"] - .6, C["E_PARADOX"] + .3, "SCANDINAVIAN JOURNAL OF ECONOMICS · 2008 · STUTZER & FREY",
               "Stress that Doesn't Pay: The Commuting Paradox", "Commuting Paradox", (C["PARADOXW"] - .2, C["ANYWAY"]),
               foot="GERMAN SOCIO-ECONOMIC PANEL", y=330)
    bignum(img, t, C["CURVE"] - .2, C["E_COLD"] + .4, "+40%", "PAY NEEDED · 1 HOUR COMMUTE EACH WAY", y=640, size=240, col=GOLD)
    bignum(img, t, C["FORTY"] - .25, C["DOESNT"] - .3, "+40%", "PAY NEEDED · 1 HOUR COMMUTE EACH WAY", y=1120, size=200, col=GOLD)
    if C["HIGHER"] - .2 <= t < C["EAST"] - .4:
        compare(img, d, t, C["HIGHER"] - .2, (("NORTH-WEST EUROPE", "RURAL LIVES AS LONG OR LONGER", GOLD),), y=1080)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["BETTER"] - .2, pop(.12), 0), (C["OTHER"] - .3, boom(.28), 0), (C["PAYS"] - .2, tick(.012), 0),
      (C["INCOMES"] - .2, pop(.12), 0), (C["WHYS"] - .2, thud(.2), 0), (C["HAPPYW"] - .2, tick(.01), -.3), (C["MONEYW"] - .2, tick(.01), .3),
      (C["HEALTHW"] - .2, tick(.01), -.3), (C["HOURW"] - .2, tick(.01), .3), (C["USUALLY"] - .2, pop(.12), 0), (C["NEGATIVE"] - .25, thud(.22), 0),
      (C["SATIS"] - .2, pop(.12), 0), (C["HOUSING"] - .2, tick(.012), 0), (C["HOUR"] - .2, whoosh(.4, .012), 0), (C["FORTY"] - .3, boom(.32), 0),
      (C["PARADOXW"] - .2, thud(.2), 0), (C["FOUR"] - .2, pop(.12), 0), (C["TEN"] - .2, pop(.12), 0), (C["HIGHER"] - .2, tick(.012), 0),
      (C["LAG"] - .2, tick(.012), 0), (C["N89"] - .2, tick(.012), 0), (C["N87"] - .2, boom(.28), 0), (C["RENTW"] - .2, tick(.01), 0),
      (C["TRAIN"] - .2, tick(.01), 0), (C["HOURS"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

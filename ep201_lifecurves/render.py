"""NOT JUST YOU – No. 201 (DOKULONG, 20.12.2026): "Curves of life" – kids or no kids, partner or single: happiness, money, health.
Chris 20.12.2026: "kurven des Lebens: happiness, Finanzen, Gesundheit – Kinder vs keine Kinder, Paar vs Single". Animated, story flow first.
Story: your happiness curve was drawn as a smile, low at 47 (cold) → BUT 2025: the smile is gone, the young are no longer on top (stakes)
→ SO what bends it? four curves (question) → kids: bump around the first birth, then back (Myrskylä & Margolis) → 2nd half, 3rd ~0
→ the parent gap depends on policy (Glass et al., 22 countries) → money: German mothers −61 % long-run, fathers ~0 (Kleven et al., key)
→ health: parents up to 2 years longer from 60 (Modig, Sweden) → partners: married higher, into old age (Grover & Helliwell) → ×2 with a
best friend, shallower dip → never married: risk of death 1.24× (Roelfs) → BUT the "single childless women happiest" claim was a misread
survey item → punchline: no life wins every curve; your curve depends on how you live inside the box. Plant "curve". All curves schematic."""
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
        self._cover_t = C["F47"] + .6
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None



EP = AnimEpisode(TL, 201, "CURVES OF LIFE", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Blanchflower 2020; Blanchflower, Bryson & Xu 2025; Myrskylä & Margolis 2014; Glass et al. 2016 ·",
                          "Kleven et al. 2019; Modig et al. 2017; Grover & Helliwell 2019; Roelfs et al. 2011 · curves schematic"),
                 music=dict(bpm=62, root=2, prog="minor", audio="doku"),
                 cover=dict(words=["KIDS OR NO KIDS?", "PARTNER", "OR SINGLE?"], bait=["4 LIFE CURVES COMPARED"], kicker="Curves of life"))
EP.accent = {"cold": ["just flipped"], "stakes": ["the smile is gone"], "question": ["all four"], "kids": ["slid back"], "second": ["half"],
             "country": ["depends on the country"], "money": ["sixty percent"], "longer": ["two years longer"], "couple": ["into old age"],
             "friend": ["twice as big"], "single": ["a quarter higher"], "myth": ["misread survey question"], "why": ["how you live inside it"]}
TAGS = dict(smile="YOUR HAPPINESS CURVE · SCHEMATIC", low47="THE LOW POINT · ~47", gone="2025 · THE SMILE IS GONE", young="THE YOUNG, NOW AT THE BOTTOM",
            four="FOUR LIVES", four2="FOUR CURVES", birth="KIDS · HAPPINESS", slid="BACK TO BEFORE", second="2ND AND 3RD CHILD",
            policy="22 COUNTRIES · THE PARENT GAP", money="KIDS · MONEY", money61="LONG RUN · GERMANY", money2="FATHERS",
            longer="KIDS · HEALTH", longer2="LIFE EXPECTANCY FROM 60", couple="PARTNER · HAPPINESS", married="MARRIED VS SINGLE",
            old="INTO OLD AGE", friend="PARTNER = BEST FRIEND", dip="THE MIDLIFE DIP", single="SINGLE · HEALTH", risk="NEVER MARRIED",
            headline="BEWARE THE HEADLINES", claim="THE SOURCE", misread="THE MISTAKE", all="EVERY CURVE", all2="THE BIGGEST LIFT", inside="YOUR CURVE")
SKETCH = {"second"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
t0m, t1m = SH["map_world"], nxt["map_world"]
EP.inserts = [(t0m, t1m, MapInsert(cam=[(0, 12.0, 50.0, 3.2), (t1m - t0m, 2.0, 45.0, 4.6)],
               marks=[dict(lon=10.4, lat=51.2, t=.3, label="GERMANY"), dict(lon=15.0, lat=62.0, t=.5, label="SWEDEN"), dict(lon=-2.0, lat=54.0, t=.7, label="UK")],
               grade=(.95, .2, .15)), "22 COUNTRIES · ONE QUESTION", MAPCREDIT)]
EP.payoff = (C["INSIDE"] - .3, 1.1)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    paper_card(img, t, C["SLID"] - .3, C["E_KIDS"] + .3, "DEMOGRAPHY · 2014 · MYRSKYLÄ & MARGOLIS",
               "Happiness: Before and After the Kids", "Before and After", (C["SLID"], C["BEFORE"] + .3),
               foot="GERMAN SOEP + BRITISH BHPS PANELS", y=330)
    bignum(img, t, C["SIXTY"] - .25, C["FATHER"] - .5, "−61%", "MOTHERS' EARNINGS · LONG RUN · GERMANY", y=1120, size=220, col=GOLD)
    year_strip(img, t, C["S_LONGER"] + .3, C["TWOYRS"] - .5, 1911, 1925, "BORN IN SWEDEN · 1.4 MILLION PEOPLE", y=1160, tween=1.6)
    if C["TWICE"] - .3 <= t < C["DIP"] - .7:
        compare(img, d, t, C["TWICE"] - .3, (("PARTNER IS YOUR BEST FRIEND", "ABOUT 2× THE LIFT", GOLD),), y=1080)
    if C["QUARTER"] - .3 <= t < C["E_SINGLE"] + .5:
        compare(img, d, t, C["QUARTER"] - .3, (("NEVER MARRIED VS MARRIED", "+24% RISK OF DEATH", WHITE),), y=1080)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["SMILE"] - .2, pop(.12), 0), (C["F47"] - .25, thud(.22), 0), (C["Y2025"] - .2, tick(.012), 0), (C["GONE"] - .2, boom(.28), 0),
      (C["YOUNG"] - .2, pop(.12), 0), (C["KIDSQ"] - .2, tick(.01), -.3), (C["KIDSQ"] + .3, tick(.01), .3), (C["PARTNER"] - .2, tick(.01), -.3), (C["PARTNER"] + .3, tick(.01), .3),
      (C["BIRTH"] - .3, pop(.14), 0), (C["SLID"] - .2, whoosh(.4, .014), 0), (C["HALF"] - .2, tick(.012), 0), (C["THIRD"] - .2, tick(.012), 0),
      (C["VANISHED"] - .2, whoosh(.35, .012), 0), (C["SIXTY"] - .3, boom(.32), 0), (C["FATHER"] - .2, tick(.012), 0), (C["TWOYRS"] - .3, pop(.14), 0),
      (C["MARRIED"] - .2, pop(.12), 0), (C["LASTS"] - .2, tick(.012), 0), (C["TWICE"] - .3, thud(.22), 0), (C["DIP"] - .2, tick(.012), 0),
      (C["QUARTER"] - .3, thud(.22), 0), (C["HAPPIEST"] - .3, tick(.012), 0), (C["MISREAD"] - .2, boom(.3), 0),
      (C["BOX"] - .2, tick(.01), 0), (C["INSIDE"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

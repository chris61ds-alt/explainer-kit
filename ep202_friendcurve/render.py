"""NOT JUST YOU – No. 202 (DOKULONG, 21.12.2026): "The friendship curve" – how your circle changes with age.
Chris 21.12.2026: three topics in the No. 201 pattern, all three built. Story: you know more people now than you ever will (cold, network
of light around YOU, years tick forward, nodes fade) → BUT older people are more satisfied with a smaller circle (stakes) → loss or filter?
→ phone data: contacts peak ~25, fall to 45, plateau, fall (Bhattacharya et al.) → men/women flip at 39 → loneliness is a U (Graham et al.)
→ the edge goes, close friends stay (English & Carstensen) → older: right size, younger: want more → stronger ties: 50 % higher
chance of survival (Holt-Lunstad, key) → 50/90/200 hours (Hall) → myth: every birthday lonelier → punchline: the 200 hours for the few.
Plant "circle". All curves/networks schematic."""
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
        self._cover_t = C["T25"] + .3
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None




EP = AnimEpisode(TL, 202, "THE FRIENDSHIP CURVE", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Bhattacharya et al. 2016; Graham et al. 2024; English & Carstensen 2014; Holt-Lunstad et al. 2010 ·",
                          "Hall 2018; Lansford et al. 1998 · curves and networks schematic"),
                 music=dict(bpm=64, root=5, prog="minor", audio="doku"),
                 cover=dict(words=["YOUR CIRCLE", "PEAKS AT 25"], bait=["THEN THIS HAPPENS"], kicker="The friendship curve"))
EP.accent = {"cold": ["rest of your life"], "stakes": ["more satisfied"], "question": ["a filter"], "contacts": ["twenty-five"], "gender": ["flipped"],
             "lonely": ["lowest in midlife"], "filter": ["close friends"], "enough": ["right size"], "health": ["fifty percent"],
             "hours": ["two hundred"], "myth": ["goes down"], "why": ["the few who stay"]}
TAGS = dict(crowd="YOUR CIRCLE · SCHEMATIC", fade="THE YEARS", shrink="AFTER 25", satis="OLDER PEOPLE", lossfilter="LOSS OR FILTER?",
            contacts="PHONE DATA · 3.2 MILLION PEOPLE", contacts45="THE CURVE", gender="MEN VS WOMEN", lonely="LONELINESS", edge="WHAT SHRINKS",
            closestay="WHAT STAYS", enough="THE RIGHT SIZE", bigger="YOUNGER", survive="HEALTH", survive50="148 STUDIES", hours="TIME",
            hours200="CLOSE FRIEND", work="WORK HOURS", myth="BEWARE THE MYTH", mythdown="LONELINESS", why="YOUR CIRCLE", why2="NOT HOW MANY",
            stay="THE FEW WHO STAY")
SKETCH = {"gender"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
t0m, t1m = SH["map_world"], nxt["map_world"]
EP.inserts = [(t0m, t1m, MapInsert(cam=[(0, 12.0, 48.0, 3.0), (t1m - t0m, 10.0, 50.0, 3.8)],
               marks=[dict(lon=-1.5, lat=52.5, t=.2, label="UK"), dict(lon=10.4, lat=51.2, t=.35, label="GERMANY"), dict(lon=5.3, lat=52.2, t=.5, label="NETHERLANDS"),
                      dict(lon=15.0, lat=62.0, t=.65, label="SWEDEN"), dict(lon=35.0, lat=31.5, t=.8, label="ISRAEL")],
               grade=(.95, .2, .15)), "9 LONG-TERM STUDIES", MAPCREDIT)]
EP.payoff = (C["HOURS200"] - .3, 1.1)
EP.hook_caption = dict(beat="cold", y=1000, size=112)

def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)


def overlay(img, d, t):
    year_strip(img, t, C["CLIMB"] - .6, C["AGAIN"] + .3, 20, 90, "AGE · PEOPLE CONTACTED PER MONTH", y=1160, tween=4.5)
    paper_card(img, t, C["N148"] - .5, C["FIFTY"] - .5, "PLOS MEDICINE · 2010 · HOLT-LUNSTAD, SMITH & LAYTON",
               "Social Relationships and Mortality Risk: A Meta-analytic Review", "Mortality Risk", (C["N148"], C["FIFTY"] - .6),
               foot="148 STUDIES · 308,849 PARTICIPANTS", y=330)
    bignum(img, t, C["FIFTY"] - .25, C["E_HEALTH"] + .6, "+50%", "CHANCE OF SURVIVAL · STRONGER SOCIAL TIES", y=1120, size=220, col=GOLD)
    if C["FLIP"] - .2 <= t < C["E_GENDER"] + .5:
        compare(img, d, t, C["FLIP"] - .2, (("AFTER AGE 39", "WOMEN CALL MORE PEOPLE", GOLD),), y=1080)
    if C["MIDLIFE"] - .2 <= t < C["E_LONELY"] + .6:
        compare(img, d, t, C["MIDLIFE"] - .2, (("LONELIEST", "YOUNG ADULTS + OLD AGE", WHITE),), y=1080)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["EVER"] - .2, whoosh(.6, .014), 0), (C["PEAKS"] - .25, thud(.22), 0), (C["SHRINK"] - .2, whoosh(.4, .012), 0),
      (C["SATIS"] - .2, pop(.12), 0), (C["LOSS"] - .2, tick(.01), -.3), (C["FILTER"] - .2, tick(.01), .3), (C["CLIMB"] - .2, pop(.12), 0),
      (C["FELL45"] - .2, tick(.012), 0), (C["HELD"] - .2, tick(.012), 0), (C["FLIP"] - .25, thud(.22), 0), (C["HIGHEST"] - .2, pop(.12), 0),
      (C["MIDLIFE"] - .2, tick(.012), 0), (C["CASUAL"] - .2, whoosh(.4, .012), 0), (C["CLOSE"] - .2, pop(.14), 0), (C["RIGHTSIZE"] - .2, tick(.012), 0),
      (C["FIFTY"] - .3, boom(.32), 0), (C["H50"] - .2, tick(.012), 0), (C["H90"] - .2, tick(.012), 0), (C["H200"] - .25, thud(.22), 0),
      (C["MYTHW"] - .2, boom(.28), 0), (C["GOESDOWN"] - .2, pop(.12), 0), (C["HOWMANY"] - .2, tick(.01), 0), (C["HOURS200"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 204 (DOKULONG, 21.12.2026): "The home curve" – rent vs buy: your life, your home, your money.
Chris 21.12.2026: three topics in the No. 201 pattern; this one opens with the sketch-to-3D technique from the idea radar (a house is
drawn as a pencil sketch, then becomes light). Story: buying makes you happier? German panel data say something stranger (cold) →
life satisfaction rises before the keys, then back (stakes) → three curves → Germany: 53 % tenants → anticipation + adaptation, no
long-term gain (Will & Renz) → housing satisfaction stays up (Clark & Diaz-Serrano) → the loan lowers it; debt-free flat → median
wealth €18,300 vs €379,900 (Bundesbank, key) → caveat: richer before buying? → buyers overestimate, status seekers most
(Odermatt & Stutzer) → neighbours (Foye et al.) → punchline: the loan you carry, not the keys you hold. Plant "keys". Schematic."""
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
        self._cover_t = C["KEYS"] + .9
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None






EP = AnimEpisode(TL, 204, "THE HOME CURVE", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Eurostat 2024/25 · Will & Renz 2022 · Clark & Diaz-Serrano · Bundesbank PHF 2023 ·",
                          "Odermatt & Stutzer 2022 · Foye et al. 2018 · house and curves schematic"),
                 music=dict(bpm=63, root=0, prog="minor", audio="doku"),
                 cover=dict(words=["BUYING A HOME", "MAKES YOU HAPPIER?"], bait=["FOR A FEW YEARS"], kicker="The home curve"))
EP.accent = {"cold": ["back where it started"], "stakes": ["your loan"], "question": ["your money"], "germany": ["fifty-three percent"],
             "happy": ["no significant gain"], "home": ["stayed up"], "loan": ["the loan"], "money": ["three hundred eighty thousand"],
             "caveat": ["richer to begin with"], "predict": ["overestimated the gain"], "status": ["the neighbours"], "why": ["the loan you carry"]}
TAGS = dict(sketch="THE DREAM · SCHEMATIC", solid="THE TWIST", rise="YOUR HAPPINESS · SCHEMATIC", back="AFTER THE KEYS", three="THREE CURVES", three2="THREE CURVES",
            tenants="GERMANY", study="SOEP PANEL", adapt="ADAPTATION", home="THE HOME ITSELF", five="FIVE YEARS LATER", loan="THE LOAN", debtfree="NO DEBT",
            wealth="MONEY", wealth2="MEDIAN NET WEALTH", headstart="CAREFUL", headstart2="CAUSE OR HEAD START?", predict="EXPECTATIONS", status_seek="STATUS",
            neighbours="THE NEIGHBOURS", renters="RENTERS", whyhouse="YOUR HOME", loan_keys="WHAT GOES UP", final="THE LOAN YOU CARRY")
SKETCH = {"study"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
t0m, t1m = SH["map_eu"], nxt["map_eu"]
EP.inserts = [(t0m, t1m, MapInsert(cam=[(0, 12.0, 50.0, 3.4), (t1m - t0m, 10.4, 51.2, 5.0)],
               marks=[dict(lon=10.4, lat=51.2, t=.4, label="GERMANY")], grade=(.95, .2, .15)), "THE ODD ONE OUT", MAPCREDIT)]
EP.payoff = (C["LOANW"] - .3, 1.1)
EP.hook_caption = dict(beat="cold", y=1000, size=112)

def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)



def overlay(img, d, t):
    glass_grid(img, t, [(C["ONLY"] + .6, 100, "100 people in Germany · gold = own their home"), (C["ONLY"] + 1.9, 100, "gold = own · white = rent"), (C["N53"] - .2, 100, "53 rent · 47 own their home")], C["N53"] + 1.3, box=(90, 300, 990, 1180), icon="dot", new_from=53)
    paper_card(img, t, C["S_PREDICT"] + .2, C["STATUS"] - .4, "JOURNAL OF HAPPINESS STUDIES · 2022 · ODERMATT & STUTZER",
               "Does the Dream of Home Ownership Rest Upon Biased Beliefs?", "Biased Beliefs", (C["GUESS"], C["OVER"]),
               foot="GERMAN SOCIO-ECONOMIC PANEL", y=330)
    if C["K380"] - .2 <= t < C["E_MONEY"] + .6:
        compare(img, d, t, C["K380"] - .2, (("MEDIAN NET WEALTH · 2023", "RENTERS €18,300 · OWNERS €379,900", GOLD),), y=1080)
    if C["NOGAIN"] - .2 <= t < C["E_HAPPY"] + .5:
        compare(img, d, t, C["NOGAIN"] - .2, (("LIFE SATISFACTION · LONG TERM", "NO SIGNIFICANT GAIN", WHITE),), y=1080)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["GERMAN"] - .3, whoosh(.5, .014), 0), (C["STRANGER"] - .25, thud(.22), 0), (C["KEYS"] - .2, pop(.14), 0), (C["BACK"] - .25, boom(.28), 0), (C["LIFEW"] - .2, tick(.01), -.3),
      (C["HOMEW"] - .2, tick(.01), 0), (C["MONEYW"] - .2, tick(.01), .3), (C["N53"] - .2, pop(.12), 0), (C["ADAPT"] - .2, whoosh(.35, .012), 0),
      (C["NOGAIN"] - .25, thud(.22), 0), (C["STAYED"] - .2, pop(.12), 0), (C["FIVE"] - .2, tick(.012), 0), (C["MORTGAGE"] - .2, tick(.012), 0),
      (C["DEBTFREE"] - .2, pop(.12), 0), (C["K18"] - .2, tick(.012), 0), (C["K380"] - .3, boom(.32), 0), (C["GAP"] - .25, thud(.22), 0),
      (C["OVER"] - .2, pop(.12), 0), (C["STATUS"] - .2, tick(.012), 0), (C["RENTWORSE"] - .2, tick(.012), 0), (C["LOANW"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

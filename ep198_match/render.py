"""NOT JUST YOU – No. 198 (DOKULONG, 08.12.2026): "The match experiment" – a dating site showed bad matches a 90 % score.
Chris 08.12.2026: dating/friendship, animated, story flow first, no red ring, a clear punchline.
Story: two strangers shown 90 % (really 30 %) start talking (cold) → would you notice if an app nudged who you like? → OkCupid,
July 2014: "We Experiment On Human Beings!" → how the match score works → real 30 % shown as 90 % → conversations ~10 % → ~17 %
(key) → "the mere myth of compatibility works just as well as the truth" → afterwards everyone was told the real score → BUT the
opposite test: Love Is Blind Day (15 Jan 2013), 7 hours without photos, replies +44 % → ~2,200 blind conversations went quiet
when the photos returned → Tinder's hidden Elo desirability score (2016; dropped per the company in 2019) → by 2017 ~39 % of US
couples met online, more than through friends (PNAS 2019) → punchline: the number might be the reason you liked them.
One object carries the film: the pair made of light and the score above them, which ends as a puppeteer in the sky.
Plant "ninety": cold and why. All schematic; no logos, no real profiles."""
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
        self._cover_t = C["TALKING"] + .2
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None


EP = AnimEpisode(TL, 198, "THE MATCH EXPERIMENT", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("OkCupid blog (Rudder, 2014) · Fast Company (2016) ·", "Rosenfeld et al., PNAS (2019)"),
                 music=dict(bpm=64, root=5, prog="minor", audio="doku"),
                 cover=dict(words=["THEY WERE", "A 30% MATCH.", "THE APP SAID 90."], bait=["THEY TALKED ANYWAY."], kicker="The match experiment"))
EP.accent = {"cold": ["ninety percent"], "stakes": ["notice"], "setup": ["We experiment on human beings"], "how": ["match score"],
             "test": ["ninety"], "result": ["one in six"], "myth": ["myth"], "told": ["real score"], "but": ["every photo vanished"],
             "blind": ["forty-four percent"], "melt": ["went quiet"], "elo": ["secret desirability score"], "now": ["four in ten"],
             "why": ["the reason you liked them"]}
TAGS = dict(two="YOUR APP SCORES A STRANGER", flip="YOUR MATCH SCORE", talk="THE REAL SCORE: 30 %", strings="WHO NUDGES YOU?",
            crowd="OKCUPID · ITS USERS · 2014", questions="QUESTIONS IN …", gauge="… A MATCH SCORE OUT", swap="REAL 30 % · SHOWN 90 %",
            grid="100 FIRST MESSAGES · SCHEMATIC", grid2="SHOWN 90 % INSTEAD OF 30 %", quote="THE CO-FOUNDER", reveal="AFTERWARDS: THE REAL SCORE",
            blank="LOVE IS BLIND DAY · 15 JAN 2013", blind="NO PHOTOS · 7 HOURS", blind2="REPLIES: +44 %", photos_back="4 PM: PHOTOS BACK",
            threads="~2,200 BLIND CONVERSATIONS", lights="LIGHTS ON", ladder="TINDER · 2016 · A HIDDEN SCORE", chess="CHESS-STYLE RANKING · DROPPED 2019, SAYS TINDER",
            streams="HOW US COUPLES MET · 2017", streams2="ONLINE OVERTOOK FRIENDS", couple="A 90 % MATCH", number_sky="THE NUMBER CHOSE FIRST?")
SKETCH = {"quote"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
T_M0, T_M1 = SH["map_nyc"], nxt["map_nyc"]
M_NYC = MapInsert(cam=[(0, -72.5, 41.2, 6.2), (T_M1 - T_M0, -73.99, 40.73, 10.4)], marks=[dict(lon=-73.99, lat=40.73, t=.5, label="OKCUPID · NEW YORK")], grade=(.95, .2, .15))
EP.inserts = [(T_M0, T_M1, M_NYC, "A DATING SITE · 30 MILLION USERS", MAPCREDIT)]
EP.payoff = (C["NUMBER"] - .2, 1.12)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    paper_card(img, t, C["BLOG"] - .3, nxt["crowd"] - .1, "OKTRENDS · OKCUPID BLOG · 28 JULY 2014 · CHRISTIAN RUDDER",
               "We Experiment On Human Beings!", "Human Beings!", (C["HUMAN"] - .3, C["HUMAN"] + .3), foot="THE CO-FOUNDER'S OWN POST", y=420)
    if C["TEN"] - .4 <= t < C["E_RESULT"] + .5:
        compare(img, d, t, C["TEN"] - .4, (("REAL 30 % · TURNED INTO A CONVERSATION", "10 %", WHITE),), y=300)
        compare(img, d, t, C["SIX"] - .4, (("SHOWN 90 % INSTEAD", "17 %", GOLD),), y=1060)
    paper_card(img, t, C["MYTH"] - .6, C["E_MYTH"] + .4, "CHRISTIAN RUDDER · OKCUPID CO-FOUNDER · 2014",
               "“The mere myth of compatibility works just as well as the truth.”", "myth of compatibility", (C["MYTH"] - .2, C["MYTH"] + .5),
               foot="QUOTE · OKTRENDS BLOG", y=420)
    bignum(img, t, C["S_BUT"] - .05, C["VANISHED"] - .35, "2013", "ONE YEAR EARLIER", y=1080, size=200)
    bignum(img, t, C["FORTYFOUR"] - .25, C["BACK"] - .4, "+44 %", "MORE REPLIES TO FIRST MESSAGES", y=1080, size=220, col=GOLD)
    bignum(img, t, C["T2200"] - .2, C["LIGHTS"] - .4, "~2,200", "CONVERSATIONS STARTED BLIND", y=1080, size=180)
    if C["FOUR"] - .3 <= t < C["E_NOW"] + .4:
        lay = Image.new("RGBA", (W, H)); dd = ImageDraw.Draw(lay); a = clamp((t - C["FOUR"] + .3) / .3)
        soft_scrim(lay, 260, 640, a)
        for i in range(10):
            x = 190 + i * 78; on = i < 4 and t >= C["FOUR"] - .3 + i * .12
            dd.ellipse([x - 26, 420, x + 26, 472], fill=(GOLD if on else (90, 96, 120)) + (int(255 * a),))
            dd.rounded_rectangle([x - 30, 480, x + 30, 560], 20, fill=(GOLD if on else (90, 96, 120)) + (int(255 * a),))
        dd.text((W // 2, 330), "4 IN 10 COUPLES MET ONLINE · US 2017", font=F(MONO, 34), fill=WHITE + (int(255 * a),), anchor="mm")
        img.paste(lay, (0, 0), lay)
    year_strip(img, t, C["S_NOW"] - .05, C["FOUR"] - .35, 1995, 2017, "HOW COUPLES MEET", tween=1.0)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["NINETY"] - .15, pop(.16), 0), (C["THIRTY"] - .1, thud(.2), 0), (C["TALKING"] - .1, tick(.012), 0),
      (C["NUDGED"] - .2, whoosh(.35, .012), 0), (C["HUMAN"] - .2, thud(.22), 0), (C["SCORE"] - .2, tick(.012), 0),
      (C["T90"] - .2, pop(.14), 0), (C["TEN"] - .3, tick(.012), -.2), (C["SIX"] - .3, boom(.3), 0), (C["MYTH"] - .1, thud(.2), 0),
      (C["REAL"] - .3, pop(.12), 0), (C["VANISHED"] - .2, whoosh(.5, .016), 0), (C["FORTYFOUR"] - .2, pop(.14), 0), (C["BACK"] - .2, thud(.22), 0),
      (C["QUIET"] - .2, whoosh(.4, .012), 0), (C["LIGHTS"] - .3, boom(.3), 0), (C["SECRET"] - .2, tick(.012), 0), (C["CHESS"] - .2, tick(.012), .2),
      (C["FOUR"] - .3, pop(.12), 0), (C["W90"] - .2, pop(.14), 0), (C["NUMBER"] - .2, whoosh(.5, .016), 0), (C["REASON"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 199 (DOKULONG, 17.12.2026): "The little words" – language style matching.
Chris 17.12.2026: relationship topics, nothing well-known, something special; animated, story flow first, clear punchline, no red ring.
Story: not 'love' or 'sorry' but tiny words like 'the', 'a', 'I' predict whether you last (cold) → it happens within seconds, unheard
even by trained observers → function words: < 500, > half of what we say → processed in < 0.2 s → 40 four-minute speed dates, a
program counts only the glue words → matched: 1 in 3 wanted to meet again, not matched: < 1 in 10, better than the daters' own
guesses (key) → 86 couples, 10 days of chats → 3 months later 3 in 4 vs about half still together → Plath & Hughes poems drift
apart toward the end → Freud & Jung letters, admiration to contempt → BUT a bitter fight matches too → SO it measures attention →
punchline: the tiny words show someone is really listening, even when you argue.
One object carries the film: two people of light and the stream of words between them. Plant "tiny": cold and why."""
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
        self._cover_t = C["I"] + .3
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None


EP = AnimEpisode(TL, 199, "THE LITTLE WORDS", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Ireland et al., Psychological Science (2011) ·", "Ireland & Pennebaker, JPSP (2010) · Pennebaker (2011)"),
                 music=dict(bpm=62, root=9, prog="minor", audio="doku"),
                 cover=dict(words=["NOT 'LOVE'.", "NOT 'SORRY'.", "'THE', 'A', 'I'."], bait=["THE WORDS THAT PREDICT IF YOU LAST"], kicker="The little words"))
EP.accent = {"cold": ["tiny ones"], "stakes": ["can hear"], "glue": ["more than half"], "brain": ["a fifth of a second"], "speed": ["glue words"],
             "match": ["one in three"], "chats": ["ten days"], "later": ["three in four"], "poets": ["drifted apart"], "freud": ["admiration to contempt"],
             "but": ["bitter fight"], "so": ["attention"], "why": ["really listening"]}
TAGS = dict(bubbles="TWO PEOPLE · ONE CHAT", tinyw="THE WORDS THAT PREDICT IT", seconds="WITHIN SECONDS: IN SYNC", unheard="INAUDIBLE · EVEN TO EXPERTS",
            pile="ALL THE WORDS YOU KNOW", pile2="FUNCTION WORDS · THE GLUE", brain="THE BRAIN BARELY NOTICES", brain2="UNDER 0.2 SECONDS",
            date="NORTHWESTERN · 40 SPEED DATES", date2="A PROGRAM COUNTS THE GLUE WORDS", pairs_hi="WANTED TO MEET AGAIN · SCHEMATIC", pairs_lo="WANTED TO MEET AGAIN · SCHEMATIC",
            predict="BETTER THAN THE DATERS' OWN GUESS", chats="86 COUPLES · 10 DAYS OF CHATS", months="3 MONTHS LATER", months2="STILL TOGETHER · SCHEMATIC",
            poems="SYLVIA PLATH & TED HUGHES · POEMS", poems2="STYLE DRIFTS APART · SCHEMATIC", letters="FREUD & JUNG · LETTERS", letters2="ADMIRATION … CONTEMPT",
            fight="A BITTER FIGHT: IN SYNC TOO", listen="IT MEASURES ATTENTION", stream="NOT THE BIG WORDS …", pullback="… THE TINY ONES")
SKETCH = {"poems2"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
T_M0, T_M1 = SH["map_nw"], nxt["map_nw"]
M_NW = MapInsert(cam=[(0, -88.2, 42.5, 6.2), (T_M1 - T_M0, -87.675, 42.056, 10.2)], marks=[dict(lon=-87.675, lat=42.056, t=.5, label="NORTHWESTERN · EVANSTON")], grade=(.95, .2, .15))
EP.inserts = [(T_M0, T_M1, M_NW, "ONE STUDY · 40 SPEED DATES", MAPCREDIT)]
EP.payoff = (C["TINY2"] - .4, 1.12)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    bignum(img, t, C["FIVEHUNDRED"] - .25, C["HALF"] - .45, "< 500", "FUNCTION WORDS IN ENGLISH", y=1080, size=220)
    bignum(img, t, C["HALF"] - .35, C["E_GLUE"] + .35, "> 50 %", "OF EVERYTHING WE SAY", y=1080, size=220, col=GOLD)
    if C["ONETHREE"] - .4 <= t < C["PREDICTED"] - .35:
        compare(img, d, t, C["ONETHREE"] - .4, (("GLUE WORDS MATCHED · WANTED TO MEET AGAIN", "33 %", GOLD),), y=300)
        compare(img, d, t, C["ONETEN"] - .4, (("NOT MATCHED", "9 %", WHITE),), y=1060)
    paper_card(img, t, C["S_CHATS"] - .1, C["E_CHATS"] + .35, "PSYCHOLOGICAL SCIENCE · JAN 2011 · IRELAND, PENNEBAKER ET AL.",
               "Language Style Matching Predicts Relationship Initiation and Stability", "Language Style Matching", (C["EIGHTYSIX"] - .3, C["EIGHTYSIX"] + .5),
               foot="UT AUSTIN · NORTHWESTERN · CORRELATIONAL", y=420)
    if C["FOUR"] - .4 <= t < C["E_LATER"] + .4:
        compare(img, d, t, C["FOUR"] - .4, (("IN SYNC · STILL DATING AFTER 3 MONTHS", "77 %", GOLD),), y=300)
        compare(img, d, t, C["HALFL"] - .45, (("OUT OF SYNC", "54 %", WHITE),), y=1060)
    year_strip(img, t, C["S_FREUD"] - .05, C["ADMIRATION"] - .45, 1906, 1913, "FREUD & JUNG · LETTERS", tween=1.3)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["LOVE"] - .15, thud(.18), -.2), (C["SORRY"] - .15, thud(.18), .2), (C["THE"] - .2, pop(.14), -.2), (C["A"] - .2, pop(.14), 0), (C["I"] - .2, pop(.16), .2),
      (C["SECONDS"] - .1, tick(.012), 0), (C["HEAR"] - .1, whoosh(.3, .012), 0), (C["FIVEHUNDRED"] - .2, thud(.2), 0), (C["HALF"] - .3, boom(.25), 0),
      *[(c - .2, tick(.012), (i - 2) * .2) for i, c in enumerate([C["B_I"], C["B_YOU"], C["B_THE"], C["B_BUT"], C["B_ABOUT"]])], (C["FIFTH"] - .3, pop(.12), 0),
      (C["FOURMIN"] - .2, tick(.012), 0), (C["IGNORED"] - .2, whoosh(.35, .012), 0), (C["ONETHREE"] - .4, boom(.3), 0), (C["ONETEN"] - .4, thud(.22), 0),
      (C["PREDICTED"] - .2, pop(.12), 0), (C["TENDAYS"] - .3, tick(.012), 0), (C["FOUR"] - .4, pop(.14), 0), (C["HALFL"] - .45, thud(.2), 0),
      (C["DRIFTED"] - .3, whoosh(.5, .015), 0), (C["CONTEMPT"] - .2, thud(.22), 0), (C["FIGHT"] - .2, boom(.25), 0), (C["ATTENTION"] - .2, pop(.12), 0),
      (C["TINY2"] - .2, pop(.14), 0), (C["LISTENING"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

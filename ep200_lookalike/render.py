"""NOT JUST YOU – No. 200 (DOKULONG, 17.12.2026): "The lookalike myth" – do couples grow to look alike?
Chris 17.12.2026: relationship topics, nothing well-known, something special; animated, story flow first, clear punchline, no red ring.
Story: an old couple seems to have grown into each other's faces; a computer checked 517 couples: they haven't (cold) → what does that
say about why you fell for your partner → 1987, Robert Zajonc (Michigan): wedding photos vs 25 years later → strangers rate the older
pairs as more alike, happier = more alike → mirrored expressions carve the same lines → retold for 30+ years → BUT only 12 couples,
never repeated → SO 2020 Stanford: 517 couples, near the wedding and 20-69 years later → human judges + face recognition; the lead
researcher expected an easy result → no more alike after decades (key) → BUT alike on the wedding day → personality, values,
intelligence, well-being: same pattern → punchline: the resemblance was there from day one; maybe you fell for a familiar face.
One object carries the film: an invented couple of light, young and old, and their wedding frame. Plant "stranger". Faces are invented."""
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
        self._cover_t = C["HAVENT"] + .2
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None


EP = AnimEpisode(TL, 200, "THE LOOKALIKE MYTH", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Zajonc et al., Motivation and Emotion (1987) ·", "Tea-makorn & Kosinski, Scientific Reports (2020)"),
                 music=dict(bpm=60, root=4, prog="minor", audio="doku"),
                 cover=dict(words=["COUPLES DON'T", "GROW ALIKE.", "THEY START ALIKE."], bait=["517 COUPLES CHECKED"], kicker="The lookalike myth"))
EP.accent = {"cold": ["They haven't"], "stakes": ["why you fell"], "idea": ["twenty-five years later"], "judges": ["more alike"], "theory": ["the same lines"],
             "tenet": ["favourite stories"], "but": ["twelve couples"], "redo": ["five hundred and seventeen"], "judged": ["face-recognition algorithm"],
             "result": ["no more alike"], "start": ["already looked alike"], "others": ["stay that way"], "why": ["a familiar face"]}
TAGS = dict(old_pair="50 YEARS TOGETHER", scan="FACE RECOGNITION · 517 COUPLES", you="AND YOU?", zajonc="ROBERT ZAJONC · 1987",
            frames="WEDDING PHOTO VS 25 YEARS LATER", raters="STRANGERS RATE THE PAIRS", happy="HAPPIER = MORE ALIKE?",
            mirror="THE THEORY: MIRRORED FACES", carve="SAME LINES IN TWO FACES · SCHEMATIC", retold="RETOLD FOR 30+ YEARS",
            twelve="THE WHOLE STUDY: 12 COUPLES", never="NOT REPEATED FOR 33 YEARS", grid517="STANFORD · 2020 · 517 COUPLES",
            pairs="NEAR THE WEDDING · 20–69 YEARS LATER", algo="HUMAN JUDGES + AN ALGORITHM", sure="THE EXPECTATION", flat="THE RESULT",
            flat2="NO CONVERGENCE", young="ALIKE FROM DAY ONE", traits="SAME FOR …", traits2="… SIMILAR, AND STAYING SIMILAR",
            photo="BACK TO THE WEDDING PHOTO", familiar="A FAMILIAR FACE?")
SKETCH = {"mirror"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
def mp(name, lon, lat, label):
    t0, t1 = SH[name], nxt[name]
    return t0, t1, MapInsert(cam=[(0, lon + 1.5, lat + .6, 6.0), (t1 - t0, lon, lat, 10.2)], marks=[dict(lon=lon, lat=lat, t=.45, label=label)], grade=(.95, .2, .15))
MAPS = [mp("map_mich", -83.74, 42.28, "UNIVERSITY OF MICHIGAN · ANN ARBOR"), mp("map_stan", -122.17, 37.43, "STANFORD UNIVERSITY")]
EP.inserts = [(a, b, m, tg, MAPCREDIT) for (a, b, m), tg in zip(MAPS, ["1987 · A PSYCHOLOGY STUDY", "2020 · THE RE-CHECK"])]
EP.payoff = (C["STRANGER"] - .3, 1.12)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    bignum(img, t, C["N517"] - .2, C["E_COLD"] + .3, "517", "COUPLES CHECKED", y=1120, size=210, col=GOLD)
    year_strip(img, t, C["S_TENET"] - .05, C["E_TENET"] + .3, 1987, 2020, "RETOLD FOR DECADES", tween=1.6)
    bignum(img, t, C["TWELVE"] - .25, C["NOBODY"] - .45, "12", "COUPLES · THE WHOLE 1987 STUDY", y=1120, size=220)
    if C["DIDNT"] - .3 <= t < C["E_RESULT"] + .45:
        compare(img, d, t, C["DIDNT"] - .3, (("FACES AFTER 20–69 YEARS", "NO MORE ALIKE", GOLD),), y=300)
        compare(img, d, t, C["LITTLE"] - .35, (("CONVERGENCE OVER TIME", "NONE", WHITE),), y=1060)
    paper_card(img, t, C["S_START"] - .1, C["E_START"] + .5, "SCIENTIFIC REPORTS · OCT 2020 · TEA-MAKORN & KOSINSKI",
               "Spouses' faces are similar but do not become more similar with time", "are similar", (C["ALREADY"] - .3, C["ALREADY"] + .4),
               foot="STANFORD · 517 COUPLES · HUMAN JUDGES + ALGORITHM", y=420)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["GROWN"] - .2, whoosh(.35, .012), 0), (C["COMPUTER"] - .2, tick(.012), 0), (C["N517"] - .2, thud(.22), 0), (C["HAVENT"] - .15, boom(.28), 0),
      (C["FELL"] - .2, pop(.12), 0), (C["Y1987"] - .2, tick(.012), 0), (C["LATER25"] - .3, pop(.14), 0), (C["ALIKE"] - .2, tick(.012), 0), (C["HAPPIER"] - .2, pop(.12), 0),
      (C["CARVE"] - .2, whoosh(.4, .014), 0), (C["THIRTY"] - .2, tick(.012), 0), (C["TWELVE"] - .25, thud(.22), 0), (C["NOBODY"] - .2, boom(.25), 0),
      (C["R517"] - .3, pop(.14), 0), (C["ALGO"] - .2, tick(.012), 0), (C["SURE"] - .2, whoosh(.35, .012), 0), (C["DIDNT"] - .3, boom(.32), 0),
      (C["ALREADY"] - .3, pop(.14), 0), (C["PERSONALITY"] - .2, tick(.01), -.3), (C["VALUES"] - .2, tick(.01), -.1), (C["INTEL"] - .2, tick(.01), .1), (C["WELL"] - .2, tick(.01), .3),
      (C["PHOTO"] - .2, pop(.12), 0), (C["FAMILIAR"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

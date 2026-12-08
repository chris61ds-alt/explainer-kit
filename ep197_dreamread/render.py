"""NOT JUST YOU – No. 197 (DOKULONG, 08.12.2026): "Inside the dream", part 3 – reading dreams out.
Animated like No. 196 (Chris 08.12.2026: animated, story flow first). One object carries the film: the sleeper of light with the
dream bubble. Story: three people asleep in a scanner, a computer guesses their dreams (Kyoto, Science 2013) → your dreams are the
one place nobody sees, so far → part 2 recap: in; now: out → ~200 awakenings each → photos while awake teach the patterns
(car, man, computer) → about 6 of 10 right, above chance → BUT it could only name, not paint → Osaka 2023: an image AI redraws
viewed pictures → Israel 2026 (Brain-IT): 1 hour of scans instead of ~40 (key) → SO dreams are next, the researchers say →
Italy (DreamCode, Pavia): EEG, the sensor of a sleep headband → 29 of 30 brain-tech companies can access users' brain data
(Neurorights Foundation 2024) → protected only in a few places: Chile (2021), Colorado and California (2024) → a scanner needs a
tube, a headband only sleep: who reads your dreams first?
Plant "asleep": cold ("fell asleep") and why ("fall asleep"). Pictures "rebuilt from the brain" are drawn here, not study images."""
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
NASA = "ANIMATION · EARTH: NASA BLUE MARBLE / BLACK MARBLE · PUBLIC DOMAIN"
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
        self._cover_t = C["COMPUTER"] + 1.2
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None


EP = AnimEpisode(TL, 197, "INSIDE THE DREAM", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Horikawa et al., Science (2013) · Takagi & Nishimoto (2023) ·", "Weizmann (2026) · Neurorights Foundation (2024)"),
                 music=dict(bpm=58, root=7, prog="minor", audio="doku"),
                 cover=dict(words=["CAN A", "COMPUTER READ", "YOUR DREAMS?"], bait=["6 OUT OF 10. FOR NOW."], kicker="Inside the dream · Part 3"))
EP.accent = {"cold": ["dreaming"], "stakes": ["so far"], "recap": ["reads them out"], "kyoto": ["two hundred"], "learn": ["brain patterns"],
             "score": ["six times out of ten"], "but": ["paint"], "paint": ["redrew"], "hour": ["one hour"], "so": ["Dreams are next"],
             "eeg": ["sleep headband"], "data": ["twenty-nine"], "law": ["by law"], "why": ["who reads your dreams"]}
TAGS = dict(scan_in="A BRAIN SCANNER · KYOTO", scan_ring="WHAT IS HE DREAMING?", bubble_dark="THE LAST PRIVATE PLACE", bubble_crack="… SO FAR",
            recap_in="PART 2: MESSAGES IN", recap_out="PART 3: DREAMS OUT", wake="ATR LAB · KYOTO · 2013", ask="“WHAT DID YOU JUST SEE?”",
            photos="AWAKE: PHOTOS", patterns="EACH PICTURE · ITS BRAIN PATTERN · SCHEMATIC", tally="ABOUT 6 IN 10 RIGHT", paper="SCIENCE · 2013",
            noname="A WORD, NOT A PICTURE", diffuse="OSAKA · 2023 · DRAWN, NOT A STUDY IMAGE", hours40="WEIZMANN INSTITUTE · 2026",
            next="NEXT TARGET: DREAMS", eegband="UNIVERSITY OF PAVIA · FROM OCT 2026", devices="30 BRAIN-TECH COMPANIES · 2024",
            server="29 CAN ACCESS THE DATA", globe="NEURAL DATA BY LAW", globe_us="NEURAL DATA BY LAW", tube_band="TUBE VS HEADBAND",
            band_sleep="ALL IT NEEDS: SLEEP", bubble_end="WHO READS IT FIRST?")
SKETCH = {"paper"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=NASA if n.startswith("globe") else ANIM, grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]

SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
def mp(name, lon, lat, label, z0=5.8, z1=10.0):
    t0, t1 = SH[name], nxt[name]
    return t0, t1, MapInsert(cam=[(0, lon + 1.5, lat + .6, z0), (t1 - t0, lon, lat, z1)], marks=[dict(lon=lon, lat=lat, t=.4, label=label)], grade=(.95, .2, .15))
MAPS = [mp("map_kyoto", 135.77, 35.02, "KYOTO · JAPAN"), mp("map_osaka", 135.52, 34.82, "OSAKA UNIVERSITY"),
        mp("map_israel", 34.81, 31.90, "WEIZMANN INSTITUTE · REHOVOT"), mp("map_pavia", 9.16, 45.19, "UNIVERSITY OF PAVIA")]
EP.inserts = [(a, b, m, tg, MAPCREDIT) for (a, b, m), tg in zip(MAPS, ["ATR LAB · 2013", "OSAKA · 2023", "ISRAEL · 2026", "ITALY · DREAMCODE"])]
EP.payoff = (C["WHO"] - .1, 1.16)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)

M200 = Meter([dict(t=C["K200"] - .2, to=200, dur=1.6, label="AWAKENINGS · EACH SLEEPER", unit="“WHAT DID YOU SEE?”", fmt=lambda v: f"{v:.0f}", **{"from": 0})],
             t_hide=C["ASKED"] - .2, y=300)
EP.counter_list = [(C["K200"] - .2, 1.6, 200)]
PIN = Pin(EP, hook=(0.0, C["COMPUTER"] - .45, .5, .43, .3, .09), payoff=(C["YOU"] - .4, .5, .37, .14, .08), t_end=TL.total,
          hide=[(a, b) for a, b, _ in MAPS])

def overlay(img, d, t):
    PIN.draw(img, t)
    M200.draw(img, d, t)
    bignum(img, t, C["SIX"] - .2, C["NOTPERF"] - .35, "6 / 10", "DREAM CONTENTS GUESSED (ABOUT 60 %)", y=1080, size=200, col=GOLD)
    paper_card(img, t, C["NOTPERF"] - .3, C["E_SCORE"] + .3, "SCIENCE · VOL. 340 · APRIL 2013 · HORIKAWA ET AL.",
               "Neural Decoding of Visual Imagery During Sleep", "Visual Imagery During Sleep", (C["NOTCHANCE"] - .5, C["NOTCHANCE"] + .2),
               foot="ATR · KYOTO · 3 SLEEPERS · ~20 CATEGORIES", y=420)
    year_strip(img, t, C["S_PAINT"] - .05, SH["map_osaka"] - .05, 2013, 2023, "TEN YEARS LATER", tween=1.0)
    year_strip(img, t, C["S_HOUR"] - .05, SH["map_israel"] - .05, 2023, 2026, "THIS YEAR", tween=.8)
    if C["ONEH"] - .2 <= t < C["E_HOUR"] + .4:
        compare(img, d, t, C["ONEH"] - .2, (("TO READ A NEW PERSON · NOW", "1 HOUR", GOLD),), y=330)
        compare(img, d, t, C["FORTY"] - .3, (("BEFORE", "~40 HOURS", WHITE),), y=1040)
    bignum(img, t, C["T29"] - .25, C["E_DATA"] + .35, "29 / 30", "COMPANIES WITH ACCESS TO BRAIN DATA", y=1080, size=210, col=MARK)
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["COMPUTER"] - .1, tick(.012), 0), (C["GUESSED"] - .1, thud(.22), 0),
      (C["PARTNER"] - .1, tick(.01), -.3), (C["BOSS"] - .1, tick(.01), .3), (C["SOFAR"] - .1, boom(.25), 0),
      (C["SEND"] - .3, whoosh(.35, .012), 0), (C["READS"] - .1, whoosh(.35, .012), .2),
      *[(C["WOKEN"] + .32 * j, tick(.008), 0) for j in range(8)], (C["ASKED"] - .1, pop(.12), 0),
      (C["CAR"] - .1, tick(.012), -.3), (C["MAN"] - .1, tick(.012), 0), (C["COMP"] - .1, tick(.012), .3),
      (C["SIX"] - .2, pop(.14), 0), (C["NOTCHANCE"] - .1, thud(.22), 0), (C["PAINTW"] - .1, thud(.22), 0),
      (C["REDREW"] - .2, whoosh(.5, .015), 0), (C["ONEH"] - .2, boom(.3), 0), (C["FORTY"] - .3, thud(.22), 0),
      (C["NEXT"] - .1, boom(.25), 0), (C["EEG"] - .1, tick(.012), 0), (C["T29"] - .25, thud(.25), 0),
      (C["CHILE"] - .2, pop(.12), 0), (C["COLORADO"] - .2, pop(.12), 0), (C["CALI"] - .2, pop(.12), 0),
      (C["TUBE"] - .1, thud(.2), 0), (C["BAND"] - .1, tick(.012), 0), (C["WHO"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

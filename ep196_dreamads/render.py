"""NOT JUST YOU – No. 196 (DOKULONG, 08.12.2026): "Inside the dream", part 2 – who wants to send messages into your dreams?
Chris 08.12.2026: "Die nächste Folge eher wieder animiert" + "Darauf achten dass der Erzählfluss im Vordergrund steht".
So: no archive pictures, one animated film (three.js, three/index.html → three/frames, 720x1280, upscaled), carried by ONE
object – a sleeper made of light with the dream as a bubble beyond the head. Every scene is a step of one story:
the beer ad in the dream (cold) → you can't look away (stakes) → part 1 recap: who wants to send? → MIT's glove (2020) → the
doorway of sleep onset → more creative stories (Sci Rep 2023) → Northwestern's app (2024): 0.74 → 2.11 lucid dreams a week →
SO dreams can be nudged → THEN the beer company borrowed the trick (film + eight-hour soundscape, Feb 2021) → no results, but
"open for business" → about forty scientists' open letter (June 2021) → a startup's ultrasound headband (pre-orders 2026) →
no peer-reviewed proof → the tools are here; who gets to use them while your eyes are closed?
The plant ("eyes"): the eye closes in stakes; in the last shot it is closed, the four tools circle it.
Everything schematic; no brand logos (the beer brand is named only in the caption)."""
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
    """DokuEpisode whose 'pictures' are the frames of one three.js film. A shot is a camera set-up of that film (its name is
    the picture id for T1–T3); 'name@sketch' shows the same film as a pencil drawing (V6)."""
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
        a = np.asarray(im, np.float32)
        b, warm, sep = s.grade
        if warm: a = a * np.array([1 + .08 * warm, 1 + .01 * warm, 1 - .12 * warm], np.float32)
        return a * b

    def screen_xy(self, t, u, v):                                     # pins sit on screen positions of the film
        zp = self.pulse_zoom(t)
        return W / 2 + (u * W - W / 2) * zp, H / 2 + (v * H - H / 2) * zp

    def make_cover(self, path, words=None, kicker=None):
        self._cover_t = C["DREAMS0"] + 1.0
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None


EP = AnimEpisode(TL, 196, "INSIDE THE DREAM", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("Coors (2021) · Stickgold, Zadra, Haar Horowitz (2021) · MIT ·", "Northwestern (2024) · Prophetic (2026)"),
                 music=dict(bpm=58, root=2, prog="minor", audio="doku"),
                 cover=dict(words=["AN AD", "INSIDE", "YOUR DREAM?"], bait=["40 SCIENTISTS SAID NO."], kicker="Inside the dream · Part 2"))
EP.accent = {"cold": ["your dreams"], "stakes": ["can't look away"], "recap": ["who"], "glove": ["drift off"], "gate": ["doorway"],
             "creative": ["more creative"], "app": ["about two"], "so": ["nudged"], "ad": ["your dreams"], "result": ["open for business"],
             "letter": ["forty"], "band": ["ultrasound"], "how": ["deep inside"], "proof": ["none"], "why": ["eyes are closed"]}

TAGS = dict(bed_top="THE NIGHT BEFORE THE BIG GAME", bed_bubble="AN AD · INSIDE A DREAM?", eye_open="ASLEEP",
            eye_ear="EARS STILL OPEN", bubble_in="PART 1: MESSAGES IN …", senders="… WHO WANTS TO SEND THEM?",
            hand="MIT MEDIA LAB · 2020 · DORMIO", whisper="THE PROMPT: “TREE”", door="SLEEP ONSET · SCHEMATIC",
            pages="AFTER WAKING: A STORY TASK", pages2="SCIENTIFIC REPORTS · 2023", phone="NORTHWESTERN · 2024 · SOUND CUES",
            week="LUCID DREAMS PER WEEK", orbit3="A GLOVE · A SOUND · AN APP", film="THE BEER COMPANY · FEB 2021",
            clock="AN EIGHT-HOUR SOUNDSCAPE", adin="THE TARGET: YOUR DREAM", nodata="NO PUBLISHED STUDY",
            open="THE MESSAGE", forty="ABOUT 40 SLEEP SCIENTISTS", letter="AN OPEN LETTER · JUNE 2021",
            fence="“NOT A PLAYGROUND”", band_far="A STARTUP · 2026", band_on="HEADBAND · COMPANY CLAIM",
            band_led="FOCUSED ULTRASOUND · COMPANY CLAIM", head_xray="SCHEMATIC · AS DESCRIBED BY THE COMPANY",
            empty="PEER-REVIEWED PROOF: NONE YET", tools4="THE TOOLS ARE HERE", dark="AND THE SENDERS?", eye_end="WHILE YOUR EYES ARE CLOSED")
SKETCH = {"letter"}                                                  # the letter scene as a pencil drawing (V6)
EP.shots = [Shot(next(b for b in ORDER[::-1] if b in TL.T and TL.S(b) - .06 <= max(t0, .05)) if t0 > .05 else "cold",
                 n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""), credit=ANIM,
                 grade=(1.0, .05, 0)) for n, t0 in SHOTS if not n.startswith("map_")]

# ---- maps: where the tools come from (EOX Sentinel-2 cloudless 2016, CC BY 4.0) ------------------------------------
T_M0, T_M1 = dict(SHOTS)["map_mit"], dict(SHOTS)["hand"]
M_MIT = MapInsert(cam=[(0, -73.0, 42.6, 6.0), (T_M1 - T_M0, -71.09, 42.36, 10.2)],
                  marks=[dict(lon=-71.09, lat=42.36, t=.6, label="MIT · CAMBRIDGE, MA")], grade=(.95, .2, .15))
T_N0, T_N1 = dict(SHOTS)["map_nw"], dict(SHOTS)["phone"]
M_NW = MapInsert(cam=[(0, -88.6, 42.4, 6.0), (T_N1 - T_N0, -87.675, 42.056, 10.0)],
                 marks=[dict(lon=-87.675, lat=42.056, t=.5, label="NORTHWESTERN · EVANSTON")], grade=(.95, .2, .15))
EP.inserts = [(T_M0, T_M1, M_MIT, "IT STARTS AT MIT", MAPCREDIT), (T_N0, T_N1, M_NW, "FOUR YEARS LATER", MAPCREDIT)]
EP.payoff = (C["WHOGETS"] - .1, 1.18)
EP.hook_caption = dict(beat="cold", y=1000, size=112)


def bignum(img, t, t0, t1, text, sub="", y=640, size=260, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    soft_scrim(lay, y - 200, y + 200, a)
    s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=GOLD + (int(255 * a),), anchor="mm")
    img.paste(lay, (0, 0), lay)


M8 = Meter([dict(t=C["EIGHT"] - .1, to=8, dur=1.5, label="THE SOUNDSCAPE", unit="HOURS · ALL NIGHT LONG", fmt=lambda v: f"{v:.0f} H", gold=True, **{"from": 0})],
           t_hide=C["PUTAD"] - .45, y=300)
EP.counter_list = [(C["EIGHT"] - .1, 1.5, 8)]
PIN = Pin(EP, hook=(0.0, C["DREAMS0"] - .35, .5, .44, .075, .045), payoff=(C["EYES"] - .5, .5, .5, .27, .16), t_end=TL.total,
          hide=[(T_M0, T_M1), (T_N0, T_N1)])


def overlay(img, d, t):
    PIN.draw(img, t)
    # numbers as pictures: the year jumps, the week counts, the hours, the forty, the proof
    year_strip(img, t, C["S_AD"] - .05, C["FILM"] - .25, 2020, 2021, "ONE YEAR AFTER THE GLOVE", tween=1.0)
    year_strip(img, t, C["S_BAND"] - .05, C["HEADBAND"] - .2, 2021, 2026, "FIVE YEARS LATER", tween=1.2)
    if C["FEWER"] - .2 <= t < C["E_APP"] + .35:
        compare(img, d, t, C["FEWER"] - .2, (("BEFORE · LUCID DREAMS A WEEK", "0.74", WHITE),), y=330)
        compare(img, d, t, C["TWO"] - .35, (("WITH THE APP", "2.11", GOLD),), y=560)
    M8.draw(img, d, t)
    bignum(img, t, C["FORTY"] - .15, C["SIGNED"] - .3, "40", "SLEEP & DREAM SCIENTISTS (ABOUT)")
    paper_card(img, t, C["LAB"] - .9, C["S_APP"] - .15, "SCIENTIFIC REPORTS · MAY 2023 · HAAR HOROWITZ ET AL.",
               "Targeted dream incubation at sleep onset increases post-sleep creative performance", "creative performance",
               (C["TDI"] - .4, C["TDI"] + .3), foot="MIT MEDIA LAB · 49 ADULTS · PROMPT: “TREE”", y=420)
    paper_card(img, t, C["SIGNED"] - .2, C["PLAY"] - .35, "DREAM ENGINEERING · MIT PRESS · 7 JUNE 2021",
               "Advertising in Dreams is Coming: Now What?", "Now What?", (C["WARN"] - .3, C["WARN"] + .4),
               foot="STICKGOLD · ZADRA · HAAR HOROWITZ · ~40 SIGNATURES", y=420)
    if C["PROOF"] - .3 <= t < C["S_WHY"] - .05:
        compare(img, d, t, C["PROOF"] - .3, (("THE PROMISE", "LUCID ON DEMAND", WHITE),), y=330)
        compare(img, d, t, C["NONE"] - .25, (("INDEPENDENT PEER REVIEW", "NONE YET", MARK),), y=560)
EP.overlay = overlay

FX = [(0.05, whoosh(.4, .014), 0), (C["BEER"] - .05, thud(.22), 0), (C["DREAMS0"] - .1, boom(.25), 0), (C["SCIENCE"] - .1, tick(.012), .2),
      (C["CLOSED"] - .1, thud(.2), 0), (C["EARS"] - .15, whoosh(.4, .015), .3),
      (C["INTO"] - .3, whoosh(.35, .012), -.3), (C["OUTA"] - .1, tick(.012), .3), (C["WHO"] - .15, boom(.22), 0),
      (C["DRIFT"] - .1, tick(.012), 0), (C["VOICE"] - .1, whoosh(.3, .012), .2), (C["DREAMIT"] - .1, pop(.12), 0),
      (C["DOOR"] - .2, whoosh(.5, .016), 0), (C["STORIES"] - .1, pop(.12), 0), (C["SOUND"] - .1, tick(.012), .3),
      (C["TWO"] - .35, pop(.14), 0), (C["SO_GLOVE"] - .2, tick(.012), -.3), (C["SO_SOUND"] - .2, tick(.012), 0), (C["SO_APP"] - .2, tick(.012), .3),
      (C["BORROWED"] - .1, thud(.22), 0), (C["EIGHT"] - .1, tick(.012), 0), (C["PUTAD"] - .1, boom(.3), 0),
      (C["NORES"] - .05, thud(.2), 0), (C["BUSINESS"] - .3, pop(.16), 0), (C["FORTY"] - .15, thud(.22), 0),
      (C["HEADBAND"] - .2, whoosh(.4, .015), 0), (C["ULTRA"] - .2, tick(.012), 0), (C["AIMS"] - .1, whoosh(.3, .012), 0),
      (C["NONE"] - .25, thud(.25), 0), (C["W_GLOVE"] - .2, tick(.01), -.3), (C["W_SOUND"] - .2, tick(.01), -.1),
      (C["W_APP"] - .2, tick(.01), .1), (C["W_BAND"] - .2, tick(.01), .3), (C["WHOGETS"] - .2, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

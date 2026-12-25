"""NOT JUST YOU – No. 205 (DOKULONG, 22.12.2026): "The machine that prints chips" – how an EUV lithography machine is built and works.
Chris 22.12.2026: "Euv machine. Bitte dann ein Video welches Aufbau und Funktion spannend erklärt" (new model-building idea: explain
spectacular devices in 3D). Story: a laser hits a flying tin drop 50,000 times a second, hotter than the sun's surface (cold) → why a
tiny sun: the chip in your phone (stakes) → open it, follow the light → droplet generator → pancake + plasma → 13.5 nm EUV → vacuum,
mirrors only → mirror flatness: Germany-sized, 0.1 mm bump (key) → 100+ layers → reflective mask → wafer: 170+/h, ~10 bn transistors per
fingernail → size: bus, 100,000 parts, 40 containers → punchline. Plant "tin". The machine is an invented schematic, no real design, no logos."""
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
        self._cover_t = C["SUN"] + .9
        try: return super().make_cover(path, words, kicker)
        finally: self._cover_t = None







EP = AnimEpisode(TL, 205, "THE MACHINE THAT PRINTS CHIPS", order=ORDER, img_dir=os.path.join(HERE, "three"),
                 sources=("ASML · ZEISS SMT · World of Photonics (Messe München) · Deutscher Zukunftspreis 2020 ·",
                          "Reuters · igor'sLAB 2026 · invented schematic machine, not to scale"),
                 music=dict(bpm=66, root=2, prog="minor", audio="doku"),
                 cover=dict(words=["A TINY SUN", "INSIDE A MACHINE"], bait=["50,000 TIMES A SECOND"], kicker="The machine that prints chips"))
EP.accent = {"cold": ["hotter than the surface of the sun"], "stakes": ["your phone"], "question": ["follow the light"], "drop": ["seventy meters per second"],
             "pulse": ["plasma"], "light": ["thousands of times wider"], "vacuum": ["Only mirrors"], "mirror": ["a tenth of a millimeter"],
             "layers": ["more than a hundred"], "mask": ["blueprint"], "wafer": ["ten billion transistors"], "size": ["forty containers"],
             "why": ["exploding drop of tin"]}
TAGS = dict(shot="SCHEMATIC · SLOW MOTION", sun="SCHEMATIC · SLOW MOTION", tinysun="WHY?", phone="YOUR PHONE", open="THE MACHINE · SCHEMATIC", gen="STEP 1 · THE DROP",
            hair="SCALE", pancake="STEP 2 · PULSE ONE", plasma="PULSE TWO", euv="STEP 3 · THE LIGHT", scale="WAVELENGTH", air="STEP 4 · VACUUM",
            vac="ONLY MIRRORS", mirror="STEP 5 · THE MIRRORS", layers="100+ LAYERS", mask="STEP 6 · THE MASK", down="THE PATTERN",
            wafer="STEP 7 · THE WAFER", transistors="BILLIONS", bus="THE SIZE", ship="DELIVERY", why="WHY IT MATTERS", drop2="THE DROP",
            final="FROM TIN TO CHIP")
SKETCH = {"open"}
def beat_of(t0):
    b = "cold"
    for k in ORDER:
        if k in TL.T and TL.S(k) - .06 <= t0: b = k
    return b
EP.shots = [Shot(beat_of(t0), n + ("@sketch" if n in SKETCH else ""), (.5, .5, 1), (.5, .5, 1), start=t0, tag=TAGS.get(n, ""),
                 credit=ANIM, grade=(1.0, .0, 0)) for n, t0 in SHOTS if not n.startswith("map_")]
SH = dict(SHOTS); nxt = {n: SHOTS[i + 1][1] for i, (n, _) in enumerate(SHOTS[:-1])}
t0m, t1m = SH["map_de"], nxt["map_de"]
EP.inserts = [(t0m, t1m, MapInsert(cam=[(0, 10.4, 51.2, 5.2), (t1m - t0m, 10.4, 51.2, 5.8)],
               marks=[dict(lon=10.4, lat=51.2, t=.5, label="MIRROR = GERMANY")], grade=(.95, .2, .15)), "IF THE MIRROR WERE GERMANY", MAPCREDIT)]
EP.payoff = (C["TENTH"] - .3, 1.1)
EP.hook_caption = dict(beat="cold", y=1330, size=104)

def bignum(img, t, t0, t1, text, sub="", y=640, size=240, col=(26, 34, 56)):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); a = k * clamp((t1 - t) / .25)
    s = int(size * (1.2 - .2 * k))   # light look: no dark band
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * a),), anchor="mm")
    if sub: d.text((W // 2, y + size * .62), sub, font=F(MONO, 36), fill=(200, 80, 20, int(255 * a)), anchor="mm")
    img.paste(lay, (0, 0), lay)




def navy_card(img, t, t0, t1, box):
    if not (t0 <= t < t1): return
    kk = ease(clamp((t - t0) / .3)) * clamp((t1 - t) / .25)
    lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).rounded_rectangle(box, 36, fill=(26, 34, 56, int(235 * kk))); img.paste(lay, (0, 0), lay)

def overlay(img, d, t):
    bignum(img, t, -.4, C["HOTTER"] - .3, "50,000×", "LASER HITS / SECOND · EACH HOTTER THAN THE SUN", y=470, size=200)
    bignum(img, t, C["HOTTER"] - .3, C["E_COLD"] + .3, "HOTTER", "THAN THE SURFACE OF THE SUN", y=470, size=200, col=(230, 81, 0))
    if C["TENTH"] - .2 <= t < C["E_MIRROR"] + .6:
        kk = ease(clamp((t - C["TENTH"] + .2) / .3)) * clamp((C["E_MIRROR"] + .6 - t) / .25)
        lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).rounded_rectangle((60, 540, W - 60, 880), 36, fill=(26, 34, 56, int(235 * kk))); img.paste(lay, (0, 0), lay)
    bignum(img, t, C["TENTH"] - .2, C["E_MIRROR"] + .6, "0.1 MM", "BIGGEST BUMP · MIRROR AS BIG AS GERMANY", y=680, col=WHITE)
    if C["NM"] - .2 <= t < C["E_LIGHT"] + .5:
        kk = ease(clamp((t - C["NM"] + .2) / .35)) * clamp((C["E_LIGHT"] + .5 - t) / .25)
        lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).rounded_rectangle((36, 720, W - 36, 1150), 36, fill=(26, 34, 56, int(235 * kk))); img.paste(lay, (0, 0), lay)
        compare(img, d, t, C["NM"] - .2, (("WAVELENGTH · EUV LIGHT", "13.5 NANOMETERS", (181, 124, 255)), ("A HUMAN HAIR", "~80,000 NANOMETERS WIDE", WHITE)), y=760)
    paper_card(img, t, C["S_LAYERS"] + .2, C["E_LAYERS"] + .3, "DEUTSCHER ZUKUNFTSPREIS · 2020 · GERMAN FUTURE PRIZE",
               "EUV Lithography – New Light for the Digital Age", "New Light", (C["HUNDRED"], C["TUNED"]),
               foot="AWARD FOR THE OPTICS AND LIGHT SOURCE", y=640)
    navy_card(img, t, C["SHIP"] - .1, C["E_SIZE"] + .4, (100, 330, 980, 1060))
    glass_grid(img, t, [(C["SHIP"] - .1, 40, "1 machine ships in 40 containers"), (C["TRUCKS"] - .1, 40, "+ 20 trucks"),
                        (C["PLANES"] - .1, 40, "+ 3 cargo planes")], C["E_SIZE"] + .4, box=(140, 420, 940, 1000), icon="dot")
    navy_card(img, t, C["W170"] - .1, C["BILLION"] - .3, (100, 290, 980, 1060))
    glass_grid(img, t, [(C["W170"] - .1, 170, "170+ wafers through one machine · every hour"), (C["W170"] + 1.2, 170, "each wafer: hundreds of chips")],
               C["BILLION"] - .3, box=(140, 380, 940, 1000), icon="dot")
EP.overlay = overlay

FX = [(0.05, whoosh(.5, .016), 0), (C["LASER"] - .2, tick(.012), 0), (C["F50"] - .2, pop(.12), 0), (C["SUN"] - .25, boom(.3), 0),
      (C["TINYSUN"] - .2, thud(.2), 0), (C["PHONE"] - .2, pop(.12), 0), (C["OPEN"] - .3, whoosh(.4, .014), 0), (C["FOLLOW"] - .2, tick(.012), 0),
      (C["GEN"] - .2, tick(.012), 0), (C["M70"] - .2, pop(.12), 0), (C["PANCAKE"] - .2, pop(.12), 0), (C["PLASMA"] - .25, boom(.3), 0),
      (C["DEG"] - .2, tick(.012), 0), (C["NM"] - .2, pop(.12), 0), (C["WIDER"] - .2, tick(.012), 0), (C["VAC"] - .25, thud(.22), 0),
      (C["MIRRORS"] - .2, pop(.12), 0), (C["GERMANY"] - .3, whoosh(.4, .014), 0), (C["TENTH"] - .3, boom(.34), 0), (C["HUNDRED"] - .2, pop(.12), 0),
      (C["MASKW"] - .2, tick(.012), 0), (C["WAFERW"] - .2, tick(.012), 0), (C["W170"] - .2, pop(.12), 0), (C["BILLION"] - .25, thud(.22), 0),
      (C["BUS"] - .2, tick(.012), 0), (C["CONT"] - .2, pop(.12), 0), (C["PLANES"] - .2, tick(.012), 0), (C["EXPLODE"] - .25, boom(.32), 0),
      (C["HOLDING"] - .2, pop(.12), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

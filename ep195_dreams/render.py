"""NOT JUST YOU – No. 195 (DOKULONG, 07.12.2026): "Inside the dream", part 1 – messages into and out of dreams.
Format dokulong (Chris 07.12.2026, reference: @jimswormhole DMT reel, 131 s): deep topic, real researchers, a concrete test,
an open question as cliffhanger.
Story: REMspace claims two people in two homes exchanged a word in lucid dreams (2024, press release, not replicated) →
the trick: in REM sleep the body is paralysed except the eyes → Hull, 12 April 1975, 8:07: Keith Hearne / Alan Worsley,
the first signal out of a dream → Stanford, early 1978: LaBerge → 2021: four labs (USA, France, Germany, Netherlands) talk
INTO dreams: "eight minus six" answered with the eyes, 29 correct answers from 6 dreamers (Konkoly et al., Current Biology)
→ REMspace: server plays an invented word ("Zhilak", Remmyo) to the first lucid dreamer, plays his reply to a second →
the company's own journal paper (IJODR 2026) only shows dreamer ↔ machine, in 6 of 18 lucid dreams; nobody has repeated it
→ "who else is listening?"
Pictures: public-domain paintings (Leighton, Goya, Fuseli, Rousseau, Redon, Gimeno), Winsor McCay's Little Nemo, the 1906
film "Dream of a Rarebit Fiend", a 1910s switchboard (illustrative), EOX maps. The gold element over all pictures: an
eye-signal trace (EOG) that zigzags whenever a message crosses the wall of sleep (schematic)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
from board import VideoInsert, insert_fx
from maps import MapInsert, CREDIT as MAPCREDIT
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img"); VID = os.path.join(HERE, "vid")
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "out": .4, "stanford": .3, "but": .3, "count": .3, "awake": .6,
                                    "bold": .3, "claim": .85, "word": .3, "doubt": .6, "why": .25}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "trick", "first", "out", "stanford", "but", "math", "count", "awake", "bold", "claim", "word", "doubt", "why", "end"]
num = lambda v: f"{v:,.0f}"
PD = "PUBLIC DOMAIN"
CR = dict(
    june="FLAMING JUNE · FREDERIC LEIGHTON, 1895 · " + PD,
    goya="THE SLEEP OF REASON · FRANCISCO GOYA, 1799 · " + PD,
    nightmare="THE NIGHTMARE · HENRY FUSELI, 1781 · " + PD,
    gypsy="THE SLEEPING GYPSY · HENRI ROUSSEAU, 1897 · " + PD,
    redon="THE EYE, LIKE A STRANGE BALLOON · ODILON REDON, 1882 · " + PD,
    rousseau="THE DREAM · HENRI ROUSSEAU, 1910 · " + PD,
    nemo="LITTLE NEMO IN SLUMBERLAND · WINSOR McCAY, 1907 · " + PD,
    nemobed="LITTLE NEMO, THE WALKING BED · WINSOR McCAY, 1908 · " + PD,
    phones="TELEPHONE OPERATORS · BAIN NEWS SERVICE, c. 1910s · " + PD + " · ILLUSTRATIVE")
FILM = "DREAM OF A RAREBIT FIEND · EDWIN S. PORTER, 1906 · " + PD
EP = DokuEpisode(TL, 195, "INSIDE THE DREAM", order=ORDER, img_dir=IMG, credits=os.path.join(IMG, "credits.json"),
                 sources=("Konkoly et al., Current Biology (2021) ·", "Hearne (1975) · REMspace / IJODR (2026)"),
                 music=dict(bpm=58, root=9, prog="minor", audio="doku"),
                 cover=dict(words=["A MESSAGE", "FROM INSIDE", "A DREAM?"], bait=["29 ANSWERS. ONE CLAIM."], kicker="Inside the dream · Part 1"))
EP.accent = {"cold": ["word", "claims"], "stakes": ["private"], "trick": ["eyes"], "first": ["left and right"], "out": ["out of a dream"],
             "stanford": ["data"], "but": ["in"], "math": ["Two"], "count": ["twenty-nine"], "awake": ["never woke up"],
             "bold": ["two dreamers"], "claim": ["another home"], "word": ["Zhilak"], "doubt": ["own report"], "why": ["listening"]}

# ---- cut-aways: maps (Hull, Stanford, the European labs, California) and the 1906 dream film ----------------------
T_HU0, T_HU1 = S("first") - .05, cue("first", "lucid") - .1
M_HULL = MapInsert(cam=[(0, -1.5, 54.6, 5.6), (T_HU1 - T_HU0, -0.37, 53.77, 9.4)],
                   marks=[dict(lon=-0.37, lat=53.77, t=.5, label="HULL UNIVERSITY · 1975")], grade=(.95, .2, .15))
T_ST0, T_ST1 = S("stanford") - .05, cue("stanford", "Lucid") - .15
M_STAN = MapInsert(cam=[(0, -121.0, 38.4, 5.8), (T_ST1 - T_ST0, -122.17, 37.43, 9.2)],
                   marks=[dict(lon=-122.17, lat=37.43, t=.5, label="STANFORD · 1978")], grade=(.95, .2, .15))
T_EU0, T_EU1 = cue("but", "Then") - .15, E("but") + .25
M_EU = MapInsert(cam=[(0, 4.5, 50.6, 4.6), (T_EU1 - T_EU0, 5.2, 50.4, 5.3)],
                 marks=[dict(lon=2.35, lat=48.85, t=.3, label="PARIS"), dict(lon=8.05, lat=52.28, t=.6, label="OSNABRÜCK"),
                        dict(lon=5.86, lat=51.84, t=.9, label="NIJMEGEN")], grade=(.95, .2, .15))
T_CA0, T_CA1 = cue("bold", "California") - .2, cue("bold", "connect") - .15
M_CAL = MapInsert(cam=[(0, -121.0, 38.6, 6.0), (T_CA1 - T_CA0, -122.23, 37.49, 9.0)],
                  marks=[dict(lon=-122.23, lat=37.49, t=.4, label="REDWOOD CITY · 2024")], grade=(.95, .2, .15))
T_F0, T_F1 = cue("claim", "recorded") - .1, cue("claim", "Later") - .1
CROP = "310:240:58:0"
F_BED = VideoInsert(os.path.join(VID, "rarebit.mp4"), 296, T_F1 - T_F0 + .4, os.path.join(VID, "cache", "bed"), sepia=.35, crop=CROP)
T_G0, T_G1 = cue("trick", "When") - .1, cue("trick", "paralysed") + .4
F_ROOM = VideoInsert(os.path.join(VID, "rarebit.mp4"), 196, T_G1 - T_G0 + .4, os.path.join(VID, "cache", "room"), sepia=.35, crop=CROP)

EP.shots = [
    Shot("cold", "june", (.46, .34, 1.55), (.46, .32, 1.75), start=0, tag="A DREAMER", grade=(.95, .3, .1), credit=CR["june"]),
    Shot("cold", "goya", (.5, .62, 1.15), (.5, .6, 1.35), start=cue("cold", "different") - .15, tag="ANOTHER DREAMER · ANOTHER HOME", grade=(.95, .25, .3), credit=CR["goya"]),
    Shot("cold", "june@lines", (.46, .33, 1.6), (.46, .32, 1.8), start=cue("cold", "company") - .2, tag="A COMPANY'S CLAIM", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["june"]),
    Shot("stakes", "nightmare", (.55, .45, 1.2), (.5, .45, 1.4), tag="YOUR DREAMS", grade=(.95, .25, .2), credit=CR["nightmare"]),
    Shot("stakes", "nightmare@sketch", (.42, .52, 1.3), (.42, .5, 1.45), start=cue("stakes", "Not") - .15, tag="NOT EVEN YOURS?", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["nightmare"]),
    Shot("trick", "gypsy", (.3, .72, 1.3), (.33, .7, 1.5), tag="REM SLEEP", grade=(.95, .25, .2), credit=CR["gypsy"]),
    Shot("trick", "redon", (.5, .3, 1.2), (.5, .28, 1.45), start=cue("trick", "Except") - .15, tag="EXCEPT THE EYES", grade=(.95, .2, .3), credit=CR["redon"]),
    Shot("first", "goya@sketch", (.5, .62, 1.2), (.5, .6, 1.35), start=cue("first", "lucid") - .1, tag="A LUCID DREAMER", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["goya"]),
    Shot("first", "redon@sketch", (.5, .3, 1.15), (.5, .3, 1.3), start=cue("first", "left") - .2, tag="THE DEAL: A SET PATTERN", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["redon"]),
    Shot("out", "gypsy@lines", (.3, .72, 1.35), (.3, .7, 1.5), tag="HULL · 12 APRIL 1975 · 8:07", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["gypsy"]),
    Shot("out", "rousseau", (.3, .5, 1.25), (.35, .48, 1.45), start=cue("out", "first") - .2, tag="THE FIRST MESSAGE OUT", grade=(.95, .25, .2), credit=CR["rousseau"]),
    Shot("stanford", "nemo", (.5, .25, 1.2), (.5, .3, 1.35), start=T_ST1 - .05, tag="1978 · DREAMS BECOME DATA", grade=(.95, .2, .2), credit=CR["nemo"]),
    Shot("but", "nemobed", (.5, .45, 1.15), (.5, .42, 1.3), tag="BUT: NOTHING GOING IN", grade=(.95, .2, .2), credit=CR["nemobed"]),
    Shot("math", "rousseau@sketch", (.3, .5, 1.3), (.3, .48, 1.45), tag="2021 · A DREAMER IN THE LAB", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["rousseau"]),
    Shot("math", "redon", (.5, .32, 1.35), (.5, .3, 1.55), start=cue("math", "eyes") - .2, tag="THE ANSWER: WITH THE EYES", grade=(.95, .2, .3), credit=CR["redon"]),
    Shot("count", "nemobed@sketch", (.5, .45, 1.15), (.5, .42, 1.3), tag="FOUR LABS · 36 SLEEPERS", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["nemobed"]),
    Shot("awake", "nightmare@lines", (.5, .5, 1.2), (.5, .5, 1.35), tag="STILL IN REM SLEEP", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["nightmare"]),
    Shot("bold", "phones", (.5, .5, 1.2), (.55, .5, 1.35), start=T_CA1 - .05, tag="CONNECT TWO DREAMERS · ILLUSTRATIVE", grade=(.95, .2, .35), credit=CR["phones"]),
    Shot("claim", "goya", (.5, .55, 1.3), (.5, .52, 1.5), tag="DREAMER ONE GOES LUCID", grade=(.95, .25, .3), credit=CR["goya"]),
    Shot("claim", "june@sketch", (.46, .33, 1.45), (.46, .32, 1.6), start=T_F1 - .05, tag="DREAMER TWO · ANOTHER HOME", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["june"]),
    Shot("word", "nemo@lines", (.5, .3, 1.25), (.5, .32, 1.4), tag="REMMYO · AN INVENTED LANGUAGE", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["nemo"]),
    Shot("word", "nemobed@lines", (.5, .4, 1.25), (.5, .42, 1.4), start=cue("word", "nothing") - .15, tag="MEANINGLESS ON PURPOSE", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["nemobed"]),
    Shot("doubt", "phones@sketch", (.5, .5, 1.2), (.5, .5, 1.3), tag="THE COMPANY'S OWN REPORT", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["phones"]),
    Shot("doubt", "nemobed", (.5, .35, 1.3), (.5, .4, 1.45), start=cue("doubt", "journal") - .2, tag="DREAMER TO MACHINE · 1 IN 3", grade=(.95, .2, .2), credit=CR["nemobed"]),
    Shot("doubt", "rousseau@lines", (.35, .5, 1.25), (.35, .48, 1.4), start=cue("doubt", "No") - .15, tag="NOT REPEATED BY ANYONE ELSE", grade=(1.0, .1, 0), credit="DRAWING AFTER: " + CR["rousseau"]),
    Shot("why", "june", (.46, .32, 1.15), (.47, .36, 1.02), tag="WHO ELSE IS LISTENING?", grade=(.95, .3, .1), credit=CR["june"]),
]
EP.inserts = [(T_G0, T_G1, F_ROOM, "THE BODY SLEEPS · FILM 1906", FILM),
              (T_HU0, T_HU1, M_HULL, "A BRITISH SLEEP LAB", MAPCREDIT),
              (T_ST0, T_ST1, M_STAN, "THREE YEARS LATER", MAPCREDIT),
              (T_EU0, T_EU1, M_EU, "FOUR LABS · FOUR COUNTRIES · + CHICAGO", MAPCREDIT),
              (T_CA0, T_CA1, M_CAL, "A CALIFORNIA STARTUP", MAPCREDIT),
              (T_F0, T_F1, F_BED, "INSIDE THE DREAM · ILLUSTRATIVE", FILM)]
EP.payoff = (S("why") + .1, 1.22)
EP.hook_caption = dict(beat="cold", y=960, size=120)

# ---- the gold element: an eye-signal trace (EOG) across all pictures; it zigzags when a message crosses the wall of sleep
BURSTS = [(cue("cold", "word") - .1, 2), (cue("out", "pen") - .1, 4), (cue("stanford", "signal") - .1, 4),
          (cue("math", "left") - .1, 2), (cue("claim", "reply") - .1, 2), (cue("why", "door") - .1, 2)]
def eog(tau):
    v = .06 * math.sin(tau * 9.1) + .04 * math.sin(tau * 23.7 + 1.3)
    for t0, n in BURSTS:
        u = tau - t0
        if 0 <= u < n * .38: v += .95 * (1 if (u / .19) % 2 < 1 else -1) * min(1, u / .05, (n * .38 - u) / .05)
    return v
def trace(img, t):
    if t < .2 or t >= S("why") + 1.2: return
    tg = gfx_t(t); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    x0, x1, yc, amp, span = 120, 960, 1225, 34, 3.2
    pts = [(x0 + (x1 - x0) * i / 160, yc - amp * eog(tg - span + span * i / 160)) for i in range(161)]
    d.line([(x0, yc), (x1, yc)], fill=GOLD_D + (90,), width=2)
    d.line(pts, fill=GOLD + (235,), width=5, joint="curve")
    d.ellipse([x1 - 9, pts[-1][1] - 9, x1 + 9, pts[-1][1] + 9], fill=GOLD + (255,))
    d.text((x0, yc - 70), "EYE SIGNAL · SCHEMATIC", font=F(MONO, 26), fill=GOLD + (200,))
    img.paste(lay, (0, 0), lay)

def bignum(img, t, t0, t1, text, y=700, size=190, col=WHITE):
    if not (t0 <= t < t1): return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); k = ease(clamp((t - t0) / .3)); s = int(size * (1.2 - .2 * k))
    d.text((W // 2, y), text, font=F(BLK, s), fill=col + (int(255 * k),), anchor="mm")
    img.paste(lay, (0, 0), lay)

M = Meter([dict(t=cue("count", "twenty-nine") - .25, to=29, dur=.9, label="ANSWERED FROM INSIDE A DREAM", unit="CORRECT ANSWERS", fmt=num, **{"from": 0})],
          t_hide=E("count") + .2)
EP.counter_list = [(cue("count", "twenty-nine") - .25, .9, 29)]
PIN = Pin(EP, hook=(0.0, cue("cold", "different") - .2, .455, .318, .05, .04), payoff=(S("why") + .35, .455, .318, .05, .04), t_end=TL.total)
def overlay(img, d, t):
    PIN.draw(img, t)
    trace(img, t)
    year_strip(img, t, cue("out", "seven") - .3, cue("out", "first") - .3, 1974, 1975, "THE FIRST SIGNAL OUT", tween=.9)
    year_strip(img, t, cue("stanford", "Three") - .2, T_ST1 - .2, 1975, 1978, "THREE YEARS LATER", tween=1.0)
    year_strip(img, t, S("but") + .1, T_EU0 - .1, 1978, 2021, "AND NOTHING GOING IN", tween=1.6)
    bignum(img, t, cue("math", "eight") - .15, cue("math", "eyes") - .2, "8 − 6 = ?".replace("−", "-"))
    bignum(img, t, cue("math", "Two") - .15, E("math") + .3, "2", size=300, col=GOLD)
    glass_grid(img, t, [(S("count") + .05, 36, "sleepers tested"), (cue("count", "answered") - .2, 6, "dreamers answered")],
               cue("count", "twenty-nine") - .3, box=(140, 420, 940, 1100), icon="dot", new_from=None)
    if t < E("count") + .2: M.draw(img, d, t)
    paper_card(img, t, S("awake") + .15, E("awake") + .4, "CURRENT BIOLOGY · 2021 · KONKOLY ET AL.",
               "Real-time dialogue between experimenters and dreamers during REM sleep", "dreamers during REM sleep",
               (cue("awake", "inside") - .5, cue("awake", "inside") + .2), foot="FOUR LABS · USA · FRANCE · GERMANY · NETHERLANDS", y=420)
    bignum(img, t, cue("word", "Zhilak") - .15, cue("word", "point") + .5, "ZHILAK", y=760, size=170, col=GOLD)
    paper_card(img, t, S("doubt") + .1, cue("doubt", "No") - .1, "INTERNATIONAL JOURNAL OF DREAM RESEARCH · 2026",
               "Server-Human Communication in Lucid Dreams", "Server-Human", (cue("doubt", "machine") - .4, cue("doubt", "machine") + .2),
               foot="REMSPACE TEAM · 6 OF 18 LUCID DREAMS", y=420)
    if t < S("why") + .2: compare(img, d, t, cue("doubt", "No") - .1, (("THE CLAIM", "DREAM TO DREAM", WHITE), ("THE PAPER", "DREAM TO MACHINE", GOLD)), y=560)
EP.overlay = overlay
FX = [(0.05, whoosh(.4, .014), 0), (cue("cold", "different") - .15, thud(.2), 0), (cue("cold", "word") - .1, tick(.012), .2),
      (cue("cold", "claims") - .05, thud(.22), 0), (cue("trick", "Except") - .1, whoosh(.4, .015), 0),
      (cue("out", "pen") - .1, tick(.012), -.2), (cue("out", "first") - .1, boom(.25), 0),
      (cue("math", "Two") - .1, pop(.14), 0), (cue("count", "twenty-nine") - .2, tick(.01), .2),
      (cue("bold", "boldest") - .1, whoosh(.5, .016), 0), (cue("claim", "woman") - .1, thud(.22), 0),
      (cue("word", "Zhilak") - .1, boom(.25), 0), (cue("doubt", "No") - .1, thud(.25), 0), (S("why") - .05, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

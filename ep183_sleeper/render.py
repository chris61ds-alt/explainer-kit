"""NOT JUST YOU – No. 183 (MYSTERY, 29.11.2026): Karolina Olsson, "the sleeper of Oknö". 22 Feb 1876, aged 14, goes to bed
with a toothache and "sleeps" until 3 Apr 1908 (32 years); two glasses of milk a day; 1892 electric treatment in Oskarshamn;
woke unable to recognise her brothers but able to read and write; Stockholm: mind intact, at 46 looked about 25; Dr Frödeström
(1912) suspected she had woken at times and hid; died 1950. First file under the expert rules X1–X8 (28.11.2026).
First 3 s: Sentinel-2 flight onto the Swedish coast, hook title "32 YEARS ASLEEP?", counter YEARS ASLEEP 0 → 32."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
from board import Board, BoardInsert, VideoInsert, desk, fit, check_frame, insert_fx, title_card
from maps import MapInsert, CREDIT as MAPCREDIT
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img"); VID = os.path.join(HERE, "vid")
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "back": .3, "but": .85, "news": .3, "turn": .85, "today": .3, "why": .25}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "but", "news", "turn", "today", "why", "end"]
num = lambda v: f"{v:,.0f}"
DN = "KAROLINA OLSSON · DAGENS NYHETER, 1908 · PUBLIC DOMAIN"
PL = "LA DORMEUSE D'OKNÖ · NOUVELLE ICONOGRAPHIE DE LA SALPÊTRIÈRE, 1912 · PUBLIC DOMAIN"
EP = DokuEpisode(TL, 183, "THE SLEEPER", order=ORDER, img_dir=IMG, credits=os.path.join(IMG, "credits.json"),
                 sources=("Holmstedt et al., Soverskan på Oknö (1963) ·", "Nouv. Iconographie de la Salpêtrière (1912)"),
                 music=dict(bpm=60, root=2, prog="minor", audio="doku"),
                 cover=dict(words=["SHE SLEPT", "FOR 32 YEARS", "OR DID SHE?"], kicker="Sweden, 1876."))
EP.accent = {"cold": ["toothache"], "stakes": ["asleep", "forty-six"], "back": ["witchcraft", "milk"], "but": ["read and write", "twenty-five"],
             "news": ["went into hiding"], "turn": ["hiding"], "today": ["for sure"], "why": ["never explained"]}

# ---- cut-aways: flight onto the Swedish coast, the world she missed (films 1897), a typed case card, the 1912 paper ----
OKNO = (16.49, 57.02)
T_MA, T_MB = S("back") - .05, cue("back", "parents") - .15
M1 = MapInsert(cam=[(0, 15.2, 57.6, 7.2), (T_MB - T_MA, OKNO[0], OKNO[1], 10.6)],
               marks=[dict(lon=OKNO[0], lat=OKNO[1], t=.4, label="OKNÖ · SWEDEN")],
               grade=(1.0, .15, .1))
T_F0, T_F1 = cue("stakes", "opened") - .15, cue("stakes", "name") - .2
T_C0, T_C1 = cue("back", "mother") - .15, cue("back", "Doctors") - .25
DK = Board(IMG, bg=desk(3600, 6000), size=(3600, 6000))
DK.card("case", ["CASE: KAROLINA OLSSON, 14", "1876: 'ASLEEP'", "FOOD: 2 GLASSES OF MILK A DAY", "FOR: DECADES"], 1800, 3000, 1500, -1, tilt=-1.5,
        marks=[(2, "2 GLASSES OF MILK", cue("back", "milk") - T_C0, cue("back", "milk") - T_C0 + .5, "underline")], size=70)
for it in DK.items.values(): it.pin = False
DK.cam = [fit(DK, ["case"], 0, pad=120), fit(DK, ["case"], T_C1 - T_C0, pad=60)]
for tt in (0, T_C1 - T_C0): assert not check_frame(DK, tt, ["case"]), "desk items not fully visible"
T_V0, T_V1 = cue("but", "Doctors") - .15, cue("but", "intact") - .2
EP.shots = [
    Shot("cold", "plate", (.555, .44, 1.4), (.555, .42, 1.55), start=0, tag="SWEDEN · 1876", grade=(.95, .25, .2), credit=PL),
    Shot("stakes", "karolina", (.45, .48, 1.15), (.40, .46, 1.45), tag="KAROLINA OLSSON · 1861–1950", grade=(.95, .2, .1), credit=DN),
    Shot("stakes", "tram1908", (.35, .55, 1.1), (.40, .52, 1.25), start=T_F1 - .1, tag="1908 · THE WORLD SHE WOKE INTO", grade=(.95, .25, .3),
         credit="TRAM, STOCKHOLM 1908 · UNKNOWN PHOTOGRAPHER · PUBLIC DOMAIN"),
    Shot("back", "monsteras", (.45, .55, 1.1), (.55, .52, 1.3), tag="MÖNSTERÅS · NEAR OKNÖ", grade=(.95, .25, .4),
         credit="MÖNSTERÅS, 1905 · UNKNOWN PHOTOGRAPHER · PUBLIC DOMAIN"),
    Shot("back", "witches", (.5, .45, 1.55), (.5, .40, 1.7), start=cue("back", "witchcraft") - .3, tag="A CURSE?", mode="card", grade=(.95, .25, .5),
         credit="BLOCKES-BERGES VERRICHTUNG · J. PRAETORIUS, 1668 · PUBLIC DOMAIN"),
    Shot("back", "plate@sketch", (.5, .42, 1.05), (.52, .40, 1.18), start=cue("back", "mother") - .2, tag="FED BY HER MOTHER", grade=(1.0, .1, 0),
         credit="DRAWING AFTER: LA DORMEUSE D'OKNÖ, 1912 · PUBLIC DOMAIN"),
    Shot("back", "electro", (.36, .55, 1.15), (.38, .58, 1.35), start=cue("back", "Doctors") - .2, tag="1892 · ELECTRIC TREATMENT", grade=(.95, .25, .4),
         credit="MAGNETO-ELECTRIC MACHINE, 19TH C. · SIMON SPEED · PUBLIC DOMAIN · ILLUSTRATIVE"),
    Shot("but", "karolina", (.42, .48, 1.2), (.46, .46, 1.5), tag="APRIL 1908 · AWAKE", grade=(.95, .2, .1), credit=DN),
    Shot("but", "interior1908", (.40, .55, 1.15), (.48, .52, 1.3), start=cue("but", "know") - .2, tag="A HOME SHE NO LONGER KNEW", grade=(.95, .25, .4),
         credit="INTERIOR, STOCKHOLM 1908 · LARSSONS ATELJÉ · PUBLIC DOMAIN · ILLUSTRATIVE"),
    Shot("but", "plate@sketch", (.55, .40, 1.25), (.55, .38, 1.4), start=T_V1 - .1, tag="AT 46 · LOOKED ABOUT 25", grade=(1.0, .1, 0),
         credit="DRAWING AFTER: LA DORMEUSE D'OKNÖ, 1912 · PUBLIC DOMAIN"),
    Shot("news", "oskarshamn", (.45, .5, 1.15), (.55, .48, 1.32), tag="1908 · THE PRESS ARRIVES", grade=(.95, .25, .4),
         credit="KÖPMANGATAN, OSKARSHAMN · UNKNOWN PHOTOGRAPHER · PUBLIC DOMAIN"),
    Shot("turn", "ward1894", (.45, .55, 1.15), (.55, .52, 1.3), tag="A PSYCHIATRIST LOOKS AGAIN", grade=(.95, .25, .4), credit="HOSPITAL WARD, STOCKHOLM · XYLOGRAPH 1894 · PUBLIC DOMAIN · ILLUSTRATIVE"),
    Shot("turn", "plate@lines", (.55, .42, 1.2), (.55, .40, 1.35), start=cue("turn", "Others") - .2, tag="HER MOTHER'S HELP?", grade=(1.0, .1, 0),
         credit="DRAWING AFTER: LA DORMEUSE D'OKNÖ, 1912 · PUBLIC DOMAIN"),
    Shot("today", "monsteras", (.60, .50, 1.3), (.62, .48, 1.45), tag="OKNÖ · UNSOLVED", grade=(.95, .25, .4),
         credit="MÖNSTERÅS, 1905 · UNKNOWN PHOTOGRAPHER · PUBLIC DOMAIN"),
    Shot("why", "plate", (.52, .48, 1.0), (.53, .46, 1.08), tag="ASLEEP · OR HIDING?", grade=(1.05, .25, .2), credit=PL),
]
EP.inserts = [(T_MA, T_MB, M1, "A FISHING FAMILY", MAPCREDIT),
              (T_F0, T_F1, VideoInsert(os.path.join(VID, "parislepontneuf.mp4"), 6, T_F1 - T_F0 + .4, os.path.join(VID, "cache", "pont"), sepia=.5),
               "THE WORLD SHE MISSED · FILM 1897", "PARIS, LE PONT-NEUF · LUMIÈRE, 1897 · PUBLIC DOMAIN"),
              (T_V0, T_V1, VideoInsert(os.path.join(VID, "fastmail.mp4"), 22.5, T_V1 - T_V0 + .4, os.path.join(VID, "cache", "fm"), sepia=.4, crop="464:352:8:4"),
               "1908 · TO STOCKHOLM · ILLUSTRATIVE", "FAST MAIL, NORTHERN PACIFIC R.R. · EDISON, 1897 · PUBLIC DOMAIN")]
EP.payoff = (S("why") + .1, 1.22)
EP.hook_caption = dict(beat="cold", y=960, size=120)
M = Meter([dict(t=cue("stakes", "forty-six") - .25, to=46, dur=.8, label="WHEN SHE WOKE", unit="YEARS OLD", fmt=num, **{"from": 14}),
           dict(t=cue("but", "twenty-five") - .25, to=25, dur=.6, label="AT 46 SHE LOOKED", unit="ABOUT 25", fmt=num, **{"from": 46})],
          t_hide=E("but") + .2,
          off=[(E("stakes") + .2, cue("but", "twenty-five") - .4)])
EP.counter_list = [(cue("stakes", "forty-six") - .25, .8, 46), (cue("but", "twenty-five") - .25, .6, 25)]
PIN = Pin(EP, hook=(0.0, E("cold") + .05, .556, .375, .05, .055), payoff=(S("why") + .35, .556, .375, .05, .055), t_end=TL.total)
def overlay(img, d, t):
    PIN.draw(img, t)
    T_Y0 = cue("stakes", "Thirty-two") - .15
    year_strip(img, t, T_Y0, cue("stakes", "Imagine") - .1, 1876, 1908, "YEARS ASLEEP", tween=1.3)
    glass_grid(img, t, [(cue("back", "milk") - .5, 2, "glasses of milk a day"), (cue("back", "decades") - .4, 730, "one year"),
                        (cue("back", "decades") + .6, 23360, "32 years")], cue("back", "Doctors") - .25, box=(140, 700, 940, 1230))
    if not (T_V0 - .2 <= t < T_V1 + .2 or t < cue("stakes", "Imagine")): M.draw(img, d, t)
    paper_card(img, t, S("turn") + .2, E("turn") + .3, "NOUVELLE ICONOGRAPHIE DE LA SALPÊTRIÈRE · 1912",
               "La Dormeuse d'Oknö", "Dormeuse", (cue("turn", "hiding") - .3, cue("turn", "hiding") + .2), foot="DR FRÖDESTRÖM", y=380)
    compare(img, d, t, S("why") - .05, (("THE LEGEND", "32 YEARS ASLEEP", WHITE), ("THE DOUBT", "HIDING?", GOLD)), y=850)
EP.overlay = overlay
FX = [(0.05, whoosh(.4, .014), 0), (cue("cold", "nineteen") - .05, thud(.22), 0), (cue("stakes", "Thirty-two") - .1, tick(.012), -.3), (cue("cold", "toothache") - .05, thud(.18), 0), (cue("stakes", "opened") - .2, whoosh(.5, .016), 0),
      (cue("back", "witchcraft") - .1, whoosh(.5, .018), 0), (cue("back", "electric") - .05, tick(.01), .1), (cue("back", "Nothing") - .05, thud(.25), 0),
      (cue("but", "awake") - .05, pop(.12), 0), (cue("but", "twenty-five") - .05, tick(.01), .2),
      (cue("turn", "hiding") - .05, thud(.22), 0), (cue("news", "Reporters") - .05, whoosh(.35, .014), 0), (S("why") - .05, boom(.35), 0)] + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 172 (MYSTERY, 26.11.2026): the walking moai. Nearly 1,000 moai, largest ~74 t; the Rapa Nui say they
walked; 2012: 18 people, three ropes, a 3-m ~4.35-t replica, 100 m in under an hour (Nature 2012); road moai have D-shaped bases and lean forward;
2025 physics/3D study (Lipo & Hunt, J. Archaeol. Sci. 2012/2025; Nature 2012). Solved mystery. Gold element: STONE
GIANTS 0 → ≈1,000 → 74 TONS → 18 PEOPLE → TRUE. First 3 s: moai face at Rano Raraku, camera pushes in from frame 0,
tag RAPA NUI · EASTER ISLAND, counter STONE GIANTS 0 → ≈1,000. Includes a real 1872 magazine page (L'Illustration, PD)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
from board import Board, BoardInsert, desk, fit, check_frame, insert_fx, title_card
from maps import MapInsert, CREDIT as MAPCREDIT
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "back": .3, "detail": .3, "but": .3, "so": .3, "turn": .3, "today": .85, "why": .25},
              pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "detail", "but", "so", "turn", "today", "why", "end"]
num = lambda v: f"{v:,.0f}"
T_C0 = cue("cold", "Nearly") - .2
EP = DokuEpisode(TL, 172, "THEY WALKED", order=ORDER, img_dir=os.path.join(HERE, "img"), credits=os.path.join(HERE, "img", "credits.json"),
                 sources=("Lipo & Hunt, J. Archaeol. Sci. (2012, 2025) ·", "Nature 490 (2012)"),
                 music=dict(bpm=64, root=6, prog="minor", audio="doku"),
                 cover=dict(words=["HOW DID", "74 TONS OF STONE", "MOVE?"], kicker="Easter Island."))
EP.shots = [
    Shot("cold", "rano", (.72, .42, 1.35), (.74, .40, 1.65), start=0, tag="", grade=(.9, .25, 0),
         credit="MOAI AT RANO RARAKU · AURBINA · PUBLIC DOMAIN"),
    Shot("cold", "hodges", (.70, .38, 1.3), (.68, .36, 1.45), start=cue("cold", "islanders") - .2, tag="1775 · DRAWN ON COOK'S VOYAGE", grade=(.9, .3, 0),
         credit="A VIEW OF THE MONUMENTS OF EASTER ISLAND · WILLIAM HODGES · PUBLIC DOMAIN"),
    Shot("stakes", "rapanui", (.50, .45, 1.1), (.50, .42, 1.3), tag="UP TO ~74 TONS", grade=(.95, .25, 0),
         credit="RAPA NUI MOAI · DOCRGD · CC BY 4.0"),
    Shot("back", "illus", (.50, .40, 1.2), (.50, .45, 1.4), tag="L'ILLUSTRATION · 1872", grade=(.95, .25, .5),
         credit="L'ÎLE DE PÂQUES · PIERRE LOTI · L'ILLUSTRATION 1872 · PUBLIC DOMAIN"),
    Shot("back", "book", (.5, .45, 1.2), (.5, .42, 1.4), start=cue("back", "Others") - .2, tag="LOGS AND SLEDGES?", grade=(.9, .25, .4),
         credit="THE MYSTERY OF EASTER ISLAND (1919) · PUBLIC DOMAIN"),
    Shot("detail", "rano", (.40, .50, 1.1), (.55, .48, 1.3), tag="RANO RARAKU · THE QUARRY", grade=(.95, .25, 0),
         credit="MOAI AT RANO RARAKU · AURBINA · PUBLIC DOMAIN"),
    Shot("but", "routledge", (.5, .55, 1.0), (.5, .60, 1.15), tag="THE ROAD MOAI", grade=(.95, .2, .4),
         credit="RANO RARAKU MOAI BODY · KATHERINE ROUTLEDGE · PUBLIC DOMAIN"),
    Shot("so", "tongariki", (.30, .5, 1.0), (.45, .5, 1.1), tag="2012 · A 4-TON REPLICA", grade=(.95, .25, 0),
         credit="AHU TONGARIKI · TRAVELINGOTTER · CC BY 2.0"),
    Shot("turn", "zwegers", (.45, .5, 1.0), (.55, .5, 1.12), tag="18 PEOPLE · UNDER 1 HOUR", grade=(.95, .25, 0),
         credit="RANO RARAKU, MOAIS · ARIAN ZWEGERS · CC BY 2.0"),
    Shot("today", "loti", (.5, .45, 1.1), (.5, .42, 1.3), tag="PHYSICS · 3D MODELS", grade=(.95, .25, .3),
         credit="ÎLE DE PÂQUES 1872 · PIERRE LOTI · PUBLIC DOMAIN"),
    Shot("why", "rano", (.72, .45, 1.2), (.70, .42, 1.36), tag="LEGEND · OR DESCRIPTION?", grade=(1.05, .25, 0),
         credit="MOAI AT RANO RARAKU · AURBINA · PUBLIC DOMAIN"),
]
EP.accent = {"cold": ["walked"], "stakes": ["seventy tons"], "back": ["aliens", "few trees"], "detail": ["eighteen kilometers"],
             "but": ["D-shaped", "lean forward"], "so": ["three ropes"], "turn": ["under an hour"], "today": ["could walk"], "why": ["description"]}

# ---- cut-aways: flight across the Pacific to Rapa Nui, the quarry route, the road-moai photo + typed card ------------------
RAPA, RANO, HANGA = (-109.35, -27.12), (-109.2885, -27.1218), (-109.426, -27.149)
T_M1 = cue("cold", "Nearly") - .15
M1 = MapInsert(cam=[(0, -90, -20, 3.6), (T_M1, RAPA[0], RAPA[1] - .025, 11.9)],
               marks=[dict(lon=RAPA[0], lat=RAPA[1] + .07, t=T_M1 - 1.2, label="RAPA NUI · EASTER ISLAND")],
               labels=[dict(lon=-75, lat=-12, text="SOUTH AMERICA", z=(3.5, 5.0), size=36), dict(lon=-100, lat=-30, text="3,500 KM OF OCEAN", z=(3.8, 5.6), size=34)],
               grade=(1.0, .15, .1))
T_R0, T_R1 = cue("detail", "Then") - .15, E("detail") + .2
M2 = MapInsert(cam=[(0, -109.36, -27.175, 12.0), (T_R1 - T_R0, -109.36, -27.175, 12.3)],
               routes=[dict(pts=[RANO, (-109.33, -27.14), (-109.38, -27.15), HANGA], t0=.2, t1=T_R1 - T_R0 - .4)],
               marks=[dict(lon=RANO[0], lat=RANO[1], t=0, label="RANO RARAKU · QUARRY"),
                      dict(lon=HANGA[0], lat=HANGA[1], t=T_R1 - T_R0 - .5, label="UP TO 18 KM", cross=True)],
               grade=(1.0, .15, .1))
T_D0, T_D1 = cue("but", "Wide") - .15, E("but") + .15
DK = Board(os.path.join(HERE, "img"), bg=desk(3600, 6000), size=(3600, 6000))
DK.photo("road", "routledge", 1800, 2650, 1400, -1, tilt=-1.5, sepia=.3)
DK.card("base", ["THE ROAD MOAI", "BASE: WIDE, D-SHAPED", "LEAN: 6–15° FORWARD", "FOUND: ALONG THE OLD ROADS"], 2000, 3500, 1300, -1, tilt=2,
        marks=[(1, "D-SHAPED", cue("but", "D-shaped") - T_D0, cue("but", "D-shaped") - T_D0 + .5, "circle"),
               (2, "FORWARD", cue("but", "lean") - T_D0, cue("but", "lean") - T_D0 + .5, "underline")], size=68)
for it in DK.items.values(): it.pin = False
DK.cam = [fit(DK, ["road", "base"], 0, pad=90), fit(DK, ["road", "base"], T_D1 - T_D0, pad=20)]
for tt in (0, T_D1 - T_D0): assert not check_frame(DK, tt, ["road", "base"]), "desk items not fully visible"
EP.inserts = [(0.0, T_M1, M1, None, MAPCREDIT), (T_R0, T_R1, M2, "FROM THE QUARRY ACROSS THE ISLAND", MAPCREDIT),
              (T_D0, T_D1, BoardInsert(DK), "1914 · THE ROAD MOAI", "MOAI ON THE OLD ROAD · K. ROUTLEDGE, 1914 · PUBLIC DOMAIN")]
EP.payoff = (S("why") + .1, 1.22)
M = Meter([dict(t=T_C0, to=1000, dur=2.0, label="STONE GIANTS", unit="ON ONE SMALL ISLAND", fmt=lambda v: f"≈ {v:,.0f}" if v >= 999 else num(v)),
           dict(t=cue("stakes", "seventy") - .3, to=74, dur=.9, label="THE HEAVIEST STATUES", unit="TONS", fmt=num, **{"from": 0}),
           dict(t=cue("turn", "Eighteen") - .3, to=18, dur=.7, label="2012 · A 4-TON REPLICA", unit="PEOPLE · 3 ROPES", fmt=num, stamp="100 M · UNDER 1 HOUR"),
           dict(t=cue("today", "walk") - .2, to=0, dur=.01, tween=False, label="THE BEST EVIDENCE", unit="THEY COULD WALK", fmt=lambda v: "LIKELY", gold=True)],
          t_hide=S("why") - .05, off=[(E("stakes") + .3, cue("turn", "Eighteen") - .5)])
EP.counter_list = [(T_C0, 2.0, 1000), (cue("stakes", "seventy") - .3, .9, 74), (cue("turn", "Eighteen") - .3, .7, 18)]
def overlay(img, d, t):
    if t < 3.0: title_card(img, t, .25, 2.9, "HOW DO YOU MOVE 74 TONS?", "EASTER ISLAND", 720, key="74 TONS")
    if not (T_R0 - .2 <= t < T_D1 + .2 or S("today") + .2 <= t < E("today") + .2): M.draw(img, d, t)
    paper_card(img, t, S("today") + .25, E("today") + .3, "JOURNAL OF ARCHAEOLOGICAL SCIENCE · 2013",
               "The 'walking' megalithic statues (moai) of Easter Island", "walking",
               (cue("today", "walk") - .1, cue("today", "walk") + .4), foot="LIPO, HUNT & RAPU HAOA", y=380)
    compare(img, d, t, S("why") - .05, (("THE MYTH", "ALIENS", WHITE), ("THE LEGEND", "A DESCRIPTION?", GOLD)))
EP.overlay = overlay
FX = [(T_C0, tick(.012), -.3), (cue("stakes", "wheels") - .05, tick(.01), -.2), (cue("stakes", "cranes") - .05, tick(.01), 0),
      (cue("stakes", "animals") - .05, tick(.01), .2), (cue("back", "trees") - .05, thud(.2), 0), (cue("so", "rocked") - .05, whoosh(.35, .012), 0), (T_C0 + 2.0, thud(.25), 0), (cue("back", "aliens") - .2, whoosh(.6, .018), 0),
      (cue("turn", "hour") + .3, thud(.22), 0), (cue("today", "walk") - .2, pop(.12), .2),
      (S("why") - .05, boom(.35), 0)] + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

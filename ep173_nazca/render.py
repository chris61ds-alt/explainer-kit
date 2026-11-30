"""NOT JUST YOU – No. 173 (MYSTERY, rebuilt 29.11.2026 under the new rules): the Nazca lines. Hook: the condor seen from
above, traced, "This bird is longer than a football field". Myth told as a reaction: 1920s airplane passengers, 1968
bestseller ("runways for alien spacecraft"), millions believed it; Maria Reiche's dry answer (soft ground, "the spacemen
would have gotten stuck"). Then ~430 figures in almost a century vs 303 new ones in 6 months with AI (Sakai et al. 2024,
PNAS); small figures by footpaths, giant ones by ritual lines; purpose open. Variety: photo, map, drawing, document,
graphics (year strip, dot grid, compare), CC0 Nazca pottery from The Met."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
from board import insert_fx
from maps import MapInsert, CREDIT as MAPCREDIT
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img")
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "back": .3, "detail": .3, "but": .85, "so": .3, "turn": .85, "why": .25}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "detail", "but", "so", "turn", "why", "end"]
CONDOR = "THE CONDOR · ROGER CANALS · CC0"
OVER = "NAZCA DESERT & ANCIENT GEOGLYPHS · O.V.E.R.V.I.E.W. · CC BY 2.0"
EP = DokuEpisode(TL, 173, "THE DESERT'S SECRET", order=ORDER, img_dir=IMG, credits=os.path.join(IMG, "credits.json"),
                 sources=("Sakai et al. (2024), PNAS 121(40) ·", "Nickell, Skeptical Inquirer (1983)"),
                 music=dict(bpm=66, root=8, prog="minor", audio="doku"),
                 cover=dict(words=["WHO DREW", "THIS BIRD", "FOR?"], kicker="Nazca, Peru."))
EP.shots = [
    Shot("cold", "condor", (.66, .62, 1.45), (.665, .61, 1.6), start=0, tag="NAZCA, PERU · ~2,000 YEARS OLD", grade=(.95, .25, 0), credit=CONDOR),
    Shot("stakes", "overview", (.45, .45, 3.0), (.48, .45, 3.4), tag="THE NAZCA DESERT", grade=(.9, .3, 0), credit=OVER),
    Shot("back", "humming", (.74, .58, 1.15), (.72, .56, 1.35), tag="1920s · SEEN FROM PLANES", grade=(.95, .3, .3),
         credit="NAZCA LINES, HUMMINGBIRD · UNUKORNO · CC BY 3.0"),
    Shot("back", "astro", (.5, .45, 1.1), (.5, .42, 1.4), start=cue("back", "bestseller") - .2, tag="1968 · 'ALIEN RUNWAYS'", grade=(.6, 0, .5), ghost=1.0,
         credit="NAZCA LINES, 'ASTRONAUT' · UNUKORNO · CC BY 3.0"),
    Shot("detail", "spider@lines", (.5, .5, 1.0), (.5, .48, 1.15), tag="MARIA REICHE · MEASURED THEM FOR DECADES", grade=(1.0, .1, 0),
         credit="DRAWING AFTER: NASCA LINES, SPIDER · FRANS-BANJA MULDER · CC BY 3.0"),
    Shot("but", "aster", (.5, .5, 1.0), (.5, .5, 1.2), tag="2024 · AI SURVEY", grade=(1.0, .2, 0),
         credit="NASCA LINES, PERU (ASTER) · NASA/METI/AIST · PUBLIC DOMAIN"),
    Shot("so", "spider", (.5, .5, 1.0), (.5, .5, 1.15), tag="ALMOST TWICE AS MANY", grade=(1.0, .25, 0),
         credit="NASCA LINES, SPIDER · FRANS-BANJA MULDER · CC BY 3.0"),
    Shot("turn", "overview", (.30, .60, 2.0), (.40, .55, 2.3), tag="FOOTPATHS · RITUAL LINES", grade=(1.0, .25, 0), credit=OVER),
    Shot("turn", "bowl", (.5, .5, 1.25), (.5, .48, 1.4), start=cue("turn", "Maybe") - .2, tag="NAZCA BOWL · THE MET", grade=(1.0, .2, 0),
         credit="BOWL, NASCA · THE METROPOLITAN MUSEUM OF ART · CC0"),
    Shot("why", "condor", (.62, .5, 1.0), (.62, .49, 1.06), tag="DRAWN FOR EACH OTHER", grade=(1.05, .25, 0), credit=CONDOR),
]
EP.accent = {"cold": ["football field"], "stakes": ["kilometers"], "back": ["alien spacecraft", "Millions"], "detail": ["gotten stuck"],
             "but": ["three hundred and three", "six months"], "so": ["knife"], "turn": ["for sure"], "why": ["each other"]}
EP.hook_caption = dict(beat="cold", y=1060, size=120)

# ---- cut-aways: flight to the Nazca pampa (lines run for kilometers) ----------------------------------------------------
NAZ = (-75.12, -14.72)
T_M0, T_M1 = cue("stakes", "Some") - .15, E("stakes") + .2
M1 = MapInsert(cam=[(0, -74.6, -14.5, 8.2), (T_M1 - T_M0, NAZ[0], NAZ[1], 11.6)],
               marks=[dict(lon=NAZ[0], lat=NAZ[1], t=.3, label="NAZCA PAMPA")], grade=(1.0, .15, .1))
EP.inserts = [(T_M0, T_M1, M1, "LINES FOR KILOMETERS", MAPCREDIT)]
EP.payoff = (S("why") + .1, 1.2)
M = Meter([dict(t=cue("so", "twice") - .25, to=733, dur=.8, label="FIGURES KNOWN", unit="≈ 430 + 303", fmt=lambda v: f"{v:,.0f}", **{"from": 430})],
          t_hide=E("so") + .2)
EP.counter_list = [(cue("so", "twice") - .25, .8, 733)]
PIN = Pin(EP, hook=(0.0, E("cold") + .05, .68, .555, .045, .065), payoff=(S("why") + .35, .68, .555, .045, .065), t_end=TL.total)
def overlay(img, d, t):
    PIN.draw(img, t)
    year_strip(img, t, S("back") + .1, cue("back", "Millions") - .1, 1920, 1968, "", tween=max(1.0, cue("back", "nineteen") - S("back") - .2) if False else max(1.0, cue("back", "bestseller") - S("back") - .4),
               marks=[(1927, "FIRST RECORDED"), (1968, "THE BESTSELLER")])
    paper_card(img, t, cue("detail", "dry") - .2, E("detail") + .3, "MARIA REICHE · 1975",
               "I'm afraid the spacemen would have gotten stuck.", "gotten stuck",
               (cue("detail", "stuck") - .3, cue("detail", "stuck") + .2), foot="QUOTED BY JOE NICKELL · SKEPTICAL INQUIRER", y=380)
    glass_grid(img, t, [(cue("but", "four") - .3, 430, "figures in almost a century"), (cue("but", "three") - .2, 733, "+303 in six months · AI")],
               E("but") + .2, box=(120, 300, 960, 1180), icon="dot", new_from=430)
    M.draw(img, d, t)
    paper_card(img, t, S("so") + .1, E("so") + .2, "PNAS · 2024", "AI-accelerated Nazca survey nearly doubles the number of known figurative geoglyphs",
               "nearly doubles", (cue("so", "twice") - .2, cue("so", "twice") + .3), foot="SAKAI ET AL.", y=820)
    if t < cue("turn", "Maybe") - .1: compare(img, d, t, cue("turn", "small") - .2, (("SMALL FIGURES", "BY FOOTPATHS", WHITE), ("GIANT FIGURES", "BY RITUAL LINES", GOLD)))
EP.overlay = overlay
FX = [(0.05, whoosh(.4, .014), 0), (cue("stakes", "kilometers") - .05, thud(.2), 0),
      (cue("back", "bestseller") - .1, whoosh(.5, .018), 0), (cue("back", "Millions") - .05, tick(.012), 0),
      (cue("detail", "stuck") - .05, pop(.12), 0), (cue("but", "three") - .1, tick(.012), .2), (cue("so", "knife") - .05, thud(.22), 0),
      (S("why") - .05, boom(.35), 0)] + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

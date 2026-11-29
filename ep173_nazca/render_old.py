"""NOT JUST YOU – No. 173 (MYSTERY, OPEN ENDING, 26.11.2026): the Nazca lines. ~2,000 years old (c. 200 BCE–500 CE),
lines kilometers long; 2024: AI-assisted survey finds 303 new figurative geoglyphs in 6 months, nearly doubling the
known figures (incl. an orca with a knife); small relief figures ~43 m from footpaths, giant line figures ~34 m from the
ceremonial network – purpose still debated (Sakai et al. 2024, PNAS). Chris 26.11.: not every mystery must be solved –
this one stays open. Gold element: 0 → 2,000 YEARS → 303 NEW FIGURES → PURPOSE ?. Paper card: the PNAS title (≤ 15 words).
First 3 s: hummingbird geoglyph from above, camera pushes in from frame 0, tag NAZCA · PERU, counter 0 → 2,000 years."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"cold": .35, "stakes": .85, "back": .5, "but": .6, "so": .4, "turn": .5, "today": .85, "why": .2}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "but", "so", "turn", "today", "why", "end"]
num = lambda v: f"{v:,.0f}"
T_C0 = 1.0
EP = DokuEpisode(TL, 173, "THE DESERT'S SECRET", order=ORDER, img_dir=os.path.join(HERE, "img"), credits=os.path.join(HERE, "img", "credits.json"),
                 sources=("Sakai et al. (2024), PNAS 121(40)", ""),
                 music=dict(bpm=72, root=8, prog="minor", kick="half", audio="v5"),
                 cover=dict(words=["WHO WERE", "THESE DRAWINGS", "FOR?"], kicker="Nazca, Peru."))
EP.shots = [
    Shot("cold", "humming", (.74, .58, 1.15), (.74, .58, 1.4), start=0, tag="NAZCA · PERU", grade=(.95, .3, 0),
         credit="NAZCA LINES, HUMMINGBIRD · UNUKORNO · CC BY 3.0"),
    Shot("cold", "overview", (.45, .45, 3.0), (.48, .45, 3.4), start=cue("cold", "ground") - .25, tag="FROM THE GROUND?", grade=(.9, .3, 0),
         credit="NAZCA DESERT & ANCIENT GEOGLYPHS · O.V.E.R.V.I.E.W. · CC BY 2.0"),
    Shot("stakes", "aster", (.5, .5, 1.0), (.5, .5, 1.2), tag="KILOMETERS LONG", grade=(1.0, .2, 0),
         credit="NASCA LINES, PERU (ASTER) · NASA/METI/AIST · PUBLIC DOMAIN"),
    Shot("back", "astro", (.5, .45, 1.1), (.5, .42, 1.4), tag="THE ALIEN THEORY", grade=(.6, 0, .5), ghost=1.0,
         credit="NAZCA LINES, 'ASTRONAUT' · UNUKORNO · CC BY 3.0"),
    Shot("but", "overview", (.30, .60, 2.0), (.40, .55, 2.3), tag="2024 · AI SURVEY", grade=(1.0, .25, 0),
         credit="NAZCA DESERT & ANCIENT GEOGLYPHS · O.V.E.R.V.I.E.W. · CC BY 2.0"),
    Shot("so", "spider", (.5, .5, 1.0), (.5, .5, 1.15), tag="ALMOST TWICE AS MANY", grade=(1.0, .25, 0),
         credit="NASCA LINES, SPIDER · FRANS-BANJA MULDER · CC BY 3.0"),
    Shot("turn", "condor", (.5, .5, 1.0), (.5, .5, 1.15), tag="FOOTPATHS · CEREMONIAL LINES", grade=(1.0, .25, 0),
         credit="THE CONDOR · ROGER CANALS · CC0"),
    Shot("today", "overview", (.55, .40, 1.6), (.55, .40, 1.9), tag="PNAS · 2024", grade=(.55, .2, 0),
         credit="NAZCA DESERT & ANCIENT GEOGLYPHS · O.V.E.R.V.I.E.W. · CC BY 2.0"),
    Shot("why", "humming", (.74, .58, 1.3), (.74, .58, 1.3), tag="STILL A MYSTERY", grade=(.95, .3, 0),
         credit="NAZCA LINES, HUMMINGBIRD · UNUKORNO · CC BY 3.0"),
]
EP.accent = {"cold": ["desert"], "stakes": ["kilometers"], "back": ["aliens"], "but": ["three hundred three"],
             "so": ["twice orca"], "turn": ["footpaths ceremonial"], "today": ["nobody knows"], "why": ["desert secret"]}
EP.payoff = (S("why") + .1, 1.22)
M = Meter([dict(t=T_C0, to=2000, dur=2.0, label="THESE DRAWINGS ARE", unit="YEARS OLD", fmt=num),
           dict(t=cue("but", "three") - .3, to=0, dur=.01, tween=False, label="2024 · NEW FIGURES", unit="IN 6 MONTHS", fmt=num),
           dict(t=cue("but", "three") - .25, to=303, dur=1.1, label="2024 · NEW FIGURES", unit="IN 6 MONTHS", fmt=num, stamp="WITH AI")],
          t_hide=S("today") - .1)
EP.counter_list = [(T_C0, 2.0, 2000), (cue("but", "three") - .25, 1.1, 303)]
T_CARD = S("today") - .05
def overlay(img, d, t):
    M.draw(img, d, t)
    paper_card(img, t, T_CARD, S("why") - .1, "PNAS · VOL. 121 · SEPTEMBER 2024",
               "AI-accelerated Nazca survey nearly doubles the number of known figurative geoglyphs …",
               "nearly doubles", (T_CARD + .5, T_CARD + 1.4), foot="Sakai, Sakurai, Lu et al.", y=470)
    compare(img, d, t, S("why") - .05, (("THE MYTH", "ALIEN RUNWAYS", WHITE), ("THE PURPOSE", "STILL OPEN", GOLD)))
EP.overlay = overlay
FX = [(0.0, whoosh(.6, .02), -.2), (T_C0, tick(.012), -.3), (T_C0 + 2.0, thud(.25), 0), (cue("back", "aliens") - .2, whoosh(.6, .018), 0),
      (cue("but", "three") + .85, thud(.22), 0), (T_CARD, whoosh(.4, .015), .2), (cue("today", "Nobody"), tick(.02), 0),
      (S("why") - .05, boom(.35), 0)] + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015))
if __name__ == "__main__": EP.run(FX)

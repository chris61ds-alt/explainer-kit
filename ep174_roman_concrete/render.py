"""NOT JUST YOU – No. 174 (MYSTERY, 26.11.2026): self-healing Roman concrete. Pantheon (128 CE): world's largest unreinforced
concrete dome; many modern concrete structures crumble after a few decades; lime clasts, long blamed on sloppy mixing,
come from hot mixing with quicklime and seal cracks when water gets in (Seymour, Masic et al. 2023, Science Advances 9,
eadd1602; MIT News 6 Jan 2023). Myth here: 'a lost secret recipe'. Gold element: 0 → 1,900 YEARS → A FEW DECADES →
the Science Advances card. First 3 s: the Pantheon dome from below, camera pushes in on the oculus from frame 0,
tag ROME · 128 AD, counter THIS DOME IS 0 → 1,900 years old."""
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
EP = DokuEpisode(TL, 174, "SELF-HEALING STONE", order=ORDER, img_dir=os.path.join(HERE, "img"), credits=os.path.join(HERE, "img", "credits.json"),
                 sources=("Seymour, Masic et al. (2023), Science Advances ·", "MIT News"),
                 music=dict(bpm=80, root=10, prog="minor", kick="half", audio="v5"),
                 cover=dict(words=["WHY IS THIS", "DOME STILL", "STANDING?"], kicker="Rome, 128 AD."))
DOME = "PANTHEON, DOME INTERIOR · WILFREDOR · CC0"
EP.shots = [
    Shot("cold", "dome", (.50, .45, 1.2), (.50, .45, 1.6), start=0, tag="ROME · 128 AD", grade=(.9, .25, 0), credit=DOME),
    Shot("cold", "piranesi", (.5, .5, 1.0), (.55, .5, 1.1), start=cue("cold", "nineteen") - .25, tag="THE PANTHEON", grade=(.9, .2, .4),
         credit="VEDUTA DEL PANTHEON · G. B. PIRANESI · THE MET · CC0"),
    Shot("stakes", "exterior", (.5, .45, 1.1), (.5, .42, 1.3), tag="AND OUR CONCRETE?", grade=(.85, .2, 0),
         credit="PANTHEON, ROME · ACEDISCOVERY · CC BY 4.0"),
    Shot("back", "pipe", (.30, .5, 2.5), (.50, .5, 2.7), tag="A LOST RECIPE?", grade=(.75, .1, .3),
         credit="ROMAN CONCRETE PIPE · TIIA MONTO · CC BY 4.0"),
    Shot("but", "vault", (.5, .5, 1.3), (.5, .5, 1.6), tag="WHITE CHUNKS OF LIME", grade=(.95, .2, 0),
         credit="ANCIENT ROMAN CONCRETE VAULT · MICHAEL WILSON · CC BY 2.0"),
    Shot("so", "appia", (.5, .5, 1.2), (.5, .5, 1.45), tag="'SLOPPY MIXING'", grade=(.95, .2, .3),
         credit="OPUS CAEMENTICIUM, VIA APPIA ANTICA · PUBLIC DOMAIN"),
    Shot("turn", "dome2", (.5, .5, 1.1), (.5, .5, 1.35), tag="MIT · 2023", grade=(.55, .2, 0),
         credit="DOME INTERIOR OF THE PANTHEON · JULIAN LUPYAN · CC0"),
    Shot("today", "neil", (.5, .45, 1.1), (.5, .42, 1.3), tag="SELF-HEALING", grade=(1.0, .25, 0),
         credit="THE PANTHEON IN ROME · NEIL · CC BY 2.0"),
    Shot("why", "dome", (.50, .45, 1.5), (.50, .45, 1.5), tag="OURS VS. THEIRS", grade=(1.05, .25, 0), credit=DOME),
]
EP.accent = {"cold": ["nineteen hundred"], "stakes": ["few decades"], "back": ["secret recipe"], "but": ["white chunks"],
             "so": ["sloppy"], "turn": ["seals"], "today": ["heals itself"], "why": ["few decades repairs"]}
EP.payoff = (S("why") + .1, 1.22)
M = Meter([dict(t=T_C0, to=1900, dur=2.0, label="THIS DOME IS", unit="YEARS OLD", fmt=lambda v: f"≈ {v:,.0f}" if v >= 1899 else num(v)),
           dict(t=cue("stakes", "few") - .2, to=0, dur=.01, tween=False, label="MODERN CONCRETE", unit="DECADES, OFTEN", fmt=lambda v: "A FEW")],
          t_hide=S("turn") - .1)
EP.counter_list = [(T_C0, 2.0, 1900)]
T_CARD = S("turn") - .05
def overlay(img, d, t):
    M.draw(img, d, t)
    paper_card(img, t, T_CARD, S("today") + 1.2, "SCIENCE ADVANCES · VOL. 9 · JANUARY 2023",
               "Hot mixing: Mechanistic insights into the durability of ancient Roman concrete",
               "durability", (cue("turn", "seals") - .4, cue("turn", "seals") + .4), foot="Seymour, Masic et al.", y=470)
    compare(img, d, t, S("why") - .05, (("OURS", "A FEW DECADES", WHITE), ("THEIRS", "1,900 YEARS", GOLD)))
EP.overlay = overlay
FX = [(0.0, whoosh(.6, .02), -.2), (T_C0, tick(.012), -.3), (T_C0 + 2.0, thud(.25), 0), (cue("stakes", "crumbling"), thud(.2), 0),
      (cue("but", "white") - .1, pop(.1), .2), (T_CARD, whoosh(.4, .015), .2), (cue("turn", "seals") - .4, tick(.02), 0),
      (S("why") - .05, boom(.35), 0)] + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015))
if __name__ == "__main__": EP.run(FX)

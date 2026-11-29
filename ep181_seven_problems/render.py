"""NOT JUST YOU – No. 181 (DOKU, 28.11.2026): the seven Millennium Prize Problems. Paris, 24 May 2000: seven problems,
$1 million each; only Poincaré fell (Perelman, declined the money); 2026: OpenAI claims Navier–Stokes (Sept), Alpöge +
Claude release a Lean proof of the Riemann hypothesis (Nov, certified by Lean/Mathlib); officially still 1 of 7 (Clay:
publish + 2 years). All Vox standards: map, 12-fps graphics, motion background, music chapters, real document (Clay rules
card), subtitles in their own zone. First 3 s: satellite flight onto the Collège de France, title 7 PROBLEMS · $1,000,000
EACH, then seven typed cards slap onto the evidence board."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from board import Board, BoardInsert, VideoInsert, desk, fit, check_frame, insert_fx, title_card, topo
from maps import MapInsert, CREDIT as MAPCREDIT
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "back": .3, "detail": .3, "but": .3, "so": .3, "turn": .3, "today": .85, "why": .25},
              pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "detail", "but", "so", "turn", "today", "why", "end"]
IMG = os.path.join(HERE, "img"); VID = os.path.join(HERE, "vid")
EP = DokuEpisode(TL, 181, "SEVEN PROBLEMS", order=ORDER, img_dir=IMG, credits=os.path.join(IMG, "credits.json"),
                 sources=("Clay Mathematics Institute ·", "Lean FRO & Mathlib, 21 Nov 2026"),
                 music=dict(bpm=66, root=2, prog="minor", audio="doku"),
                 cover=dict(words=["7 PROBLEMS.", "$1,000,000", "EACH."], kicker="Paris, 2000."))
COL = "COLLÈGE DE FRANCE, 1921 · AGENCE ROL · PUBLIC DOMAIN"
SMI = "UNIDENTIFIED PHOTOGRAPHER · PUBLIC DOMAIN"
EP.shots = [
    Shot("cold", "college", (.5, .55, 1.0), (.5, .55, 1.0), start=0, tag=""),                                   # under the map
    Shot("cold", "college", (.50, .55, 1.1), (.50, .50, 1.3), start=cue("cold", "Mathematicians") - .15, tag="COLLÈGE DE FRANCE · PARIS", grade=(.95, .2, .4), credit=COL),
    Shot("stakes", "hilbert", (.5, .40, 1.05), (.5, .36, 1.25), tag="THE BEST MINDS ON EARTH", grade=(1.0, .2, .3), credit="DAVID HILBERT, c. 1900 · PUBLIC DOMAIN"),
    Shot("back", "board", (.5, .5, 1.0), (.5, .5, 1.1), tag="", grade=(1.0, 0, 0), credit=None),             # under the board cut-away
    Shot("detail", "poincare", (.5, .35, 1.1), (.5, .30, 1.35), tag="THE POINCARÉ CONJECTURE", grade=(1.0, .2, .3), credit="HENRI POINCARÉ · " + SMI),
    Shot("detail", "board", (.5, .5, 1.0), (.5, .5, 1.1), start=cue("detail", "Seven years") - .15, tag="2003 · PERELMAN · SOLVED", grade=(1.0, 0, 0), credit=None),
    Shot("but", "hilbertpage", (.5, .30, 1.2), (.5, .45, 1.35), tag="2003 → 2026", grade=(.55, .15, .3), credit="HILBERT'S PROBLEMS, PAGE · PUBLIC DOMAIN"),
    Shot("so", "college", (.30, .45, 1.2), (.60, .45, 1.3), tag="A LEGEND", grade=(.95, .2, .4), credit=COL),
    Shot("turn", "board", (.5, .5, 1.0), (.5, .5, 1.05), tag="2026 · CLAIM · NOT PEER-REVIEWED", grade=(1.0, 0, 0), credit=None),
    Shot("turn", "riemann", (.5, .35, 1.1), (.5, .30, 1.35), start=cue("turn", "November") - .15, tag="NOVEMBER · THE PRIME NUMBER GUESS",
         grade=(1.0, .2, .3), credit="BERNHARD RIEMANN, 1863 · " + SMI),
    Shot("today", "college", (.5, .5, 1.15), (.5, .5, 1.3), tag="OFFICIALLY", grade=(.95, .2, .4), credit=COL),
    Shot("why", "board", (.5, .5, 1.0), (.5, .5, 1.12), tag="1 SOLVED · 2 CLAIMED · 4 OPEN", grade=(1.0, 0, 0), credit="SCRIPT WRITTEN WITH CLAUDE, THE AI IN THIS STORY"),
]

# ---- cut-aways -------------------------------------------------------------------------------------------------
CDF = (2.3456, 48.8494)
T_M1 = cue("cold", "Mathematicians") - .15
M1 = MapInsert(cam=[(0, 8, 50, 5.0), (T_M1, CDF[0], CDF[1] - .002, 14.2)],
               marks=[dict(lon=CDF[0], lat=CDF[1], t=T_M1 - 1.0, label="COLLÈGE DE FRANCE")], grade=(1.0, .15, .1))

PROBS = [("RIEMANN HYPOTHESIS", "PRIME NUMBERS", "prime"), ("P VS NP", "CHECK FAST = SOLVE FAST?", "quick"),
         ("NAVIER–STOKES", "CAN WATER BLOW UP?", "flowing"), ("YANG–MILLS", "THE MASS GAP", None),
         ("HODGE CONJECTURE", "SHAPES & HOLES", None), ("BIRCH–SWINNERTON-DYER", "CURVES & PRIMES", None), ("POINCARÉ", "THE SHAPE OF SPACE", None)]
T_B0, T_B1 = cue("cold", "seven") - .1, E("cold") + .1                                    # cards slap on
T_C0, T_C1 = S("back") - .05, E("back") + .15                                             # three of them get marked
BD = Board(IMG, bg=topo(2400, 4200), size=(2400, 4200))
for i, (name, line, _) in enumerate(PROBS):
    x, y = 640 + (i % 2) * 1120, 1050 + (i // 2) * 600
    if i == 6: x = 1200
    BD.card(f"p{i}", [name, line, "$1,000,000"], x, y, 1000, .05 + .22 * i, tilt=(-2, 2, -1, 1.5, -1.5, 2, -1)[i], size=50)
for it in BD.items.values():
    if it.kind == "card": it.pin = True
keys = [f"p{i}" for i in range(7)]
BD.cam = [fit(BD, keys, 0, pad=160), fit(BD, keys, 30, pad=40)]
assert not check_frame(BD, 0, keys), "cards not fully visible"

class Shifted:                                 # the same board shown twice, with its own clock offset
    def __init__(self, b, off): self.b, self.off = b, off
    def render(self, tl, k): return np.asarray(self.b.render(tl + self.off), np.float32)

# second showing: red circles on the three problems the voice names
MK = {"prime": cue("back", "prime"), "quick": cue("back", "quick"), "flowing": cue("back", "flowing")}
OFF2 = T_B1 - T_B0 + .5
for i, (_, _, w) in enumerate(PROBS):
    if w:
        t0 = MK[w] - T_C0 + OFF2; it = BD.items[f"p{i}"]
        it.mk.append(("circle", (30, 30, it.w - 30, it.h - 30), t0, t0 + .6))

EP.inserts = [(0.0, T_M1, M1, None, MAPCREDIT),
              (T_B0, T_B1, Shifted(BD, 0), "THE LIST · 2000", None),
              (T_C0, T_C1, Shifted(BD, OFF2), "THREE OF THE SEVEN", None),
              (cue("turn", "OpenAI") - .2, cue("turn", "November") - .2, VideoInsert(os.path.join(VID, "storm.webm"), 74.8, 4.5,
               os.path.join(VID, "cache", "sea"), sepia=.5), "SEPTEMBER · THE FLUID PROBLEM", "A STORM AT SEA (1900) · EDISON MFG. CO. · PUBLIC DOMAIN")]

EP.accent = {"cold": ["seven problems", "One million"], "stakes": ["failed"], "back": ["prime", "quick", "infinite speed"],
             "detail": ["turned down"], "but": ["nothing"], "so": ["legend"], "turn": ["Claude", "next day"], "today": ["still claims"],
             "why": ["serious claims"]}
EP.payoff = (S("why") + .1, 1.2)
num = lambda v: f"{v:,.0f}"
M = Meter([dict(t=cue("cold", "One million") - .2, to=1_000_000, dur=.9, label="PER PROBLEM", unit="US DOLLARS", fmt=lambda v: "$" + num(v)),
           dict(t=S("but") + .1, to=23, dur=.01, tween=False, label="AFTER POINCARÉ", unit="YEARS WITHOUT A SOLUTION", fmt=num, stamp="NOTHING"),
           dict(t=cue("turn", "Checked") - .2, to=17_000_000, dur=1.0, label="THE RIEMANN PROOF", unit="LINES OF LEAN CODE", fmt=num, stamp="CHECKED: 21 NOV")],
          t_hide=S("today") - .05)
EP.counter_list = M.counters()

def overlay(img, d, t):
    if t < 3.0: title_card(img, t, .25, 2.9, "7 PROBLEMS. $1M EACH.", "PARIS · 2000", 720, key="$1M")
    busy = T_B0 - .2 <= t < T_B1 + .2 or T_C0 - .2 <= t < T_C1 + .2 or cue("turn", "OpenAI") - .3 <= t < cue("turn", "November")
    if not busy: M.draw(img, d, t)
    if cue("detail", "turned") - .1 <= t < E("detail") + .2:
        stamp(img, d, t, cue("detail", "turned"), "2010 · DECLINED · $1,000,000")
    paper_card(img, t, S("today") + .1, E("today") + .3, "CLAY MATHEMATICS INSTITUTE", "Rules for the Millennium Prizes", "Millennium Prizes",
               (cue("today", "rules") - .1, cue("today", "rules") + .4), foot="PUBLISH · WAIT 2 YEARS · GENERAL ACCEPTANCE", y=380)
    compare(img, d, t, S("why") - .05, (("OFFICIALLY SOLVED", "1 OF 7", WHITE), ("CLAIMED IN 2026", "+2", GOLD)))
EP.overlay = overlay

def stamp(img, d, t, t0, text):
    k = ease(clamp((t - t0) / .2)); f = F(BLK, int(70 + 30 * (1 - k)))
    tw = d.textlength(text, font=f); x, y = (W - tw) / 2, 900
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.rectangle([x - 30, y - 20, x + tw + 30, y + f.size + 30], outline=(214, 48, 40, int(230 * k)), width=10)
    o.text((x, y), text, font=f, fill=(214, 48, 40, int(230 * k)))
    img.paste(ov.rotate(-6, center=(W / 2, y + 40)), (0, 0), ov.rotate(-6, center=(W / 2, y + 40)))

FX = [(cue("cold", "One million") - .1, tick(.012), -.2), (cue("stakes", "failed") - .05, thud(.22), 0),
      (cue("detail", "turned") - .05, thud(.28), 0), (cue("but", "nothing") - .05, boom(.25), 0), (cue("turn", "OpenAI") - .05, tick(.01), -.2),
      (cue("turn", "Claude") - .05, tick(.01), .2), (cue("turn", "next day") - .05, pop(.1), 0), (cue("today", "two years") - .05, thud(.2), 0),
      (S("why") - .05, boom(.35), 0)] + [(T_B0 + .05 + .22 * i, __import__("doku_sound").pin(.09, seed=i), (i % 2 - .5) * .6) for i in range(7)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 182 (DOKU, 28.11.2026): the Riemann hypothesis and its claimed 2026 proof. Primes look random; Riemann's
8 pages (1859) guess that all nontrivial zeta zeros sit on one line; hundreds of theorems start with 'if RH'; Aug 2026
Claude: 67.2 % of zeros proved on the line; 20 Nov 2026 Levent Alpöge releases a 17-million-line Lean proof found with
Claude, certified by Lean/Mathlib on 21 Nov; encryption is NOT broken; no human has fully understood it yet, Clay waits 2
years. Chalkboard drawings (prime number line, critical line with zeros), map of Göttingen, Riemann's paper title card,
desk with 'if RH' theorem cards. First 3 s: primes pop up on a chalk number line, title 1859 · ONE GUESS ABOUT PRIMES."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from doku import *
from board import Board, BoardInsert, desk, fit, check_frame, insert_fx, title_card
from maps import MapInsert, CREDIT as MAPCREDIT
from swiss import pop, tick, thud, whoosh, boom
from cute import Timeline
import cute; cute.LOUD = -14
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .85, "back": .3, "detail": .3, "but": .3, "so": .3, "turn": .3, "today": .85, "why": .25},
              pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "back", "detail", "but", "so", "turn", "today", "why", "end"]
IMG = os.path.join(HERE, "img")
EP = DokuEpisode(TL, 182, "ONE GUESS", order=ORDER, img_dir=IMG, credits=os.path.join(IMG, "credits.json"),
                 sources=("Riemann (1859) · Anthropic (Aug 2026) ·", "Lean FRO & Mathlib (21 Nov 2026)"),
                 music=dict(bpm=64, root=9, prog="minor", audio="doku"),
                 cover=dict(words=["167 YEARS.", "ONE GUESS.", "SOLVED?"], kicker="Prime numbers."))
RIE = "BERNHARD RIEMANN, 1863 · UNIDENTIFIED PHOTOGRAPHER · PUBLIC DOMAIN"
CH = (.9, 0, 0)
EP.shots = [
    Shot("cold", "board", (.5, .5, 1.0), (.5, .5, 1.08), start=0, tag="", grade=CH, credit=None),
    Shot("cold", "riemann", (.5, .36, 1.1), (.5, .32, 1.35), start=cue("cold", "one man") - .2, tag="1859 · BERNHARD RIEMANN", grade=(1.0, .2, .3), credit=RIE),
    Shot("stakes", "riemann", (.5, .32, 1.35), (.5, .30, 1.6), tag="167 YEARS · UNPROVEN", grade=(1.0, .2, .3), credit=RIE),
    Shot("back", "board", (.5, .5, 1.0), (.5, .5, 1.1), tag="", grade=CH, credit=None),
    Shot("detail", "board", (.5, .5, 1.0), (.5, .5, 1.05), tag="", grade=CH, credit=None),
    Shot("but", "board", (.5, .5, 1.0), (.5, .5, 1.1), tag="AUGUST 2026 · CLAUDE", grade=CH, credit=None),
    Shot("so", "board", (.5, .5, 1.0), (.5, .5, 1.05), tag="CLAIM · NOT PEER-REVIEWED", grade=CH, credit=None),
    Shot("turn", "board", (.5, .5, 1.0), (.5, .5, 1.1), tag="ENCRYPTION?", grade=CH, credit=None),
    Shot("today", "riemann", (.5, .34, 1.2), (.5, .30, 1.45), tag="THE CATCH", grade=(1.0, .2, .3), credit=RIE),
    Shot("why", "board", (.5, .5, 1.0), (.5, .5, 1.12), tag="1859 → 2026", grade=CH, credit="SCRIPT WRITTEN WITH CLAUDE, THE AI IN THIS STORY"),
]

# ---- chalk drawings ------------------------------------------------------------------------------------------------
CHALK = (232, 230, 220)
def chalk_text(img, d, xy, s, size, col=CHALK, anchor="mm", a=1.0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.text(xy, s, font=F(BLK, size), fill=col + (int(235 * a),), anchor=anchor); img.paste(ov, (0, 0), ov)

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
def number_line(img, d, t):
    """cold open: 1..48 on a chalk line, primes pop up in gold (graphics at 12 fps via the overlay)"""
    t0 = .2; x0, x1, y = 70, 1010, 820
    d.line([(x0, y), (x1, y)], fill=CHALK, width=4)
    pops = {p: t0 + i * .28 for i, p in enumerate(PRIMES[:5])}
    for i, p in enumerate(PRIMES[5:]): pops[p] = cue("cold", "random") - .3 + i * .09
    for n in range(1, 49):
        x = x0 + (x1 - x0) * (n - 1) / 47; prime = n in pops and t >= pops[n]
        d.line([(x, y - 10), (x, y + 10)], fill=CHALK, width=2)
        if prime:
            k = ease(clamp((t - pops[n]) / .2)); h = 60 + 120 * k * (1 + .3 * math.sin(n))
            d.line([(x, y), (x, y - h)], fill=GOLD, width=6); d.ellipse([x - 9, y - h - 9, x + 9, y - h + 9], fill=GOLD)

    said = [str(p) for p, tp in zip(PRIMES[:5], [pops[p] for p in PRIMES[:5]]) if t >= tp]
    chalk_text(img, d, (W / 2, 1000), "  ".join(said), 72, GOLD)
    chalk_text(img, d, (W / 2, 560), "PRIMES: RANDOM?", 64, CHALK, a=clamp((t - cue("cold", "random") + .3) / .3))

def critical_line(img, d, t, t0, pct=None, y0=430):
    """the 'critical line': zeros appear on one vertical line; optional share counter"""
    cx, y1 = 540, 1180
    k = ease(clamp((t - t0) / .4)); d.line([(cx, y0), (cx, y0 + (y1 - y0) * k)], fill=CHALK, width=5)
    chalk_text(img, d, (cx + 170, y0 + 20), "THE LINE", 34, CHALK, a=k)
    for i in range(12):
        ti = t0 + .3 + i * .18
        if t >= ti:
            yy = y1 - 40 - i * (y1 - y0 - 80) / 11; d.ellipse([cx - 14, yy - 14, cx + 14, yy + 14], fill=GOLD)
    if pct is not None:
        v = pct(t)
        if v is not None: chalk_text(img, d, (cx, 1230), v, 56, GOLD)

def theorem_cards():
    B = Board(IMG, bg=desk(3600, 6000), size=(3600, 6000))
    ts = [cue("detail", "Hundreds") + .1 + i * .35 for i in range(5)]
    lines = [["THEOREM", "IF RH IS TRUE, THEN", "PRIMES ARE EVENLY SPREAD"], ["THEOREM", "IF RH IS TRUE, THEN", "THE PRIME GAPS ARE SMALL"],
             ["THEOREM", "IF RH IS TRUE, THEN", "MILLER'S TEST IS FAST"], ["THEOREM", "IF RH IS TRUE, THEN", "..."], ["THEOREM", "IF RH IS TRUE, THEN", "..."]]
    for i, (l, t_) in enumerate(zip(lines, ts)):
        B.card(f"t{i}", l, 1800 + (-260, 240, -180, 300, -60)[i], 2500 + i * 300, 1250, t_ - T_D0, tilt=(-3, 2, -1.5, 3, -2)[i], size=58,
               marks=[(1, "IF RH IS TRUE", cue("detail", "if Riemann") - T_D0, cue("detail", "if Riemann") - T_D0 + .5, "underline")] if i == 4 else ())
    for it in B.items.values(): it.pin = False
    ks = [f"t{i}" for i in range(5)]
    B.cam = [fit(B, ks, 0, pad=120), fit(B, ks, T_D1 - T_D0, pad=30)]
    for tt in (0, T_D1 - T_D0): assert not check_frame(B, tt, ks), "theorem cards not fully visible"
    return B
T_D0, T_D1 = cue("detail", "Hundreds") - .15, E("detail") + .2
GOE = (9.9358, 51.5413)
T_G0, T_G1 = cue("back", "Bernhard") - .15, cue("back", "Hidden") - .1
EP.inserts = [(T_G0, T_G1, MapInsert(cam=[(0, 9.0, 51.0, 6.0), (T_G1 - T_G0, GOE[0], GOE[1] - .004, 13.4)],
                                     marks=[dict(lon=GOE[0], lat=GOE[1], t=T_G1 - T_G0 - 1.0, label="GÖTTINGEN · RIEMANN'S DESK")],
                                     grade=(1.0, .15, .1)), "GÖTTINGEN · 1859", MAPCREDIT),
              (T_D0, T_D1, BoardInsert(theorem_cards()), "HUNDREDS OF THEOREMS", None)]

EP.accent = {"cold": ["random", "guessed"], "stakes": ["hundred and sixty-seven"], "back": ["one straight line"], "detail": ["if Riemann"],
             "but": ["two thirds", "full proof"], "so": ["no errors found"], "turn": ["No."], "today": ["still a draft"], "why": ["understand why"]}
EP.payoff = (S("why") + .1, 1.2)
num = lambda v: f"{v:,.0f}"
M = Meter([dict(t=cue("stakes", "hundred") - .2, to=167, dur=.9, label="1859 → 2026", unit="YEARS WITHOUT PROOF", fmt=num),
           dict(t=cue("so", "Seventeen") - .2, to=17_000_000, dur=1.0, label="THE PROOF", unit="LINES OF LEAN CODE", fmt=num, stamp="CHECKED · 21 NOV")],
          t_hide=S("turn") - .05, off=[(E("stakes") + .3, cue("so", "Seventeen") - .5)])
EP.counter_list = M.counters()

def pct(t):
    a = cue("but", "two thirds") - .2
    if t < a: return None
    k = ease(clamp((t - a) / .9)); return f"{41.6 + (67.2 - 41.6) * k:.1f} % ON THE LINE"

def overlay(img, d, t):
    if t < 3.0: title_card(img, t, .25, 2.9, "167 YEARS UNPROVEN", "ONE GUESS ABOUT PRIMES · 1859", 720, key="167")
    if S("cold") <= t < cue("cold", "one man") - .2: number_line(img, d, t)
    if cue("back", "Hidden") - .15 <= t < E("back") + .2:
        critical_line(img, d, t, cue("back", "Hidden"), y0=640)
        paper_card(img, t, cue("back", "Hidden") - .1, cue("back", "zero") + .3, "MONATSBERICHTE · BERLIN · 1859",
                   "Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse", "Primzahlen",
                   (cue("back", "Hidden"), cue("back", "Hidden") + .5), foot="BERNHARD RIEMANN · 8 PAGES", y=300)
    if S("but") - .05 <= t < cue("but", "November") - .1: critical_line(img, d, t, S("but"), pct)
    if cue("but", "November") - .1 <= t < E("but") + .2:
        chalk_text(img, d, (W / 2, 640), "20 NOV 2026", 90, GOLD); chalk_text(img, d, (W / 2, 780), "A FULL PROOF?", 70, CHALK)
    if S("turn") - .05 <= t < E("turn") + .2:
        chalk_text(img, d, (W / 2, 640), "ENCRYPTION", 80, CHALK)
        chalk_text(img, d, (W / 2, 800), "STILL SAFE", 96, GOLD, a=clamp((t - cue("turn", "No") + .1) / .25))
    if S("so") - .05 <= t < E("so") + .2:
        chalk_text(img, d, (W / 2, 940), "LEAN · CHECKED 21 NOV", 60, CHALK); chalk_text(img, d, (W / 2, 1070), "NO ERRORS FOUND", 84, GOLD, a=clamp((t - cue("so", "errors") + .1) / .25))
    if not (cue("back", "Hidden") - .2 <= t < S("so") - .05 or T_G0 - .2 <= t < T_G1 + .2): M.draw(img, d, t)
    compare(img, d, t, S("why") - .05, (("1859 · A GUESS", "RIEMANN", WHITE), ("2026 · A PROOF?", "17M LINES", GOLD)))
EP.overlay = overlay

FX = [(.2 + i * .28 - .02, pop(.08), (i - 2) * .2) for i in range(5)] + \
     [(cue("cold", "guessed") - .05, thud(.22), 0), (cue("stakes", "hundred") - .1, tick(.012), -.2), (cue("back", "straight") - .05, tick(.01), .2),
      (cue("but", "two thirds") - .05, pop(.1), 0), (cue("but", "November") - .05, thud(.25), 0), (cue("so", "errors") - .05, boom(.25), 0),
      (cue("turn", "No") - .05, thud(.2), 0), (cue("today", "draft") - .05, tick(.01), -.2), (S("why") - .05, boom(.35), 0)] \
     + EP.cut_fx(.06) + EP.shot_fx(whoosh(.25, .015)) + insert_fx(EP.inserts)
if __name__ == "__main__": EP.run(FX)

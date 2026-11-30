"""NOT JUST YOU – No. 185 (STAND · After Dark, 30.11.2026 – reach plan): how many partners is normal?
CDC/NCHS National Survey of Family Growth 2015–2019, sexually experienced adults 25–49, opposite-sex partners in lifetime
(self-administered on a laptop): median women 4.3, men 6.3; women 1 partner 17.7 %, men 15+ 28.3 %.
ONE continuous object: two unit fields of 100 dots each (women top, men bottom), five bins 1 · 2–4 · 5–9 · 10–14 · 15+.
Cold open: the dots rain into their bins from frame 0, a "YOU?" pin slides along the bins. Explain: one dot in focus.
Reveal: the median dot of each row is ringed (≈4 / ≈6). Spread: "just one" women and "15+" men light up. Why: the two
totals as bars that should match but don't – a stamp "ROUNDING UP?"."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, is_light, stamp, camera
from stand import you_marker, stamp_box
import cute; cute.LOUD = -14
from doku import paper_card
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "explain": .3, "reveal": .85, "spread": .4, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "explain", "reveal", "spread", "why", "end"]
EP = ThreadEpisode(TL, 185, "HOW MANY", order=ORDER, dark=True, label="SURVEY · CDC NSFG 2015–19 · AGES 25–49",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("CDC / NCHS, National Survey of Family Growth", "2015–2019, key statistics"),
                   music=dict(bpm=76, root=5, prog="minor", audio="doku"),
                   cover=dict(words=["HOW MANY", "PARTNERS IS", "NORMAL?"], bait=["WOMEN ≈ 4.", "MEN ≈ 6."], kicker="US national survey, ages 25–49."))
light_look(EP, ORDER, reveal=())

BINS = ["1", "2–9", "10+"]                     # hook review 30.11.: 3 readable piles instead of 5 tiny bins
WOMEN = [18, 58, 24]                              # of 100 (17.7 / 28.6+29.2 / 11.6+12.9)
MEN = [11, 48, 41]                                # (11.2 / 22.3+25.8 / 12.5+28.3)
BX = [190, 540, 890]; PER, PITCH, DR = 10, 28, 10
ROW_Y = {"W": 790, "M": 1090}                      # baseline (bottom row) of each field

def dots(row):
    cnt = WOMEN if row == "W" else MEN; out = []
    for b, n in enumerate(cnt):
        for j in range(n):
            x = BX[b] - (PER - 1) * PITCH / 2 + (j % PER) * PITCH; y = ROW_Y[row] - (j // PER) * PITCH
            out.append((b, j, x, y))
    return out
DW, DM = dots("W"), dots("M")
MED_W = next(i for i, (b, j, x, y) in enumerate(DW) if sum(WOMEN[:b]) + j == 49)   # the 50th woman = median (in "2–9")
MED_M = next(i for i, (b, j, x, y) in enumerate(DM) if sum(MEN[:b]) + j == 49)

T_RAIN = S("setup") - .1; D_RAIN = 1.4           # the dots arrive after the hook
T_YOU = cue("hook", "your") - .1
T_HIGH = 1e9; T_LOCK = cue("hook", "Lock") - .1; T_14 = T_LOCK
T_FOCUS = cue("explain", "Each") - .1
T_MW = cue("reveal", "woman") - .1; T_MM = cue("reveal", "man") - .1
T_ONE = cue("spread", "Eighteen") - .1; T_15 = cue("spread", "Forty-one") - .1
T_SUM = cue("why", "Both") - .1; T_STAMP = cue("why", "rounding") - .1

def dot_xy(row, i, b, j, x, y, t):
    k = ease(clamp((t - T_RAIN - (i % 37) * .02 - (0 if row == "W" else .2)) / .5))
    return x, y - (1 - k) * 700, k > 0

GUESSES = [("10", 230, 640, .0), ("14", 860, 700, .12), ("20", 250, 1040, .24), ("8", 850, 1030, .36)]
def big_four(d, t):
    """frame 0 (hook review): a big "?" slams in, the series ring draws around it, typical guesses pop up around it
    and get struck through at "too high" - the real answer is held back until the reveal"""
    if t >= T_RAIN + .3: return
    a = 1 - clamp((t - T_RAIN) / .3)
    k = ease(clamp(t / .35)); s = 1.25 - .25 * k
    col = tuple(int(BG[c] + (INK[c] - BG[c]) * a) for c in range(3))
    if t >= T_LOCK: s *= 1 + .08 * math.sin(clamp((t - T_LOCK) / .35) * math.pi)   # "lock in": the ? pulses once
    d.text((540, 840), "?", font=F(BLK, int(520 * s)), fill=col, anchor="mm")
    if t >= .45:
        kk = ease(clamp((t - .45) / .6)); m = max(2, int(60 * kk))
        pts = [(540 + 210 * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * kk * q / (m - 1)), 850 + 250 * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * kk * q / (m - 1))) for q in range(m)]
        d.line(pts, fill=(232, 67, 42), width=16, joint="curve")
    gc = tuple(int(BG[c] + (MID[c] - BG[c]) * a) for c in range(3))
    for txt, x, y, t0 in GUESSES:
        if t < t0: continue
        k2 = ease(clamp((t - t0) / .3)); d.text((x, y), txt, font=F(BLK, int(140 * (.6 + .4 * k2))), fill=gc, anchor="mm")
        if t >= T_HIGH:
            k3 = ease(clamp((t - T_HIGH - .08 * GUESSES.index((txt, x, y, t0))) / .25)); w = 70 if len(txt) > 1 else 45
            if k3 > 0: d.line([x - w, y + 40, x - w + 2 * w * k3, y + 40 - 80 * k3], fill=SIG, width=14)
    d.text((540, 1180), "PARTNERS · TYPICAL WOMAN", font=F(MONO, 34), fill=col, anchor="mm")

def objects(L, d, t):
    cur = EP.current(t)
    big_four(d, t)
    if t < T_RAIN: return
    for row, field, cnt in (("W", DW, WOMEN), ("M", DM, MEN)):
        for b in range(len(BINS)):                                # bin floor lines + labels
            d.line([BX[b] - 150, ROW_Y[row] + 16, BX[b] + 150, ROW_Y[row] + 16], fill=MID, width=3)
            d.text((BX[b], ROW_Y[row] + 26), BINS[b], font=F(MONO, 34), fill=INK, anchor="ma")
        d.text((60, ROW_Y[row] - 6 * PITCH - 50), "WOMEN" if row == "W" else "MEN", font=F(BLK, 44), fill=INK)
        med = MED_W if row == "W" else MED_M
        for i, (b, j, x, y) in enumerate(field):
            x, y, on = dot_xy(row, i, b, j, x, y, t)
            if not on: continue
            col = INK
            if cur == "explain" and t >= T_FOCUS: col = INK if (row == "W" and i == 0) else MID
            if cur in ("reveal", "spread", "why"): col = MID
            if cur == "spread" and row == "W" and b == 0 and t >= T_ONE: col = SIG
            if cur == "spread" and row == "M" and b == 2 and t >= T_15: col = SIG
            d.ellipse([x - DR, y - DR, x + DR, y + DR], fill=col)

def shadowed(img, t):
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1200:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (10, 12))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * .25
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def ring_at(d, x, y, t0, t, r=26):
    if t < t0: return
    k = ease(clamp((t - t0) / .6)); m = max(2, int(60 * k))
    pts = [(x + r * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * k * q / (m - 1)), y + r * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * k * q / (m - 1))) for q in range(m)]
    d.line(pts, fill=(232, 67, 42), width=8, joint="curve")

def labels(d, t):
    cur = EP.current(t)
    if False and cur == "hook" and t >= T_YOU:                               # the YOU? pin slides along the bins
        you_marker(d, 840, 1000, t, T_YOU)
    if cur == "explain" and t >= T_FOCUS: ring_at(d, DW[0][2], DW[0][3], T_FOCUS, t)
    if cur == "reveal":
        if t >= T_MW:                                              # women: the median (4.3) sits inside "2–9"
            b, j, x, y = DW[MED_W]; ring_at(d, x, y, T_MW, t)
            d.text((BX[1] + 160, y), "≈ 4", font=F(BLK, 56), fill=SIG, anchor="lm")
        if t >= T_MM:                                              # men: the median (6.3) sits inside "5–9"
            b, j, x, y = DM[MED_M]; ring_at(d, x, y, T_MM, t)
            d.text((x, y - 40), "≈ 6", font=F(BLK, 56), fill=SIG, anchor="mb")
    if cur == "spread":
        if t >= T_ONE: d.text((BX[0], ROW_Y["W"] - 3 * PITCH - 6), "18", font=F(BLK, 64), fill=SIG, anchor="mb")
        if t >= T_15: d.text((BX[2], ROW_Y["M"] - 5 * PITCH - 20), "41", font=F(BLK, 64), fill=SIG, anchor="mb")
    if cur == "why" and t >= T_SUM:                                # the two totals should match: a big "≠" between the fields
        k = ease(clamp((t - T_SUM) / .35)); f = F(BLK, int(40 + 120 * k))
        d.text((990, (ROW_Y["W"] + ROW_Y["M"]) / 2 - 60), "≠", font=f, fill=SIG, anchor="rm")
    if cur == "why" and t >= T_STAMP: stamp_box(d, (540, 900), "ROUNDING UP?", t, T_STAMP, size=86)

def head(d, t, line, count=None):
    d.text((X0, 300), line, font=F(BLK, 84), fill=INK)
    if count is not None:
        d.text((X0, 400), "TYPICAL WOMAN · AND YOU?" if t < T_RAIN else "PEOPLE PER 100 · SURVEY", font=F(MONO, 34), fill=MID)

def draw(img, d, t, line, note="1 dot = 1 in 100 · schematic"):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line, 1); fig(d, note)

def push(img, t, line, beat, z0, z1, note="1 dot = 1 in 100 · schematic", fy=860):
    k = clamp((t - S(beat)) / max(.5, E(beat) + .3 - S(beat)))
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=z0 + (z1 - z0) * k, focus=(540, fy))
    head(ImageDraw.Draw(img), t, line, 1)

def sc_hook(img, d, t): push(img, t, "HOW MANY PARTNERS?", "hook", 1.0, 1.07)
def sc_setup(img, d, t):
    push(img, t, "AGES 25–49", "setup", 1.07, 1.0, note="CDC · NSFG 2015–2019")
    paper_card(img, t, cue("setup", "CDC") - .1, E("setup") + .1, "CDC / NCHS · KEY STATISTICS",
               "National Survey of Family Growth", "Family Growth",
               (cue("setup", "private") - .1, cue("setup", "private") + .4), foot="SELF-REPORTED · 2015–2019", y=500)
def sc_explain(img, d, t): push(img, t, "1 DOT = 1 IN 100", "explain", 1.0, 1.05)
def sc_reveal(img, d, t): push(img, t, "THE MIDDLE: 4 · 6" if t >= T_MM else "THE MIDDLE: 4", "reveal", 1.0, 1.05)
def sc_spread(img, d, t): push(img, t, "JUST ONE · 10 OR MORE", "spread", 1.05, 1.0)
def sc_why(img, d, t):                                 # payoff: slow pull back over both fields (rule 14)
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))          # linear to the last frame: never stands still
    camera(img, lambda L, dL: draw(L, dL, t, "SHOULD MATCH."), zoom=1.08 - .08 * k, focus=(540, 900))
    head(ImageDraw.Draw(img), t, "SHOULD MATCH.", 1)

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "explain": sc_explain, "reveal": sc_reveal, "spread": sc_spread, "why": sc_why}
FX = [(0.02, thud(.5), 0), (.5, whoosh(.4, .03), 0), (.12, pop(.1), .4), (.24, pop(.1), -.4), (.36, pop(.1), .4), (T_LOCK, thud(.35), 0), *[(T_RAIN + .1 + j * .04, tick(.014), -.6 + (j % 10) * .12) for j in range(30)],
      (T_YOU, pop(.14), 0), (T_FOCUS, pop(.12), 0), (T_MW - .05, thud(.45), -.3), (T_MM - .05, thud(.45), .3),
      (T_ONE, pop(.15), -.4), (T_15, pop(.15), .4), (T_STAMP, thud(.5), 0)]
if __name__ == "__main__": EP.run(FX)

"""NOT JUST YOU – No. 184 (STAND, 30.11.2026 – reach plan: back to "where do you stand" relationship data).
Have you looked through your partner's phone? Pew Research Center (2020), 4,860 US adults, Oct 2019: 34 % of partnered
adults have looked through their partner's phone without that person's knowledge – women 42 %, men 25 %; seven in ten
say it's rarely or never acceptable.
ONE continuous object: 100 phones (10 × 10), 1 phone = 1 in 100 (schematic). Cold open (motion from frame 0): the phones
drop in, 34 screens light up one after another, red ring around one lit phone, stamp "1 IN 3". Explain: one phone in
focus. Reveal on black: 42 lit (women) → 25 lit (men). Why: 70 phones get a "NOT OK" cross mark while the 34 stay lit –
the line most people draw, and the third who cross it."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import light_look, is_light, stamp, camera
from stand import stamp_box
import cute; cute.LOUD = -14
from doku import paper_card
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "explain": .3, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "explain", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 184, "THE PHONE", order=ORDER, dark=True, label="SURVEY · PEW 2019 · 4,860 US ADULTS",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("Pew Research Center (2020),", "Dating and Relationships in the Digital Age"),
                   music=dict(bpm=78, root=3, prog="minor", audio="doku"),
                   cover=dict(words=["HAVE YOU", "CHECKED THEIR", "PHONE?"], bait=["1 IN 3 HAVE."], kicker="People in a relationship, US survey."))
light_look(EP, ORDER, reveal=())

COLS, ROWS = 10, 10
PW, PH, GX, GY = 44, 56, 86, 64              # phone size and pitch (grid y 492–1127: clear of the note line at y 1146)
GX0, GY0 = 540 - (COLS - 1) * GX / 2, 520
def phone_xy(i): r, c = divmod(i, COLS); return GX0 + c * GX, GY0 + r * GY
# which phones light up: a fixed, spread-out order so "first 34", "first 42", "first 25" are nested and look random
ORDER_LIT = list(np.random.default_rng(184).permutation(100))
RANK = {p: k for k, p in enumerate(ORDER_LIT)}

T_BIG1 = S("setup") - .25                # 0 → T_BIG1: ONE big phone (concrete image), then it shrinks into the grid
T_DROP = T_BIG1 + .1
T_LIT0 = cue("explain", "Lit") - .1; D_LIT = 1.3               # 34 screens light up
T_RING = T_BIG1 + .5
T_STAMP = cue("explain", "three") - .05
T_EXPL = S("explain") - .05; T_FOCUS = cue("explain", "Each") - .1; T_LITDEF = cue("explain", "Lit") - .1
T_W = cue("reveal", "Women") - .1; T_M = cue("reveal", "Men") - .1
T_WHY = S("why") - .05; T_NOTOK = cue("why", "seven") - .1; T_CROSS = cue("why", "crosses") - .2
FOCUS = ORDER_LIT[0]

def lit_count(t):
    if t < T_LIT0: return 0
    if t < T_W: return int(round(34 * ease_io(clamp((t - T_LIT0) / D_LIT))))
    if t < T_M: return int(round(34 + 8 * ease_io(clamp((t - T_W) / .6))))
    if t < T_WHY: return int(round(42 - 17 * ease_io(clamp((t - T_M) / .6))))
    return int(round(25 + 9 * ease_io(clamp((t - T_WHY) / .6))))

def phone(d, x, y, lit, col_body, glow=0.0, focus=False):
    d.rounded_rectangle([x - PW / 2, y - PH / 2, x + PW / 2, y + PH / 2], radius=11, fill=col_body)
    scr = SIG if lit else (236, 236, 232)
    d.rounded_rectangle([x - PW / 2 + 5, y - PH / 2 + 8, x + PW / 2 - 5, y + PH / 2 - 11], radius=4, fill=scr)
    if lit:                                                     # a few message lines on the lit screen
        for j in range(3): d.line([x - PW / 2 + 11, y - PH / 2 + 18 + j * 10, x + PW / 2 - 12 - 6 * (j % 2), y - PH / 2 + 18 + j * 10], fill=WHITE, width=3)

def big_phone(d, t):
    """frame 0: one real-looking phone slides up into the hand position, the screen lights with a message, a red ring
    draws around the preview; from T_BIG1 it shrinks into its place in the grid (1 of 100)"""
    if t >= T_BIG1 + .5: return
    up = ease(clamp(t / .5)); s = 1.0 - .82 * ease_io(clamp((t - T_BIG1) / .5))
    fx, fy = phone_xy(FOCUS); cx = 540 + (fx - 540) * (1 - s) / .82; cy = 830 + (1 - up) * 300 + (fy - 830) * (1 - s) / .82
    w, h = 420 * s, 660 * s
    if 1.7 <= t < 2.2: cx += 9 * math.sin((t - 1.7) * 70) * (1 - (t - 1.7) / .5)   # buzz: the phone vibrates once
    d.rounded_rectangle([cx - w / 2 + 14 * s, cy - h / 2 + 18 * s, cx + w / 2 + 14 * s, cy + h / 2 + 18 * s], radius=int(46 * s), fill=(200, 200, 196))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=int(46 * s), fill=INK)
    lit = True
    d.rounded_rectangle([cx - w / 2 + 16 * s, cy - h / 2 + 40 * s, cx + w / 2 - 16 * s, cy + h / 2 - 40 * s], radius=int(24 * s),
                        fill=(250, 250, 248) if lit else (40, 40, 40))
    if s > .5:                                                   # lock screen: whose phone it is + the time
        d.text((cx, cy - h / 2 + 370 * s), "23:47", font=F(BLK, max(10, int(110 * s))), fill=INK, anchor="mm")
        d.text((cx, cy - h / 2 + 445 * s), "ALEX'S PHONE", font=F(MONO, max(10, int(30 * s))), fill=MID, anchor="mm")
        d.text((cx, cy + h / 2 - 90 * s), "LOCKED", font=F(MONO, max(10, int(26 * s))), fill=MID, anchor="mm")
    if lit and s > .3:                                           # notification bubble with a message preview
        k = ease(clamp((t - .55) / .3)); by = cy - h / 2 + (110 - 40 * (1 - k)) * s
        d.rounded_rectangle([cx - w / 2 + 34 * s, by, cx + w / 2 - 34 * s, by + 130 * s], radius=int(22 * s), fill=SIG)
        d.text((cx - w / 2 + 56 * s, by + 18 * s), "SAM · NOW", font=F(MONO, max(10, int(28 * s))), fill=WHITE)
        d.text((cx - w / 2 + 56 * s, by + 58 * s), "about last night...", font=F(BLK, max(10, int(40 * s))), fill=WHITE)
        if t >= .9 and s > .9:                                   # the series ring draws around the preview
            kk = ease(clamp((t - .9) / .6)); m = max(2, int(60 * kk)); rx, ry = (w / 2 - 10), 110 * s; ccx, ccy = cx, by + 65 * s
            pts = [(ccx + rx * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * kk * q / (m - 1)), ccy + ry * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * kk * q / (m - 1))) for q in range(m)]
            d.line(pts, fill=(232, 67, 42), width=16, joint="curve")

def objects(L, d, t):
    n = lit_count(t); cur = EP.current(t)
    if t < T_BIG1: big_phone(d, t); return
    for i in range(100):
        x, y = phone_xy(i)
        k = ease(clamp((t - T_DROP - (i % 10) * .02 - (i // 10) * .025) / .35)); y -= (1 - k) * 60   # drop-in, motion from frame 0
        body = INK
        if cur == "explain" and t >= T_FOCUS and i != FOCUS: body = MID
        if t < T_DROP + .4 and i == FOCUS: continue
        phone(d, x, y, RANK[i] < n, body)
    if cur == "why" and t >= T_NOTOK:                           # 70 of 100 say: not ok (schematic) – a small cross on the unlit ones
        m = int(70 * ease_io(clamp((t - T_NOTOK) / .9)))
        unl = [i for i in ORDER_LIT[::-1] if RANK[i] >= n][:m]
        for i in unl:
            x, y = phone_xy(i)
            d.line([x - 13, y - 13, x + 13, y + 13], fill=INK, width=5); d.line([x - 13, y + 13, x + 13, y - 13], fill=INK, width=5)
    big_phone(d, t)

def shadowed(img, t):
    if not is_light(EP, t):
        objects(img, ImageDraw.Draw(img), t); return
    L = Image.new("RGB", img.size, BG); objects(L, ImageDraw.Draw(L), t)
    a = np.asarray(L, np.int16); m = (np.abs(a - np.array(BG)).max(axis=2) > 10).astype(np.uint8) * 255
    m[:470] = 0; m[1290:] = 0
    M = Image.fromarray(m); sh = Image.new("L", img.size, 0); sh.paste(M, (14, 16))
    k = np.asarray(sh.filter(ImageFilter.GaussianBlur(12)), np.float32)[..., None] / 255 * .28
    out = np.asarray(img, np.float32) * (1 - k) + k * np.array(INK, np.float32)
    img.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))); img.paste(L, (0, 0), M)

def ring(d, t, i, t0, t1):
    """the series' red marker ring around one phone (draws itself in .6 s)"""
    if not (t0 <= t < t1): return
    x, y = phone_xy(i); k = ease(clamp((t - t0) / .6)); n = 60; m = max(2, int(n * k))
    pts = [(x + 40 * math.cos(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1)), y + 46 * math.sin(-math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1))) for j in range(m)]
    d.line(pts, fill=(232, 67, 42), width=10, joint="curve")

def labels(d, t):
    cur = EP.current(t)
    if T_STAMP <= t < E("explain") + .2: stamp_box(d, (540, 900), "1 IN 3", t, T_STAMP, size=110)
    ring(d, t, FOCUS, T_RING, S("setup"))
    ring(d, t, FOCUS, T_FOCUS, E("explain") + .1)
    if cur == "reveal":
        who = "WOMEN" if t < T_M else "MEN"
        d.text((540, 490), who, font=F(MONO, 40), fill=INK, anchor="mm")

def head(d, t, line):
    dark = not is_light(EP, t)
    d.text((X0, 300), line, font=F(BLK, 84), fill=WHITE if dark else INK)
    if t < T_BIG1: return
    d.text((X0, 400), "LOOKED WITHOUT ASKING", font=F(MONO, 34), fill=MID)
    d.text((X0 + 470, 386), f"{lit_count(t)}", font=F(BLK, 64), fill=SIG)

def draw(img, d, t, line, note="1 phone = 1 in 100 · schematic"):
    shadowed(img, t); d = ImageDraw.Draw(img); labels(d, t); head(d, t, line); fig(d, note)

def push(img, t, line, beat, z0, z1, note="1 phone = 1 in 100 · schematic", fy=860):
    k = clamp((t - S(beat)) / max(.5, E(beat) + .3 - S(beat)))
    camera(img, lambda L, dL: draw(L, dL, t, line, note), zoom=z0 + (z1 - z0) * k, focus=(540, fy))
    head(ImageDraw.Draw(img), t, line)

def sc_hook(img, d, t): push(img, t, "WOULD YOU LOOK?" if t < T_BIG1 else "THEIR PHONE?", "hook", 1.0, 1.08)
def sc_setup(img, d, t):
    push(img, t, "4,860 ADULTS", "setup", 1.08, 1.0, note="Pew Research Center · Oct 2019")
    paper_card(img, t, cue("setup", "Pew") - .1, E("setup") + .1, "PEW RESEARCH CENTER · 2020",
               "Dating and Relationships in the Digital Age", "Dating and Relationships",
               (cue("setup", "dating") - .1, cue("setup", "dating") + .4), foot="SURVEY · 4,860 U.S. ADULTS", y=520)
def sc_explain(img, d, t): push(img, t, "1 PHONE = 1 IN 100", "explain", 1.0, 1.06)
def sc_reveal(img, d, t): push(img, t, "WOMEN 42 · MEN 25" if t >= T_M else "WOMEN: 42", "reveal", 1.0, 1.05)
def sc_why(img, d, t):                               # payoff: slow camera pull back onto the whole grid (rule 14)
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))          # linear to the last frame: never stands still
    line = "7 IN 10: NOT OK." if t < T_CROSS else "1 IN 3 CROSSES IT."
    camera(img, lambda L, dL: draw(L, dL, t, line), zoom=1.06 - .06 * k, focus=(540, 860))
    head(ImageDraw.Draw(img), t, line)

EP.cuts = {k: "stay" for k in ORDER[1:]}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "explain": sc_explain, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.5, .05), 0), (.55, pop(.18), 0), (T_BIG1, whoosh(.5, .04), 0), *[(T_LIT0 + j * .045, tick(.016), -.6 + (j % 8) * .15) for j in range(34)], (T_STAMP, thud(.5), 0),
      (T_FOCUS, pop(.12), 0), (T_W - .05, thud(.45), -.3), (T_M - .05, thud(.45), .3),
      *[(T_NOTOK + j * .013, tick(.01), -.5 + (j % 10) * .1) for j in range(0, 70, 3)], (T_CROSS, pop(.16), 0)]
if __name__ == "__main__": EP.run(FX)

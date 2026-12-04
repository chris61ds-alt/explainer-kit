"""NOT JUST YOU – No. 191 (STANDARD, 04.12.2026 – new style B: terminal / glitch).
CrowdStrike outage, 19 July 2024: update pushed 04:09 UTC, fixed 05:27 UTC (78 min); ~8.5 million Windows devices crashed
(Microsoft: <1 % of all Windows machines); >3,400 US flights cancelled (FlightAware); ~$5.4 bn direct loss for the US
Fortune 500 excl. Microsoft (Parametrix).
ONE continuous object: a terminal log on top and a wall of small screens below that turn blue one by one (schematic);
in the reveal the camera pulls back from the blue wall into a field of 10,000 grey screens where under 1 % are blue.
Whole episode is dark (no light_look): drawn in the light domain, the pipeline flips lightness → black terminal look."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from tips import *
from fx2 import camera
from stand import stamp_box
import cute; cute.LOUD = -14
from cute import ease_io, clamp, ease
HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = "terminal"                     # style mix (REGELN 04.12.): dark by design
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "setup": .3, "fallout": .3, "reveal": .85, "why": .1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["hook", "setup", "fallout", "reveal", "why", "end"]
EP = ThreadEpisode(TL, 191, "ONE UPDATE", order=ORDER, dark=True, label="DATA · MICROSOFT · FLIGHTAWARE · PARAMETRIX · 2024",
                   chapters={k: "" for k in ORDER[:-1]},
                   sources=("The Register 2024 · Microsoft ·", "FlightAware · Parametrix"),
                   music=dict(bpm=96, root=1, prog="minor", audio="doku"),
                   cover=dict(words=["ONE UPDATE.", "78 MINUTES.", "8.5 MILLION DEAD PCs."], bait=["UNDER 1% OF WINDOWS."], kicker="19 July 2024."))

# light-domain colours (the dark pipeline flips lightness, keeps hue)
PAPER = BG; TXT = INK
BLUE = (40, 120, 255)                # → a lighter "blue screen" after the flip
GREY = (200, 200, 196)
rng = np.random.default_rng(191)
GW, GH = 20, 10                       # wall of 200 screens
ORDER_W = list(rng.permutation(GW * GH))
RANKW = {p: k for k, p in enumerate(ORDER_W)}
WX0, WY0, WP = 70, 800, 47            # wall origin and pitch
def wall_xy(i): r, c = divmod(i, GW); return WX0 + c * WP, WY0 + r * WP

T_CRASH0, T_CRASH1 = -1.2, cue("hook", "down") + .1        # the wall turns blue during the hook
def blue_n(t): return int(GW * GH * ease_io(clamp((t - T_CRASH0) / max(.3, T_CRASH1 - T_CRASH0))))
def crashed(t): return int(8_500_000 * blue_n(t) / (GW * GH))

LOG = [(-9, "$ push channel-file 291 --all-hosts"), (-9, "04:09 UTC  deploying ..."), (-9, "[!] host 0001  BSOD  restart loop"),
       (.5, "[!] host 0002  BSOD  restart loop"), (1.1, "[!] host 0003  BSOD  restart loop"),
       (cue("setup", "seventy") - .1, "05:27 UTC  revert  (78 min)")]
def typed(s, t, t0, cps=40): return s[:max(0, int((t - t0) * cps))]

def objects(L, d, t):
    # terminal log
    y = 540
    for t0, s in LOG:
        if t >= t0:
            col = SIG if s.startswith("[!]") else TXT
            d.text((70, y), typed(s, t, t0), font=F(MONO, 30), fill=col); y += 44
    # wall of screens
    nb = blue_n(t)
    for i in range(GW * GH):
        x, yy = wall_xy(i)
        b = RANKW[i] < nb
        d.rectangle([x, yy, x + WP - 9, yy + WP - 15], fill=BLUE if b else GREY)
        if b and WP > 30: d.text((x + 6, yy + 4), ":(", font=F(BLK, 18), fill=PAPER)

def field(d, t, k):
    """reveal: the 200-screen wall shrinks into a field of 100 x 100 screens; under 1 % blue"""
    n, pitch = 100, 9.4
    x0, y0 = 70, 560
    blue = set((r, c) for r in range(9) for c in range(9)) | {(9, 0), (9, 1), (9, 2), (9, 3)}   # 85 of 10,000 = 0.85 % (schematic)
    a = ease(clamp(k))
    for r in range(n):
        for c in range(n):
            x = x0 + c * pitch; y = y0 + r * pitch
            if y > 1250: continue
            col = BLUE if (r, c) in blue else tuple(int(PAPER[q] + (GREY[q] - PAPER[q]) * a) for q in range(3))
            d.rectangle([x, y, x + pitch - 2, y + pitch - 2], fill=col)

def glitch(img, t, events):
    """short slice shifts + RGB split right after an event"""
    for te in events:
        if 0 <= t - te < .18:
            a = np.asarray(img).copy(); r = np.random.default_rng(int(te * 100) + int(t * 30))
            for _ in range(4):
                y0 = int(r.integers(480, 1250)); h = int(r.integers(10, 40)); a[y0:y0 + h] = np.roll(a[y0:y0 + h], int(r.integers(-60, 60)), axis=1)
            a[..., 0] = np.roll(a[..., 0], 5, axis=1)
            img.paste(Image.fromarray(a)); return

def head(d, t, line, counter=True):
    d.text((X0, 300), line, font=F(BLK, 84), fill=TXT)
    if counter:
        d.text((X0, 400), "CRASHED", font=F(MONO, 34), fill=MID)
        d.text((X0 + 190, 386), f"{crashed(t):,}", font=F(BLK, 64), fill=SIG)

NOTE = "schematic · 1 screen = many devices"
def view(img, t, line, zoom=1.0, focus=(540, 860), note=NOTE, counter=True, fieldk=None, stamps=()):
    def draw(L, dL):
        if fieldk is None: objects(L, dL, t)
        else: field(dL, t, fieldk)
        for (txt, pos, t0, size) in stamps:
            if t >= t0: stamp_box(dL, pos, txt, t, t0, size=size, ang=-7)
        head(dL, t, line, counter); fig(dL, note)
    camera(img, draw, zoom=zoom, focus=focus)
    head(ImageDraw.Draw(img), t, line, counter)
def prog(t, b): return clamp((t - S(b)) / max(.5, E(b) + .3 - S(b)))
EVENTS = [.1, .5, 1.1, 1.7, T_CRASH1 - .1, cue("fallout", "Airports") - .05, cue("reveal", "less") - .1]

def sc_hook(img, d, t):
    view(img, t, "ONE UPDATE.", 1.06 - .06 * clamp(t / S("setup")))
    glitch(img, t, EVENTS)
def sc_setup(img, d, t):
    view(img, t, "78 MINUTES", 1.0 + .03 * prog(t, "setup"), note="The Register · CrowdStrike timeline")
def sc_fallout(img, d, t):
    st = [("AIRPORTS", (300, 900), cue("fallout", "Airports") - .05, 60), ("BANKS", (760, 860), cue("fallout", "Banks") - .05, 60),
          ("HOSPITALS", (420, 1010), cue("fallout", "hospitals") - .05, 60), ("EMERGENCY LINES", (640, 1120), cue("fallout", "emergency") - .05, 52),
          ("3,400+ FLIGHTS CANCELLED", (540, 760), cue("fallout", "flights") - .1, 50)]
    view(img, t, "EVERYTHING STOPS", 1.03 - .03 * prog(t, "fallout"), stamps=st, note="FlightAware via ASIS · 19 July 2024")
    glitch(img, t, EVENTS)
def sc_reveal(img, d, t):
    k = clamp((t - S("reveal") + .1) / .9)
    if k < .15: view(img, t, "BUT HOW MANY?", 1.0)
    else:
        st = [("< 1%", (700, 900), cue("reveal", "one") - .1, 130)]
        view(img, t, "UNDER 1% OF WINDOWS", 1.0 + .04 * prog(t, "reveal"), fieldk=(k - .15) / .85, stamps=st,
             note="Microsoft · field schematic: 85 of 10,000 blue")
    glitch(img, t, EVENTS)
def sc_why(img, d, t):                     # payoff: the bill types out in the terminal; slow push to the last frame
    k = clamp((t - S("why")) / max(1.0, TL.total - S("why")))
    def draw(L, dL):
        field(dL, t, 1.0)
        dL.rectangle([60, 700, 1020, 1000], fill=PAPER, outline=TXT, width=3)
        dL.text((90, 730), typed("$ invoice --fortune500 --excl microsoft", t, S("why")), font=F(MONO, 28), fill=TXT)
        if t >= cue("why", "five") - .2:
            dL.text((540, 880), typed("$5.4 BILLION", t, cue("why", "five") - .2, 18), font=F(BLK, 120), fill=SIG, anchor="mm")
        head(dL, t, "THE BILL", False); fig(dL, "Parametrix estimate · US Fortune 500 excl. Microsoft")
    camera(img, draw, zoom=1.0 + .07 * k, focus=(540, 860))
    head(ImageDraw.Draw(img), t, "THE BILL", False)

EP.cuts = {"setup": "stay", "fallout": "stay", "reveal": "cut", "why": "stay"}
EP.scenes = {"hook": sc_hook, "setup": sc_setup, "fallout": sc_fallout, "reveal": sc_reveal, "why": sc_why}
FX = [(0.02, whoosh(.4, .05), 0), *[(t0, tick(.012), -.3) for t0, _ in LOG if t0 > 0], *[(T_CRASH0 + .1 * j, tick(.01), -.5 + .1 * (j % 10)) for j in range(22)],
      (T_CRASH1 - .1, thud(.6), 0), (cue("fallout", "Airports") - .05, thud(.4), -.3), (cue("fallout", "Banks") - .05, thud(.4), .3),
      (cue("fallout", "hospitals") - .05, thud(.4), -.2), (cue("fallout", "emergency") - .05, thud(.4), .2), (cue("fallout", "flights") - .1, thud(.45), 0),
      (cue("reveal", "less") - .1, whoosh(.6, .04), 0), (cue("reveal", "one") - .1, thud(.5), 0), (cue("why", "five") - .2, thud(.55), 0)]
if __name__ == "__main__": EP.run(FX)

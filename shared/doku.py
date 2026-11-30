"""Doku look (26.11.2026, after Chris' reference reel 'Teotihuacan' by @jimswormhole): real archive pictures instead of
drawn objects. Full-bleed pictures with a slow camera (Ken Burns), earthy grade + vignette + moving film grain,
a place/year tag top left (mono, gold box), a small credit line vertical at the left edge (TITLE · ARTIST · LICENCE),
word-by-word captions in white with gold accent words, quote/number cards, and ONE continuous gold element over all
pictures (rule 12 for kind 'doku': e.g. a price line) – pictures may cut, the gold element stays.

    from doku import *
    EP = DokuEpisode(TL, 163, "MARY'S CANDLE", order=ORDER, img_dir=..., credits=...)
    EP.shots = [Shot("cold", "wright", (.62, .40, 1.25), (.55, .48, 1.45), tag="ENGLAND · 1800", credit="..."), ...]
    EP.overlay = fn(img, d, t)          # counters, the continuous gold element
    EP.accent = {"cold": ["1800"], ...} # caption words in gold
    EP.run(FX)

Pictures: Wikimedia Commons (public domain / CC0 / CC BY) via tools/wikimedia.py, credits kept in img/credits.json.
Only standard thumbnail widths (500/960/1280/1920 px) – other sizes get HTTP 429 from Wikimedia."""
import os, sys, json, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swiss
from swiss import Episode
from cute import F, BLK, BOLD, MONO, W, H, FPS, clamp, ease, ease_io, lerp, mix

GOLD = (222, 178, 92)
GOLD_D = (150, 118, 60)
WHITE = (250, 246, 238)
SHADE = (14, 11, 8)
import cute
cute.PAPER = np.zeros_like(cute.PAPER)                 # doku has its own moving film grain; the static paper grain cost ~45 MiB
TAG_Y, CAP_Y, CAP_W = 236, 1385, 840         # 30.11.2026 (expert debate): subtitle zone y 1290–1480, x 60–900 (clear of the platform UI)
COND = "Roboto-Condensed-Bold.woff"          # hook line
SUB_ZONE = (1290, 1480)                       # nothing but subtitles may be drawn here (rulecheck 'S zone')
CARD_W, CARD_H, CARD_Y = 960, 600, 880          # mode 'card': max card size and centre (between tag/counter and subtitles)          # top UI ends ~200, bottom UI starts ~1480 (SAFE_B)


class Shot:
    """one picture: from/to = (focus x 0..1, focus y 0..1, zoom ≥ 1 relative to 'cover'); mode 'cover' (full bleed),
    'fit' (whole picture on black, e.g. the Earth at night) or 'card' (whole picture as a card on its own blurred copy); grade = (brightness, warmth 0..1, sepia 0..1)"""
    def __init__(self, beat, img, a, b, tag="", credit="", start=None, mode="cover", grade=(.82, .35, 0.0), flicker=0.0, ghost=0.0):
        self.beat, self.img, self.a, self.b, self.tag, self.credit = beat, img, a, b, tag, credit
        self.start, self.mode, self.grade, self.flicker = start, mode, grade, flicker
        self.ghost = ghost                                  # > 0: the picture smears sideways (long exposure, "blink and you blur")


_VIG = None
def vignette():
    global _VIG
    if _VIG is None:
        Y, X = np.ogrid[:H, :W]
        r = np.sqrt(((X - W / 2) / (W * .62)) ** 2 + ((Y - H * .46) / (H * .62)) ** 2)
        _VIG = np.clip(1.08 - .55 * r ** 2.2, .25, 1)[..., None].astype(np.float32)
    return _VIG

GFX_FPS = 12                                  # 28.11.2026 (Vox): graphics (tags, meters, cards, stamps) step at 12 fps
def gfx_t(t):
    """time quantised to GFX_FPS – the slightly choppy 'hand-made' motion of explainer graphics; pictures stay at 30 fps"""
    return math.floor(t * GFX_FPS + 1e-6) / GFX_FPS

_DUST = None
def dust(t):
    """motion background (28.11.2026, Vox): drifting soft specks + a slowly breathing warm light leak, added under the
    graphics so a picture never looks frozen. Subtle on purpose (amplitude ~6/255)."""
    global _DUST
    if _DUST is None:
        g = np.random.default_rng(11)
        _DUST = dict(p=g.random((34, 2)) * [W, H], v=(g.random((34, 2)) - .5) * [14, 22], r=2 + g.random(34) * 5, a=.4 + g.random(34) * .6,
                     ph=g.random(34) * 6.28)
        Y, X = np.ogrid[:H // 8, :W // 8]
        _DUST["leak"] = np.exp(-(((X - W / 16) / (W / 10)) ** 2 + ((Y - H / 40) / (H / 9)) ** 2)).astype(np.float32)
    D = _DUST; small = Image.new("L", (W // 2, H // 2), 0); dr = ImageDraw.Draw(small)
    for (x, y), (vx, vy), r, a, ph in zip(D["p"], D["v"], D["r"], D["a"], D["ph"]):
        px = (x + vx * t) % W / 2; py = (y + vy * t) % H / 2; al = a * (.6 + .4 * math.sin(t * 1.3 + ph))
        dr.ellipse([px - r, py - r, px + r, py + r], fill=int(255 * al))
    sp = np.asarray(small.filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255 * 7
    leak = np.asarray(Image.fromarray((D["leak"] * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255
    leak = leak * (5 + 4 * math.sin(t * .7)) * np.array([1.0, .75, .45], np.float32)
    return sp + leak

_BAND = None
def sub_band(img):
    """soft dark band behind the subtitle zone, so words never sit on a busy picture"""
    global _BAND
    if _BAND is None:
        y = np.arange(H, dtype=np.float32); y0, y1 = SUB_ZONE
        a = np.clip(1 - np.maximum(y0 - y, y - y1) / 90, 0, 1) * .55
        _BAND = Image.fromarray((np.repeat(a[:, None], W, 1) * 255).astype(np.uint8), "L")
    img.paste((6, 8, 10), (0, 0, W, H), _BAND)

_GRAIN = None
GRAIN_SIGMA, GRAIN_STEP = 3.0, 3            # film grain: strength and frames per grain pattern (10 fps)
def grain(fr):
    """moving film grain: 4 pre-made, slightly soft half-res noise patterns, a new one every GRAIN_STEP frames.
    Grain is expensive for H.264 (156 MiB at sigma 7 / every frame) – keep it subtle the real size driver was the static paper grain of cute.py (doku: off, ~65 → ~22 MiB)."""
    global _GRAIN
    if _GRAIN is None:
        g = np.random.default_rng(7)
        _GRAIN = []
        for _ in range(4):
            n = Image.fromarray(np.clip(g.normal(128, 40, (H // 2, W // 2)), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))
            n = (np.asarray(n, np.float32) - 128) / 40 * GRAIN_SIGMA
            _GRAIN.append(n.repeat(2, 0).repeat(2, 1)[..., None])
    return _GRAIN[(fr // GRAIN_STEP) % 4]


def text_shadow(img, xy, text, font, fill, anchor="la", blur=10, strength=200):
    """text with a soft dark shadow (readable on any picture)"""
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = d.textbbox(xy, text, font=font, anchor=anchor)
    pad = blur * 3; box = (int(x0 - pad), int(y0 - pad), int(x1 + pad), int(y1 + pad))
    m = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0)
    ImageDraw.Draw(m).text((xy[0] - box[0], xy[1] - box[1] + 4), text, font=font, fill=strength, anchor=anchor)
    m = m.filter(ImageFilter.GaussianBlur(blur))
    img.paste(Image.new("RGB", m.size, SHADE), box[:2], m)
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor=anchor)


def sub_word(img, xy, text, font, fill):
    """subtitle word: soft shadow (blur 10, α .6) + 3 px dark stroke, no band (expert debate 30.11.2026)"""
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = d.textbbox(xy, text, font=font)
    pad = 30; box = (int(x0 - pad), int(y0 - pad), int(x1 + pad), int(y1 + pad))
    m = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0)
    ImageDraw.Draw(m).text((xy[0] - box[0], xy[1] - box[1] + 4), text, font=font, fill=153, stroke_width=3, stroke_fill=153)
    m = m.filter(ImageFilter.GaussianBlur(10))
    img.paste(Image.new("RGB", m.size, (0, 0, 0)), box[:2], m)
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, stroke_width=3, stroke_fill=(10, 10, 12))


def tag(img, d, text, k=1.0, x=60, y=TAG_Y):
    """place / year tag, top left: mono caps in a gold box"""
    if k <= 0 or not text: return
    f = F(MONO, 34); w = d.textlength(text, font=f)
    dx = -(1 - ease(k)) * 40
    d.rectangle([x + dx, y, x + dx + w + 30, y + 54], fill=GOLD)
    d.text((x + dx + 15, y + 25), text, font=f, fill=SHADE, anchor="lm")


def credit(img, d, text, k=1.0, x=22, y1=1440):
    """credit line, unobtrusive (Chris 26.11.2026): small mono text, vertical along the left edge (reads bottom → top),
    half transparent, no frame. Format: TITLE · ARTIST · LICENCE"""
    if k <= 0 or not text: return
    f = F(MONO, 17); w = int(d.textlength(text, font=f)) + 8
    while w > 1180 and f.size > 12: f = F(MONO, f.size - 1); w = int(d.textlength(text, font=f)) + 8
    lay = Image.new("RGBA", (w, 28), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((4, 14), text, font=f, fill=(225, 212, 185, int(150 * k)), anchor="lm", stroke_width=1, stroke_fill=(10, 8, 6, int(90 * k)))
    lay = lay.rotate(90, expand=True)
    img.paste(lay, (x, y1 - lay.size[1]), lay)


class DokuEpisode(Episode):
    def __init__(self, TL, no, title, order, img_dir, credits=None, **kw):
        super().__init__(TL, no, title, chapters={k: "" for k in order[:-1]}, order=order, dark=False, **kw)
        self.dir = img_dir; self._img = {}; self.shots = []; self.overlay = None; self.accent = {}
        self.under = None                                   # fn(img, t): drawn on the picture, under tag/credit/overlay
        self.payoff = None                                  # (t0, z1): camera pulls back from z1 to 1 from t0 (rule 14)
        self.counter_list = []
        self.credits = json.load(open(credits)) if credits and os.path.exists(credits) else {}

    # ---- pictures ------------------------------------------------------------------------------------
    def pic(self, name):
        if name not in self._img:
            base, _, fx = name.partition("@")
            im = Image.open(os.path.join(self.dir, base + ".jpg")).convert("RGB")
            if fx == "sketch": im = sketch(im)
            elif fx == "lines": im = line_drawing(im)
            self._img[name] = im
        return self._img[name]

    def shot_times(self):
        out = []
        for s in self.shots:
            t0 = s.start if s.start is not None else self.TL.S(s.beat) - .05
            out.append(max(0.0, t0))
        return out

    def shot_at(self, t):
        ts = self.shot_times(); i = 0
        for j, t0 in enumerate(ts):
            if t >= t0: i = j
        t1 = ts[i + 1] if i + 1 < len(ts) else self.TL.total
        return i, ts[i], t1

    def render_shot(self, s, k, t):
        """Ken Burns: focus/zoom eased from s.a to s.b over the shot (k = 0..1)"""
        im = self.pic(s.img); iw, ih = im.size; e = ease_io(k)
        fx, fy, z = (lerp(p, q, e) for p, q in zip(s.a, s.b))
        if s.mode == "card": return self.render_card(s, im, z, t)
        if s.mode == "fit":
            sc = W / iw * z; bg = Image.new("RGB", (W, H), (0, 0, 0))
        else:
            sc = max(W / iw, H / ih) * z; bg = None
        cw, ch = W / sc, H / sc
        cx = fx * iw if s.mode == "fit" else min(max(fx * iw, cw / 2), iw - cw / 2)
        cy = fy * ih if s.mode == "fit" else min(max(fy * ih, ch / 2), ih - ch / 2)
        x0, y0 = cx - cw / 2, cy - ch / 2
        out = im.transform((W, H), Image.AFFINE, (1 / sc, 0, x0, 0, 1 / sc, y0), resample=Image.BILINEAR, fillcolor=(0, 0, 0))
        b, warm, sep = s.grade
        a = np.asarray(out, np.float32)
        if sep:
            g = a @ np.array([.299, .587, .114], np.float32); sepia = np.stack([g * 1.0, g * .86, g * .66], -1)
            a = a * (1 - sep) + sepia * sep
        if warm: a = a * np.array([1 + .08 * warm, 1 + .01 * warm, 1 - .12 * warm], np.float32)
        fl = 1 + s.flicker * (.05 * math.sin(t * 19) + .035 * math.sin(t * 31 + 1) + .02 * math.sin(t * 47))
        a = a * b * fl
        if s.ghost:                                         # double exposure drifting apart over the shot
            dx = int(s.ghost * 60 * ease_io(k)) + 1
            a = a * .55 + np.roll(a, dx, axis=1) * .25 + np.roll(a, -dx // 2, axis=1) * .2
        return a

    def screen_xy(self, t, u, v):
        """image point (u, v in 0..1 of the CURRENT shot's picture) → screen px, following the Ken Burns move and the payoff
        pulse zoom (29.11.2026: traces that stick to a detail, like the ahq2020 'this shadow' reel)"""
        i, t0, t1 = self.shot_at(t); s = self.shots[i]
        im = self.pic(s.img); iw, ih = im.size; e = ease_io(min(max((t - t0) / max(.5, t1 - t0), 0), 1))
        fx, fy, z = (lerp(p, q, e) for p, q in zip(s.a, s.b))
        sc = max(W / iw, H / ih) * z; cw, ch = W / sc, H / sc
        cx = min(max(fx * iw, cw / 2), iw - cw / 2); cy = min(max(fy * ih, ch / 2), ih - ch / 2)
        x, y = (u * iw - (cx - cw / 2)) * sc, (v * ih - (cy - ch / 2)) * sc
        zp = self.pulse_zoom(t)
        return W / 2 + (x - W / 2) * zp, H / 2 + (y - H / 2) * zp

    def render_card(self, s, im, z, t):
        """mode 'card' (26.11.2026, after the 'Fehler in der Matrix' reel): the WHOLE picture as a card in the middle, behind it
        the same picture enlarged, blurred and darkened. For small or wide archive pictures that would get mushy when cropped.
        z (from the shot's a/b) gently scales the card; the background drifts slowly."""
        key = ("bg", s.img)
        if key not in self._img:
            iw, ih = im.size; sc = max(W / iw, H / ih) * 1.15
            bg = im.resize((int(iw * sc), int(ih * sc)), Image.BILINEAR)
            bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
            self._img[key] = np.asarray(bg.filter(ImageFilter.GaussianBlur(28)), np.float32) * .45
        a = self._img[key].copy()
        iw, ih = im.size; sc = min(CARD_W / iw, CARD_H / ih) * z
        cw, ch = int(iw * sc), int(ih * sc)
        card = np.asarray(im.resize((cw, ch), Image.BILINEAR), np.float32)
        x0, y0 = (W - cw) // 2, int(CARD_Y - ch / 2)
        # soft shadow under the card
        sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle([x0 + 8, y0 + 18, x0 + cw + 8, y0 + ch + 18], fill=170)
        sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(22)), np.float32)[..., None] / 255
        a = a * (1 - sh)
        ys, ye = max(0, y0), min(H, y0 + ch); xs, xe = max(0, x0), min(W, x0 + cw)
        a[ys:ye, xs:xe] = card[ys - y0:ye - y0, xs - x0:xe - x0]
        b, warm, sep = s.grade
        if sep:
            g = a @ np.array([.299, .587, .114], np.float32); a = a * (1 - sep) + np.stack([g, g * .86, g * .66], -1) * sep
        if warm: a = a * np.array([1 + .08 * warm, 1 + .01 * warm, 1 - .12 * warm], np.float32)
        return a * b

    def camera(self, img, t):
        """payoff camera (rule 14): slow pull back on the final picture"""
        if not self.payoff: return
        t0, z1 = self.payoff
        if t < t0: return
        z = lerp(z1, 1.0, ease_io((t - t0) / 2.2))
        if z <= 1.001: return
        cw, ch = W / z, H / z
        img.paste(img.crop((int((W - cw) / 2), int((H - ch) * .45), int((W + cw) / 2), int((H - ch) * .45 + ch))).resize((W, H), Image.BILINEAR))

    # ---- captions: word by word, 1-3 words per page, gold accents ----------------------------------------
    def pages(self, key):
        b = self.TL.T[key]; words = b["text"].split(); out, cur = [], []
        for w_ in words:
            cur.append(w_)
            if len(cur) == 3 or w_[-1] in ".,?!" or (len(cur) == 2 and len(" ".join(cur)) > 13):
                out.append(cur); cur = []
        if cur: out.append(cur)
        return out

    def caption(self, img, t):
        # 30.11.2026 (expert debate, 4 rounds): no band behind the subtitles any more. 1–3 words, 84 px, 3 px dark stroke +
        # soft shadow (blur 10, α .6). A box (#111, α .55, r 12) only where the picture behind the line is busy
        # (luma std > .18 – newsprint, engravings, satellite), decided once per subtitle page so it never flickers.
        TL = self.TL; key = TL.current(t)
        if not key or key == "end" or TL.T[key].get("mute"): return
        b = TL.T[key]
        if t > b["start"] + b["dur"] + .35: return
        txt = b["text"]; pos = (t - b["start"]) / max(.01, b["dur"]) * len(txt)
        c = 0; page = None
        for pg in self.pages(key):
            s = " ".join(pg); i = txt.find(s, c)
            if i <= pos + 1: page = (pg, i)
            c = i + len(s)
        if not page: return
        pg, i0 = page; f = F(BLK, 84)
        acc = [a.lower() for a in self.accent.get(key, [])]
        d = ImageDraw.Draw(img)
        # Chris 26.11.2026: subtitles BREAK into lines instead of running over the edge. Max width CAP_W (keeps clear of
        # the frame and of Instagram's buttons on the right); a single word that is still too wide gets a smaller size.
        while max(d.textlength(w_, font=f) for w_ in pg) > CAP_W and f.size > 40: f = F(BLK, f.size - 4)
        lines, cur = [], []
        for w_ in pg:
            if cur and d.textlength(" ".join(cur + [w_]), font=f) > CAP_W: lines.append(cur); cur = []
            cur.append(w_)
        lines.append(cur)
        lh = f.size * 1.12; y = CAP_Y - (len(lines) - 1) * lh / 2
        hk = getattr(self, "hook_caption", None)                    # 29.11.2026: the opening line big in the middle (ahq2020 style)
        if hk and key == hk.get("beat", "cold") and t < hk.get("until", 99):
            f = F(COND, hk.get("size", 120)); lines, cur = [], []
            pg = [w_.upper() for w_ in pg]
            for w_ in pg:
                if cur and d.textlength(" ".join(cur + [w_]), font=f) > CAP_W: lines.append(cur); cur = []
                cur.append(w_)
            lines.append(cur); lh = f.size * 1.0; y = hk.get("y", 960) - (len(lines) - 1) * lh / 2
        hook = bool(hk and key == hk.get("beat", "cold") and t < hk.get("until", 99))
        if not hook:                                                  # busy background → box, decided once per page
            bx = getattr(self, "_capbox", None)
            if bx is None: bx = self._capbox = {}
            kk = (key, i0)
            if kk not in bx:
                y0_, y1_ = int(y - 10), int(y + len(lines) * lh + 10)
                reg = np.asarray(img.crop((60, max(0, y0_), 900, min(H, y1_))).convert("L"), np.float32) / 255
                bx[kk] = reg.size > 0 and reg.std() > .18
            if bx[kk]:
                ww = max(d.textlength(" ".join(ln), font=f) for ln in lines)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                ImageDraw.Draw(lay).rounded_rectangle([W / 2 - ww / 2 - 22, y - 12, W / 2 + ww / 2 + 22, y + (len(lines) - 1) * lh + f.size * 1.1],
                                                      radius=12, fill=(17, 17, 17, 140))
                img.paste(lay, (0, 0), lay)
        c = i0
        for ln in lines:
            x = W / 2 - d.textlength(" ".join(ln), font=f) / 2
            for w_ in ln:
                clean = re.sub(r"[^\w']", "", w_).lower()
                gold = any(clean and clean in a.split() for a in acc)
                if c <= pos: sub_word(img, (x, y), w_, f, GOLD if gold else WHITE)
                x += d.textlength(w_ + " ", font=f); c += len(w_) + 1
            y += lh

    # ---- frame -------------------------------------------------------------------------------------------
    def draw(self, img, d, t):
        fr = int(round(t * FPS))
        i, t0, t1 = self.shot_at(t); s = self.shots[i]
        a = self.render_shot(s, (t - t0) / max(.5, t1 - t0), t)
        if i > 0 and t - t0 < .22:                                   # short dissolve between pictures
            p = self.shots[i - 1]; tp = self.shot_times()[i - 1]
            pa = self.render_shot(p, (t - tp) / max(.5, t0 - tp), t); k = ease((t - t0) / .22)
            a = pa * (1 - k) + a * k
        ins = None                                                   # cut-aways (film / newspaper / photo board), 26.11.2026
        for c in getattr(self, "inserts", ()):
            if c[0] - .18 <= t < c[1] + .18: ins = c; break
        if ins:
            tl = min(max(t - ins[0], 0), ins[1] - ins[0] - .001); f = ins[2].render(tl, tl / max(.01, ins[1] - ins[0]))
            w_in = clamp((t - ins[0] + .18) / .18) * clamp((ins[1] + .18 - t) / .18)
            a = a * (1 - w_in) + f * w_in
            if not (ins[0] <= t < ins[1]): ins = None
        z = self.pulse_zoom(t)
        a = a * vignette() + grain(fr) + dust(t)
        img.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
        if z > 1.002:
            cw, ch = W / z, H / z
            img.paste(img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H - ch) / 2 + ch))).resize((W, H), Image.BILINEAR))
        if self.under: self.under(img, t)
        self.camera(img, t)
        d = ImageDraw.Draw(img); tg = gfx_t(t)                       # graphics at 12 fps (Vox), subtitles stay smooth
        if ins:
            if ins[3]: tag(img, d, ins[3], (tg - ins[0]) / .3)
            if ins[4]: credit(img, d, ins[4])
        else:
            tag(img, d, s.tag, (tg - t0) / .3 if i else 1)
            credit(img, d, s.credit or self.credit_of(s.img), clamp((tg - t0) / .3) if i else 1)
        if self.overlay: self.overlay(img, d, tg)
        self.caption(img, t)

    def credit_of(self, name):
        c = self.credits.get(name)
        if not c: return ""
        title = re.sub(r"^File:|\.(jpg|png|jpeg)$", "", c["title"], flags=re.I)
        return f"{title[:46].upper()} · {c.get('artist', '')[:28].upper()} · {c['license'].upper()}"

    def counters(self): return list(self.counter_list)

    def shot_fx(self, snd):
        """a soft sound on every picture change inside a beat (beat starts already get EP.cut_fx)"""
        starts = {round(self.TL.S(k) - .05, 2) for k in self.order if k in self.TL.T}
        return [(t, snd, 0) for t in self.shot_times()[1:] if round(t, 2) not in starts and t > .1]

    def make_cover(self, path, words=None, kicker=None):
        """cover = the first picture, darkened, with the question (rule 3) – key content inside the 1080x1440 centre"""
        spec = dict(self.cover_spec or {}); words = words or spec.get("words", [self.title]); kicker = kicker or spec.get("kicker", "")
        s = self.shots[0]; a = self.render_shot(Shot(s.beat, s.img, s.b, s.b, grade=(s.grade[0] * .8,) + tuple(s.grade[1:])), 1, 0)
        img = Image.fromarray(np.clip(a * vignette() + grain(0), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
        size = min(150, int(min(900 / max(1, d.textlength(w_, font=F(BLK, 100))) * 100 for w_ in words)))
        y = 1060 - len(words) * size * 1.05
        if kicker: tag(img, d, kicker.upper(), 1, x=(W - d.textlength(kicker.upper(), font=F(MONO, 30)) - 30) / 2, y=int(y - 90))
        for i, w_ in enumerate(words):
            text_shadow(img, (W / 2, y), w_, F(BLK, size), GOLD if i == len(words) - 1 else WHITE, anchor="ma", blur=14, strength=230)
            y += size * 1.05
        text_shadow(img, (W / 2, 1390), "NOT JUST YOU · " + self.handle, F(MONO, 30), (225, 210, 180), anchor="mm", blur=10, strength=240)
        img.save(path); return path


# ---- generic gold elements (26.11.2026): the Meter runs over all pictures (rule 12 for doku), Compare = payoff -------
class Meter:
    """the continuous gold element: one big number that changes over the story.
    segs: list of dict(t=start, to=value, dur=count time, label='TAG TEXT', unit='UNDER THE NUMBER', fmt=fn(v)->str,
          stamp='BOX TEXT after the count', gold=True when the value is the punchline). From the first seg until t_hide."""
    def __init__(self, segs, t_hide, y=330, off=()):
        # off: [(t0, t1)] windows where the meter is hidden (a stat leaves once its sentence is over)
        self.segs, self.t_hide, self.y, self.off = segs, t_hide, y, list(off)

    def value(self, t):
        prev = self.segs[0].get("from", 0); cur = None
        for s in self.segs:
            if t >= s["t"]: cur = s; v0 = s.get("from", prev)
            prev = s["to"]
        if cur is None: return None, None
        k = ease_io(clamp((t - cur["t"]) / max(.01, cur.get("dur", .6))))
        return cur, v0 + (cur["to"] - v0) * k if cur.get("tween", True) else cur["to"]

    def counters(self):
        out, prev = [], self.segs[0].get("from", 0)
        for s in self.segs:
            if s.get("dur", .6) >= .5 and s["to"] != prev: out.append((s["t"], s["dur"], abs(s["to"])))
            prev = s["to"]
        return out

    def draw(self, img, d, t):
        s0 = self.segs[0]
        if t < s0["t"] - .2 or t >= self.t_hide: return
        if any(o0 <= t < o1 for o0, o1 in self.off): return
        a = min(clamp((t - s0["t"] + .2) / .3), clamp((self.t_hide - t) / .25))
        for o0, o1 in self.off:  # fade out into / back in from an off window
            if t < o0: a = min(a, clamp((o0 - t) / .25))
            elif t >= o1: a = min(a, clamp((t - o1) / .25))
        cur, v = self.value(max(t, s0["t"]))
        done = t >= cur["t"] + cur.get("dur", .6)
        tag(img, d, cur["label"], a, y=self.y)
        txt = cur.get("fmt", lambda v: f"{v:,.0f}")(v)
        size = 190 if len(txt) <= 7 else int(190 * 7 / len(txt))
        text_shadow(img, (60, self.y + 70), txt, F(BLK, size), GOLD if (done and cur.get("gold")) else WHITE, blur=14, strength=220)
        if cur.get("unit"): text_shadow(img, (66, self.y + 280), cur["unit"], F(MONO, 40), (230, 215, 185))
        if cur.get("stamp") and done:
            ks = ease((t - cur["t"] - cur.get("dur", .6)) / .18); sz = int(60 * (1 + .5 * (1 - ks)))
            f = F(BLK, sz); w = d.textlength(cur["stamp"], font=f); y0 = self.y + 345
            d.rectangle([66, y0, 66 + w + 40, y0 + sz * 1.25], outline=GOLD, width=6)
            d.text((86, y0 + sz * .62), cur["stamp"], font=f, fill=GOLD, anchor="lm")


def compare(img, d, t, t0, rows, y=340, gap=230):
    """payoff: two rows (who, value, colour) sliding in – then vs. now"""
    if t < t0: return
    k = ease((t - t0) / .35)
    for i, (who, val, col) in enumerate(rows):
        yy = y + i * gap; dx = (1 - k) * (-60 if i == 0 else 60)
        text_shadow(img, (60 + dx, yy), who, F(MONO, 36), (230, 215, 185))
        f = F(BLK, 150 if len(val) <= 9 else int(150 * 9 / len(val)))
        text_shadow(img, (60 + dx, yy + 44), val, f, col, blur=14, strength=220)


# ---- paper card with a marker (Chris 26.11.2026: "einen Zeitungsartikel unterstreichen") ---------------------------
# Only for public-domain newspapers (before 1930) or a neutral card for a study (journal · date · REAL title).
# Never a screenshot of a current newspaper, never a real masthead on invented text.
SERIF, SERIF_I = "Roboto-Serif-SemiBold.woff", "Roboto-Serif-Italic.woff"
PAPER_C, INK, MARK = (238, 230, 212), (34, 30, 26), (255, 214, 64)

def wrap(d, text, font, width):
    out, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: out.append(cur); cur = w_
    return out + [cur]

def paper_card(img, t, t0, t1, head, title, mark, mark_t, foot="", y=430, w=900, tilt=-2.0):
    """a cream paper card slides in at t0 (until t1): small mono header, serif title, and a yellow marker that is drawn
    across the words `mark` (substring of title) between mark_t[0] and mark_t[1]; slow push-in while it is shown."""
    if not (t0 - .05 <= t < t1): return
    k = ease((t - t0) / .35) * clamp((t1 - t) / .25)
    if k <= 0: return
    pad = 46; fh, ft, ff = F(MONO, 26), F(SERIF, 58), F(SERIF_I, 30)
    tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lines = wrap(tmp, title, ft, w - 2 * pad)
    h = pad + 40 + len(lines) * 74 + (60 if foot else 10) + pad
    card = Image.new("RGBA", (w, h), PAPER_C + (255,)); cd = ImageDraw.Draw(card)
    noise = (np.random.default_rng(3).normal(0, 6, (h, w, 1))).astype(np.int16)
    card = Image.fromarray(np.clip(np.asarray(card, np.int16) + np.concatenate([noise.repeat(3, 2), np.zeros((h, w, 1), np.int16)], 2), 0, 255).astype(np.uint8), "RGBA")
    cd = ImageDraw.Draw(card)
    cd.text((pad, pad), head, font=fh, fill=(110, 98, 80)); cd.line([(pad, pad + 38), (w - pad, pad + 38)], fill=(150, 138, 118), width=2)
    # marker: find the words of `mark` line by line and draw a growing highlight under them
    m = clamp((t - mark_t[0]) / max(.01, mark_t[1] - mark_t[0]))
    spans, yy = [], pad + 56
    full = " ".join(lines); i0 = full.find(mark); i1 = i0 + len(mark); c = 0
    for ln in lines:
        a, b = max(i0, c), min(i1, c + len(ln))
        if i0 >= 0 and a < b:
            x0 = pad + cd.textlength(ln[:a - c], font=ft); x1 = pad + cd.textlength(ln[:b - c], font=ft)
            spans.append((x0, x1, yy))
        c += len(ln) + 1; yy += 74
    total = sum(x1 - x0 for x0, x1, _ in spans); done = total * ease_io(m)
    for x0, x1, yy_ in spans:
        seg = min(x1 - x0, max(0, done)); done -= x1 - x0
        if seg > 0: cd.rectangle([x0 - 6, yy_ + 8, x0 + seg + 6, yy_ + 66], fill=MARK + (200,))
    yy = pad + 56
    for ln in lines: cd.text((pad, yy), ln, font=ft, fill=INK); yy += 74
    if foot: cd.text((pad, yy + 14), foot, font=ff, fill=(110, 98, 80))
    z = .92 + .08 * k + .03 * clamp((t - t0) / max(.5, t1 - t0))
    card = card.resize((int(w * z), int(h * z)), Image.BILINEAR).rotate(tilt, expand=True, resample=Image.BICUBIC)
    sh = Image.new("L", card.size, 0); sh.paste(card.split()[3].point(lambda v: int(v * .55 * k)), (0, 0))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    x, yc = int((W - card.size[0]) / 2), int(y + (1 - k) * 80)
    img.paste(Image.new("RGB", card.size, (0, 0, 0)), (x + 10, yc + 22), sh)
    alpha = card.split()[3].point(lambda v: int(v * k))
    img.paste(card.convert("RGB"), (x, yc), alpha)


RED = (210, 58, 42)
MARK = (232, 67, 42)                           # 30.11.2026: ONE mark hue (#E8432A) for ring, pin, "the one", routes
def _ring(lay_d, cx, cy, rx, ry, k, col, a, width=16, seed=0):
    """hand-drawn ring: draws itself (k 0→1), ±2 % radius wobble, 6 px dark offset shadow"""
    n = 90; m = max(2, int(n * k) + 1); pts = []
    for j in range(m):
        ang = -math.pi / 2 + 2 * math.pi * 1.04 * k * j / (m - 1)   # overshoots its start a little, like a marker
        wob = 1 + .02 * math.sin(3 * ang + seed) + .012 * math.sin(7 * ang + 2 * seed)
        pts.append((cx + rx * wob * math.cos(ang), cy + ry * wob * math.sin(ang)))
    if len(pts) < 2: return
    lay_d.line([(x + 4, y + 4) for x, y in pts], fill=(0, 0, 0, int(140 * a)), width=width + 2, joint="curve")
    lay_d.line(pts, fill=col + (int(255 * a),), width=width, joint="curve")


def _screen_ellipse(ep, t, u, v, ru, rv):
    cx, cy = ep.screen_xy(t, u, v); ex, _ = ep.screen_xy(t, u + ru, v); _, ey = ep.screen_xy(t, u, v + rv)
    return cx, cy, abs(ex - cx), abs(ey - cy)


def trace(img, ep, t, t0, t1, u, v, ru, rv, col=MARK, width=16, draw_s=.6, label=None):
    """30.11.2026 (expert debate): a 16 px marker ring that DRAWS itself around ONE small detail in draw_s seconds,
    overshoots to 1.08 and settles to 1.0, sticks to the detail while the camera moves, fades out at t1.
    (u, v) centre and (ru, rv) radii in picture coordinates 0..1 of the shot on screen at t – keep it tight (bbox + 8 %)."""
    if not (t0 <= t < t1): return
    k = clamp((t - t0) / draw_s); a = clamp((t1 - t) / .25)
    sc = 1 + .08 * ease(k) if k < 1 else 1 + .08 * (1 - ease(clamp((t - t0 - draw_s) / .25)))
    cx, cy, rx, ry = _screen_ellipse(ep, t, u, v, ru, rv)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    _ring(ld, cx, cy, rx * sc, ry * sc, ease(k), col, a, width)
    if label and k >= 1:
        f = F(MONO, 34); tw = ld.textlength(label, font=f)
        x = min(max(cx - tw / 2, 60), 900 - tw); y = max(cy - ry - 80, 300)
        ld.rectangle([x - 12, y - 8, x + tw + 12, y + 46], fill=col + (int(235 * a),)); ld.text((x, y), label, font=f, fill=(255, 255, 255, int(255 * a)))
    img.paste(lay, (0, 0), lay)


class Pin:
    """30.11.2026 – the series' signature ("The Pin"): the hook ring around a detail shrinks into a 28 px dot at
    (1000, 262) and rides along; at the payoff it flies FORWARD (0.5 s) to the answer and redraws the ring (0.6 s) there,
    held to the end. Never a jump back (rule 9).
    hook = (t0, t_shrink, u, v, ru, rv) in the hook shot's picture; payoff = (t_fly, u, v, ru, rv) in the payoff shot's picture."""
    DOT = (1000, 262, 14)                     # top right: clear of the kicker tag (top left) and the platform buttons (lower right)
    def __init__(self, ep, hook, payoff, t_end, col=MARK, hide=()):
        self.ep, self.hook, self.payoff, self.t_end, self.col, self.hide = ep, hook, payoff, t_end, col, list(hide)
    def draw(self, img, t):
        ep, col = self.ep, self.col
        h0, hs, hu, hv, hru, hrv = self.hook; pf, pu, pv, pru, prv = self.payoff
        if t < h0 or t >= self.t_end: return
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        dx, dy, dr = self.DOT
        def dot(x, y, r, a=1.0):
            ld.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=(255, 255, 255, int(230 * a)))
            ld.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(255 * a),))
        if t < hs:                                                    # 1) hook ring
            k = clamp((t - h0) / .6); sc = 1 + .08 * ease(k) if k < 1 else 1 + .08 * (1 - ease(clamp((t - h0 - .6) / .25)))
            cx, cy, rx, ry = _screen_ellipse(ep, t, hu, hv, hru, hrv)
            _ring(ld, cx, cy, rx * sc, ry * sc, ease(k), col, 1.0)
        elif t < hs + .5:                                             # 2) shrink into the pin
            k = ease_io(clamp((t - hs) / .5))
            cx, cy, rx, ry = _screen_ellipse(ep, hs, hu, hv, hru, hrv)
            x, y = cx + (dx - cx) * k, cy + (dy - cy) * k; r_x, r_y = rx + (dr - rx) * k, ry + (dr - ry) * k
            if k < .85: _ring(ld, x, y, r_x, r_y, 1.0, col, 1.0, width=int(16 - 6 * k))
            else: dot(x, y, dr)
        elif t < pf:                                                  # 3) rides along (hidden behind full-screen inserts)
            if not any(a0 <= t < a1 for a0, a1 in self.hide): dot(dx, dy, dr)
        elif t < pf + .5:                                             # 4) flies forward to the answer
            k = ease_io(clamp((t - pf) / .5)); cx, cy, rx, ry = _screen_ellipse(ep, t, pu, pv, pru, prv)
            dot(dx + (cx - dx) * k, dy + (cy - dy) * k, dr * (1 + .4 * math.sin(math.pi * k)))
        else:                                                         # 5) redraws the ring around the answer
            k = clamp((t - pf - .5) / .6); sc = 1 + .08 * ease(k) if k < 1 else 1 + .08 * (1 - ease(clamp((t - pf - 1.1) / .25)))
            cx, cy, rx, ry = _screen_ellipse(ep, t, pu, pv, pru, prv)
            _ring(ld, cx, cy, rx * sc, ry * sc, ease(k), col, 1.0, seed=1.3)
        img.paste(lay, (0, 0), lay)


# glass_grid(icon='dot', new_from=k): any count as dots, the new ones (index ≥ k) in gold
# ---- variety kit (Chris 29.11.2026: "mehr Abwechslung, gerne Zeichnungen, Jahre und Milchgläser visuell zeigen") ---------
def sketch(im, paper=(236, 226, 204), ink=(58, 44, 32)):
    """a PD photo turned into a pencil/ink drawing (colour-dodge sketch + paper tone) – use as Shot img "name@sketch"."""
    from PIL import ImageOps
    g = np.asarray(ImageOps.autocontrast(im.convert("L"), cutoff=1).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)
    bl = np.asarray(Image.fromarray((255 - g).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(2, im.width / 260))), np.float32)
    dodge = np.clip(g * 255 / np.maximum(1, 255 - bl), 0, 255)
    lines = np.clip((dodge - 120) / 135, 0, 1) ** 1.6                       # 1 = paper, 0 = ink
    rng = np.random.default_rng(3); fib = rng.normal(0, .035, g.shape).astype(np.float32)
    lines = np.clip(lines + fib, 0, 1)[..., None]
    out = np.array(ink, np.float32) * (1 - lines) + np.array(paper, np.float32) * lines
    return Image.fromarray(out.astype(np.uint8))


def soft_scrim(lay, y0, y1, a, alpha=.5, feather=110):
    """30.11.2026 (expert debate): no dark panels over pictures – a full-width, feathered darkening only where a chart sits"""
    y = np.arange(H, dtype=np.float32)
    m = np.clip(np.minimum(y - (y0 - feather), (y1 + feather) - y) / feather, 0, 1) * alpha * a
    band = Image.fromarray((np.repeat(m[:, None], W, 1) * 255).astype(np.uint8), "L")
    dark = Image.new("RGBA", (W, H), (6, 8, 10, 255)); dark.putalpha(band)
    lay.alpha_composite(dark)


def year_strip(img, t, t0, t1, y0, y1, label="", y=760, tween=1.6, marks=()):
    """a ruler of years that runs from y0 to y1 (tween seconds), playhead + big year above it; marks = [(year, text)] shown
    when the playhead passes them. Lives in y-560..y+120, above the subtitle zone."""
    if not (t0 <= t < t1): return
    a = clamp((t - t0) / .25) * clamp((t1 - t) / .25); k = ease_io(clamp((t - t0 - .3) / tween))
    yr = y0 + (y1 - y0) * k
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    soft_scrim(lay, y - 340, y + 140, a)
    x0, x1 = 100, 900; span = max(1, y1 - y0)
    d.line([(x0, y), (x1, y)], fill=WHITE + (int(220 * a),), width=4)
    step = 1 if span <= 40 else 5
    for yy in range(int(y0), int(y1) + 1, step):
        x = x0 + (yy - y0) / span * (x1 - x0); big = yy % 10 == 0 or yy in (y0, y1)
        d.line([(x, y - (26 if big else 12)), (x, y)], fill=WHITE + (int(200 * a),), width=3 if big else 2)
    xp = x0 + (yr - y0) / span * (x1 - x0)
    d.rectangle([x0, y - 6, xp, y + 6], fill=GOLD + (int(255 * a),))
    d.polygon([(xp - 16, y + 34), (xp + 16, y + 34), (xp, y + 10)], fill=GOLD + (int(255 * a),))
    fm = F(MONO, 34)
    for yy, x in ((y0, x0), (y1, x1)):
        d.text((x, y + 48), str(int(yy)), font=fm, fill=WHITE + (int(200 * a),), anchor="ma")
    for yy, txt in marks:
        if yr >= yy:
            x = x0 + (yy - y0) / span * (x1 - x0)
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(210, 58, 42, int(255 * a)))
            d.text((min(max(x, 200), 880), y - 70), txt, font=F(MONO, 30), fill=(255, 255, 255, int(230 * a)), anchor="ma")
    d.text((W / 2, y - 300), str(int(round(yr))), font=F(BLK, 170), fill=WHITE + (int(255 * a),), anchor="ma")
    if label: d.text((W / 2, y - 110), label.upper(), font=F(MONO, 34), fill=GOLD + (int(255 * a),), anchor="ma")
    img.paste(lay, (0, 0), lay)


def _glass(d, x, y, w, h, fill, a):
    """a drawn milk glass: tapered outline, milk level"""
    top, bot = w, w * .74; c = x + w / 2
    poly = [(c - top / 2, y), (c + top / 2, y), (c + bot / 2, y + h), (c - bot / 2, y + h)]
    if fill > 0:
        ym = y + h * (1 - .82 * fill); tw = bot + (top - bot) * (1 - (ym - y) / h)
        d.polygon([(c - tw / 2, ym), (c + tw / 2, ym), (c + bot / 2, y + h), (c - bot / 2, y + h)], fill=(246, 242, 232, int(255 * a)))
    d.line(poly + [poly[0]], fill=(250, 246, 238, int(230 * a)), width=max(1, int(w / 14)))


def glass_grid(img, t, stages, t1, box=(90, 300, 990, 1180), icon="glass", new_from=None):
    """quantities as milk glasses (Chris 29.11.2026). stages = [(t, n, label)]: from each t, n glasses are drawn (filling in
    quickly); n up to ~2,000 is drawn glass by glass, above that one glass = n/1,500 and the label says so."""
    cur = None
    for st in stages:
        if t >= st[0]: cur = st
    if cur is None or t >= t1: return
    ts, n, label = cur; a = clamp((t - stages[0][0]) / .25) * clamp((t1 - t) / .25)
    x0, y0, x1, y1 = box; W_, H_ = x1 - x0, y1 - y0 - 140
    shown = min(n, 1500); per = n / shown
    cols = max(1, int(math.ceil(math.sqrt(shown * W_ / H_ / .8)))); rows = int(math.ceil(shown / cols))
    cw = W_ / cols; ch = min(H_ / rows, cw / .8); gw, gh = cw * .7, ch * .8
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    soft_scrim(lay, y0 - 40, y1 + 20, a)
    k = clamp((t - ts) / .9); m = int(shown * ease(k)) if n > 2 else shown
    oy = y0 + 175 + (H_ - 35 - rows * ch) / 2
    for i in range(m):
        r_, c_ = divmod(i, cols)
        gx, gy = x0 + c_ * cw + (cw - gw) / 2, oy + r_ * ch + (ch - gh) / 2
        if icon == "glass": _glass(d, gx, gy, gw, gh, 1.0 if n > 2 else clamp((t - ts) / .6), a)
        else:                                                    # "dot": one item each; items from new_from on in gold
            col = GOLD if new_from is not None and i * per >= new_from else WHITE
            rr = min(gw, gh) * .42; cx_, cy_ = gx + gw / 2, gy + gh / 2
            d.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=col + (int(235 * a),))
    d.text((W / 2, y0), f"{n:,}", font=F(BLK, 110), fill=WHITE + (int(255 * a),), anchor="ma")
    sub = label.upper() + (f"  ·  1 GLASS = {per:,.0f}" if per > 1.01 else "")
    d.text((W / 2, y0 + 112), sub, font=F(MONO, 32), fill=GOLD + (int(255 * a),), anchor="ma")
    img.paste(lay, (0, 0), lay)


def line_drawing(im, paper=(236, 226, 204), ink=(58, 44, 32)):
    """aerial geoglyphs / bright strokes on a dark ground → an archaeologist's ink drawing: only the strokes that are brighter
    than their surroundings become ink, the rest is paper (use as Shot img "name@lines")."""
    g = np.asarray(im.convert("L").filter(ImageFilter.MedianFilter(3)), np.float32)
    r = max(4, im.width / 120)
    loc = np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)
    hp = g - loc; sd = hp.std() + 1e-3
    ink_a = np.clip((hp / sd - .9) / 1.4, 0, 1)
    ink_a = np.asarray(Image.fromarray((ink_a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)), np.float32)[..., None] / 255
    out = np.array(paper, np.float32) * (1 - ink_a) + np.array(ink, np.float32) * ink_a
    return Image.fromarray(out.astype(np.uint8))

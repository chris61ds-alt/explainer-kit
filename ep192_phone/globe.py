"""Orthographic 3D globe renderer (numpy). Land/country raster from Natural Earth 110m (public domain)."""
import os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 2048, 1024
CODES = ["COD", "CHN", "TWN", "NLD", "AUS"]

def _raster():
    p = os.path.join(HERE, "_idmap.npy")
    if os.path.exists(p): return np.load(p)
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    for f in json.load(open(os.path.join(HERE, "countries.geojson")))["features"]:
        a3 = f["properties"]["ADM0_A3"]; v = CODES.index(a3) + 2 if a3 in CODES else 1
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for ring in poly[:1]:
                d.polygon([((lo + 180) / 360 * W, (90 - la) / 180 * H) for lo, la in ring], fill=v)
    a = np.array(im); np.save(p, a); return a
IDM = _raster()

def vec(lon, lat):
    lo, la = math.radians(lon), math.radians(lat)
    return np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])

def rot(lon0, lat0):
    """matrix that brings (lon0,lat0) to the view centre (0,0,1)"""
    a, b = math.radians(-lon0), math.radians(lat0)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return Rx @ Ry

def render(size, R, cx, cy, lon0, lat0, lit=None, t=0.0):
    """returns RGB uint8 (size) of a night-style globe, plus a projector function"""
    w, h = size
    M = rot(lon0, lat0); Mi = M.T
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    X = (xs - cx) / R; Y = -(ys - cy) / R
    rr = X * X + Y * Y; inside = rr <= 1
    Z = np.sqrt(np.clip(1 - rr, 0, 1))
    P = np.stack([X, Y, Z], -1) @ Mi.T             # view → world
    lon = np.degrees(np.arctan2(P[..., 0], P[..., 2])); lat = np.degrees(np.arcsin(np.clip(P[..., 1], -1, 1)))
    u = ((lon + 180) / 360 * W).astype(int) % W; v = np.clip(((90 - lat) / 180 * H).astype(int), 0, H - 1)
    ids = IDM[v, u]
    shade = np.clip(.35 + .75 * (X * -.35 + Y * .45 + Z * .82), .15, 1.1)
    img = np.zeros((h, w, 3), np.float32)
    img[:] = (6, 8, 16)                                                  # space
    ocean = np.array([14, 26, 52], np.float32); land = np.array([58, 74, 98], np.float32)
    col = np.where((ids > 0)[..., None], land, ocean) * shade[..., None]
    # dotted land texture for a "data globe" feel
    dots = ((np.sin(lon * 3.0) > .55) & (np.sin(lat * 3.0) > .55)) & (ids > 0)
    col = np.where(dots[..., None], col * 1.35, col)
    if lit:
        for code, (k, rgb) in lit.items():
            m = ids == CODES.index(code) + 2
            col = np.where(m[..., None], col * (1 - k) + np.array(rgb, np.float32) * shade[..., None] * k, col)
    img = np.where(inside[..., None], col, img)
    # atmosphere rim
    d = np.sqrt(rr); rim = np.clip(1 - np.abs(d - 1.0) / .06, 0, 1) ** 2
    img += rim[..., None] * np.array([40, 90, 170], np.float32) * .9
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    def proj(p):                                     # world vector (may be lifted) → screen x,y,visible
        q = M @ p; x = cx + q[0] * R; y = cy - q[1] * R
        vis = q[2] > 0 or (q[0] ** 2 + q[1] ** 2) > 1.0
        return x, y, vis
    return out, proj

def arc_pts(a, b, n=60, lift=.25):
    A, B = vec(*a), vec(*b); om = math.acos(np.clip(A @ B, -1, 1))
    pts = []
    for i in range(n + 1):
        s = i / n
        p = (math.sin((1 - s) * om) * A + math.sin(s * om) * B) / math.sin(om) if om > 1e-6 else A
        pts.append(p * (1 + lift * om / math.pi * 2 * math.sin(math.pi * s)))
    return pts

def draw_arc(glow, sharp, proj, a, b, k, rgb, width=5, head=True):
    """k: 0..1 progress of the travelling arc"""
    if k <= 0: return None
    pts = arc_pts(a, b); m = max(2, int(len(pts) * min(1, k)))
    xy = [proj(p) for p in pts[:m]]
    dg, ds = ImageDraw.Draw(glow), ImageDraw.Draw(sharp)
    for (x0, y0, v0), (x1, y1, v1) in zip(xy, xy[1:]):
        if v0 and v1:
            dg.line([x0, y0, x1, y1], fill=rgb, width=width * 4)
            ds.line([x0, y0, x1, y1], fill=tuple(min(255, c + 60) for c in rgb), width=width)
    x, y, v = xy[-1]
    if head and k < 1 and v:
        dg.ellipse([x - 18, y - 18, x + 18, y + 18], fill=rgb); ds.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255))
    return xy[-1]

def composite(base, glow, sharp):
    g = glow.filter(ImageFilter.GaussianBlur(14))
    a = np.asarray(base).astype(np.float32) + np.asarray(g).astype(np.float32) * .9 + np.asarray(sharp).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def pre_invert(im):
    a = np.asarray(im).astype(np.int16)
    a = a + 255 - a.max(-1, keepdims=True) - a.min(-1, keepdims=True)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

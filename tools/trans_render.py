#!/usr/bin/env python3
"""Preview renderer + distinctness gate for transitions (kind "transition"). A numpy port of TransPresets.draw (Android Canvas):
wipe/shape masks cut A away, then A is posed (translate, camera rx/ry, rotate, scale), blurred / RGB-split / sliced / ghosted, then the flash colour.
Camera rx/ry use the same homography idea as android.graphics.Camera (location z = -8 in, 72 px/in at a 1080 px frame); close enough for
previews and similarity checks, not bit-exact.  Usage: python3 tools/trans_render.py [--report]   (fails when two transitions look the same)"""
import os, sys, json, math, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sim_engine import sample
R = os.path.join(HERE, '..', 'motions')
CH = ["tx", "ty", "s", "sx", "sy", "rot", "rx", "ry", "alpha", "blur", "rgb", "reveal", "mask", "flash", "slice", "ghost"]
REST = [0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0]
FAIL = 0.045   # peak-weighted mean abs colour difference over 12 moments, 64x36

def values(p, u):
    tr = p.get("tracks", {})
    return {c: (sample(tr[c], u) if c in tr else REST[i]) for i, c in enumerate(CH)}

def shape_poly(shape, mx, my, R):
    if shape == "circle": return [(mx + R * math.cos(a), my + R * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 72, endpoint=False)]
    if shape == "diamond": return [(mx, my - R), (mx + R, my), (mx, my + R), (mx - R, my)]
    if shape == "heart":
        s = R / 1.1; pts = []
        def cub(p0, p1, p2, p3):
            for t in np.linspace(0, 1, 24): pts.append(tuple((1 - t) ** 3 * np.array(p0) + 3 * (1 - t) ** 2 * t * np.array(p1) + 3 * (1 - t) * t * t * np.array(p2) + t ** 3 * np.array(p3)))
        cub((mx, my + s * .95), (mx - s * 1.5, my + s * .05), (mx - s * .95, my - s * 1.05), (mx, my - s * .4))
        cub((mx, my - s * .4), (mx + s * .95, my - s * 1.05), (mx + s * 1.5, my + s * .05), (mx, my + s * .95)); return pts
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = R if i % 2 == 0 else R * .45; pts.append((mx + math.cos(a) * rr, my + math.sin(a) * rr))
    return pts

def cut_mask(p, v, w, h):
    """1 where A may show (screen space)."""
    m = Image.new("L", (w, h), 255); d = ImageDraw.Draw(m)
    if v["reveal"] < .999:
        rv = v["reveal"]; wx, wy = (p.get("wipe") or [1, 0])
        if abs(wx) >= abs(wy):
            if wx >= 0: d.rectangle([w * rv, 0, w, h], fill=0)
            else: d.rectangle([0, 0, w * (1 - rv), h], fill=0)
        else:
            if wy > 0: d.rectangle([0, 0, w, h * (1 - rv)], fill=0)
            else: d.rectangle([0, h * rv, w, h], fill=0)
    mk = p.get("mask"); e = v["mask"]
    if mk and e > .001:
        sh = mk["shape"]; mx = mk.get("cx", .5) * w; my = mk.get("cy", .5) * h
        n = (p.get("slices") or {}).get("n", 0) or 8
        if sh == "blinds":
            hh = h / n
            for i in range(n): k = hh * e; d.rectangle([0, i * hh + (hh - k) / 2, w, i * hh + (hh + k) / 2], fill=0)
        elif sh == "bars":
            ww = w / n
            for i in range(n): k = ww * e; d.rectangle([i * ww + (ww - k) / 2, 0, i * ww + (ww + k) / 2, h], fill=0)
        elif sh == "clock":
            Rr = math.hypot(w, h); d.pieslice([mx - Rr, my - Rr, mx + Rr, my + Rr], -90, -90 + 360 * e, fill=0)
        elif sh == "diagonal":
            L = (w + h) * e; d.polygon([(0, 0), (L, 0), (0, L)], fill=0)
        elif sh == "rect":
            hw = w / 2 * e * 1.02; hh = h / 2 * e * 1.02; d.rectangle([mx - hw, my - hh, mx + hw, my + hh], fill=0)
        else:
            far = max(math.hypot(mx, my), math.hypot(w - mx, my), math.hypot(mx, h - my), math.hypot(w - mx, h - my))
            d.polygon(shape_poly(sh, mx, my, far * e * (1.02 if sh == "circle" else 1.45 if sh == "diamond" else 1.9)), fill=0)
    return np.asarray(m, np.float32) / 255

def pose_matrix(v, w, h):
    cx, cy = w / 2, h / 2; L = 576 * w / 1080
    def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1.]])
    ry = math.radians(v["ry"]); rx = math.radians(v["rx"])
    cam = np.array([[math.cos(ry), 0, 0], [0, 1, 0], [-math.sin(ry) / L, 0, 1.]]) @ np.array([[1, 0, 0], [0, math.cos(rx), 0], [0, math.sin(rx) / L, 1.]])
    a = math.radians(v["rot"]); Rm = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1.]])
    S = np.diag([v["s"] * v["sx"], v["s"] * v["sy"], 1.])
    return T(v["tx"] * w, v["ty"] * h) @ T(cx, cy) @ cam @ Rm @ S @ T(-cx, -cy)

def warp(img, M, w, h):
    """Draws img (h x w) through screen<-img matrix M; returns colour and coverage."""
    if abs(np.linalg.det(M)) < 1e-9: return np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
    Mi = np.linalg.inv(M); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) + .5
    X = Mi[0, 0] * xx + Mi[0, 1] * yy + Mi[0, 2]; Y = Mi[1, 0] * xx + Mi[1, 1] * yy + Mi[1, 2]; Z = Mi[2, 0] * xx + Mi[2, 1] * yy + Mi[2, 2]
    ok = Z > 1e-6; X = X / np.where(ok, Z, 1); Y = Y / np.where(ok, Z, 1)
    inside = ok & (X >= 0) & (X < w) & (Y >= 0) & (Y < h)
    xi = np.clip(X.astype(int), 0, w - 1); yi = np.clip(Y.astype(int), 0, h - 1)
    return img[yi, xi], inside.astype(np.float32)

def frame(p, prog, A, B):
    h, w = A.shape[:2]; v = values(p, prog); out = B.copy()
    clip = cut_mask(p, v, w, h); M = pose_matrix(v, w, h)
    src = A
    if v["blur"] > .02:
        src = np.asarray(Image.fromarray((A * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(v["blur"] * w / 40)), np.float32) / 255
    ga = v["alpha"]
    def one(dx, dy, al):
        nonlocal out
        if al <= 0: return
        T = np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1.]])
        sl = p.get("slices") or {}; n = sl.get("n", 0)
        if v["rgb"] > .01:
            off = v["rgb"] * .025 * w; col = np.zeros_like(out); cov = np.zeros((h, w), np.float32)
            for i, ox in enumerate((off, 0, -off)):
                c, k = warp(src, np.array([[1, 0, ox], [0, 1, 0], [0, 0, 1.]]) @ T @ M, w, h); col[..., i] = c[..., i] * k; cov = np.maximum(cov, k)
            a = (al * clip * cov)[..., None]; out = out * (1 - a) + np.clip(col, 0, 1) * a
        elif n > 0 and v["slice"] != 0 and not p.get("mask"):
            axis_x = sl.get("axis", "x") != "y"
            for i in range(n):
                sgn = 1 if ((i * 73 + 11) % 7) % 2 == 0 else -1; mag = .3 + ((i * 37 + 5) % 11) / 11
                if axis_x:
                    o = sgn * mag * v["slice"] * w; c, k = warp(src, np.array([[1, 0, o], [0, 1, 0], [0, 0, 1.]]) @ T @ M, w, h)
                    band = np.zeros((h, w), np.float32); band[int(i * h / n):int((i + 1) * h / n)] = 1   # strip of the posed frame (screen rows ~ frame rows)
                else:
                    o = sgn * mag * v["slice"] * h; c, k = warp(src, np.array([[1, 0, 0], [0, 1, o], [0, 0, 1.]]) @ T @ M, w, h)
                    band = np.zeros((h, w), np.float32); band[:, int(i * w / n):int((i + 1) * w / n)] = 1
                a = (al * clip * k * band)[..., None]; out = out * (1 - a) + c * a
        else:
            c, k = warp(src, T @ M, w, h); a = (al * clip * k)[..., None]; out = out * (1 - a) + c * a
    g = p.get("ghosts", 0)
    if g > 0 and v["ghost"] > .01:
        gx = -v["tx"] * w * .12 * v["ghost"]; gy = -v["ty"] * h * .12 * v["ghost"]
        for i in range(g, 0, -1): one(gx * i, gy * i, ga * .3 * v["ghost"] / i)
    one(0, 0, ga)
    if v["flash"] > .003:
        fc = np.array([int(p.get("flash", "#FFFFFF")[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); out = out * (1 - v["flash"]) + fc * v["flash"]
    return out

def load_img(path, w, h):
    im = Image.open(path).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * s)), max(h, round(im.height * s))), Image.LANCZOS)
    l = (im.width - w) // 2; t = (im.height - h) // 2
    return np.asarray(im.crop((l, t, l + w, t + h)), np.float32) / 255

def pair(w, h):
    a = load_img(os.path.join(HERE, "assets", "sample.png"), w, h)
    yy, xx = np.mgrid[0:h, 0:w]   # clip B: a calm teal/purple gradient with soft rings, clearly different from A
    r = np.hypot(xx - w * .6, yy - h * .4) / max(w, h)
    b = np.stack([.25 + .2 * np.sin(r * 18), .55 + .25 * (yy / h), .75 - .2 * (xx / w)], 2).astype(np.float32)
    return a, np.clip(b, 0, 1)

def check(report=False):
    cat = json.load(open(os.path.join(R, "catalog.json"))); ps = [json.load(open(os.path.join(R, e["file"]))) for e in cat["transitions"]]
    A, B = pair(64, 36); N = 12
    films = [np.stack([frame(p, (i + .5) / N, A, B) for i in range(N)]) for p in ps]
    rows = []
    for i, j in itertools.combinations(range(len(ps)), 2):
        d = np.abs(films[i] - films[j]).mean(axis=(1, 2, 3)); rows.append((float(d.max() * .6 + d.mean() * .4), ps[i]["id"], ps[j]["id"]))
    rows.sort()
    newest = max(e["added"] for e in cat["transitions"]); new = {e["id"] for e in cat["transitions"] if e["added"] == newest}
    bad = [r for r in rows if r[0] < FAIL and (r[1] in new or r[2] in new)]   # the newest batch is gated against everything (older pairs are reviewed by eye)
    if report:
        for r in rows[:20]: print("  %.3f  %s  vs  %s" % r)
    return ps, rows, bad

if __name__ == "__main__":
    ps, rows, bad = check("--report" in sys.argv)
    for d, a, b in bad: print(f" - '{a}' and '{b}' look the same (distance {d:.3f} < {FAIL})")
    print(f"{len(ps)} transitions; closest pair {rows[0]}; {len(bad)} too similar")
    sys.exit(1 if bad else 0)

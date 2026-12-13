"""Python reference of TransGeom.kt (renderer-2 transition geometry: tile ranks / tile values and pattern mask polygons).
The app's unit test checks its Kotlin port against motions/trans-golden.json written by tools/trans_golden.py."""
import math
from sim_engine import sample
TCH = ["tx", "ty", "sx", "sy", "s", "rot", "rx", "ry", "alpha"]
TREST = [0, 0, 1, 1, 1, 0, 0, 0, 1]
TMIN = [-4, -4, 0, 0, 0, -3600, -180, -180, 0]
TMAX = [4, 4, 8, 8, 8, 3600, 180, 180, 1]
ORDERS = {"index", "reverse", "lr", "rl", "tb", "bt", "diag", "center", "edges", "random"}
SHAPES2 = {"hexagon", "triangle", "cross", "checker", "dots", "radial", "rings", "bubbles", "zigzag", "wave"}
def cl(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def hash01(i, seed):
    h = (i * 1103515245 + seed * 12345 + 1013904223) & 0x7fffffff
    g = ((h ^ (h >> 13)) * 2654435761) & 0x7fffffff
    return (g % 10007) / 10007
def ranks(t):
    cols, rows = t.get("cols", 1), t.get("rows", 1); n = cols * rows; order = t.get("order", "index"); r = [0.0] * n
    if n <= 1: return r
    ccx, ccy = (cols - 1) / 2, (rows - 1) / 2; maxd = max(math.hypot(ccx, ccy), 1e-6)
    for i in range(n):
        c, w = i % cols, i // cols
        fc = c / (cols - 1) if cols > 1 else 0; fr = w / (rows - 1) if rows > 1 else 0
        r[i] = {"reverse": 1 - i / (n - 1), "lr": fc, "rl": 1 - fc, "tb": fr, "bt": 1 - fr, "diag": (c + w) / max(cols + rows - 2, 1),
                "center": math.hypot(c - ccx, w - ccy) / maxd, "edges": 1 - math.hypot(c - ccx, w - ccy) / maxd, "random": 0}.get(order, i / (n - 1))
    if order == "random":
        for k, i in enumerate(sorted(range(n), key=lambda i: (hash01(i, t.get("seed", 0)), i))): r[i] = k / (n - 1)
    return r
def local(t, rank, p):
    sp = min(max(t.get("spread", 0), 0), .95); return cl((p - rank * sp) / (1 - sp))
def tile_values(t, i, rank, p):
    q = local(t, rank, p); cols = t.get("cols", 1); odd = ((i % cols) + (i // cols)) % 2 == 1; tr = t.get("tracks", {}); alt = t.get("alt", [])
    out = []
    for c, name in enumerate(TCH):
        v = sample(tr[name], q) if name in tr else TREST[c]
        if odd and name in alt and c not in (2, 3, 4): v = -v
        out.append(min(max(v, TMIN[c]), TMAX[c]))
    return out
def circle(cx, cy, r, seg, cw=True):
    k = r / math.cos(math.pi / seg); o = []
    for j in range(seg):
        a = 2 * math.pi * (j if cw else seg - j) / seg; o += [cx + math.cos(a) * k, cy + math.sin(a) * k]
    return o
def rot(poly, cx, cy, deg):
    if deg == 0: return poly
    a = math.radians(deg); cs, sn = math.cos(a), math.sin(a); o = []
    for j in range(len(poly) // 2):
        x, y = poly[2 * j] - cx, poly[2 * j + 1] - cy; o += [cx + x * cs - y * sn, cy + x * sn + y * cs]
    return o
def ngon(cx, cy, r, n, start):
    o = []
    for j in range(n): a = start + 2 * math.pi * j / n; o += [cx + math.cos(a) * r, cy + math.sin(a) * r]
    return o
def mask(shape, e, w, h, mx, my, n0=0, amp=0.0, wx=1.0, wy=0.0, spin=0.0, seed=0):
    """[(outer, hole or None)] polygons (flat x,y lists) of the region cut away at amount e."""
    e = cl(e); out = []
    if e <= 0: return out
    far = max(math.hypot(mx, my), math.hypot(w - mx, my), math.hypot(mx, h - my), math.hypot(w - mx, h - my))
    sp = spin * e; short = min(w, h)
    if shape == "hexagon": out.append((rot(ngon(mx, my, far * e * 1.16, 6, 0.0), mx, my, sp), None))
    elif shape == "triangle": out.append((rot(ngon(mx, my, far * e * 2.04, 3, -math.pi / 2), mx, my, sp), None))
    elif shape == "cross":
        a = far * e; l = far * e * 2
        out.append((rot([mx - a, my - l, mx + a, my - l, mx + a, my - a, mx + l, my - a, mx + l, my + a, mx + a, my + a,
                         mx + a, my + l, mx - a, my + l, mx - a, my + a, mx - l, my + a, mx - l, my - a, mx - a, my - a], mx, my, sp), None))
    elif shape == "checker":
        nn = n0 or 6; cell = short / nn; cols = math.ceil(w / cell); rows = math.ceil(h / cell); ox = (w - cols * cell) / 2; oy = (h - rows * cell) / 2
        for j in range(rows):
            for i in range(cols):
                g = cl(e / .6) if (i + j) % 2 == 0 else cl((e - .4) / .6)
                if g <= 0: continue
                cx = ox + (i + .5) * cell; cy = oy + (j + .5) * cell; hs = cell / 2 * g * 1.02
                out.append((rot([cx - hs, cy - hs, cx + hs, cy - hs, cx + hs, cy + hs, cx - hs, cy + hs], cx, cy, sp), None))
    elif shape == "dots":
        nn = n0 or 10; cell = short / nn; cols = math.ceil(w / cell) + 1; rows = math.ceil(h / cell) + 1; ox = (w - (cols - 1) * cell) / 2; oy = (h - (rows - 1) * cell) / 2
        dl = max(math.hypot(wx, wy), 1e-6); dx, dy = wx / dl, wy / dl
        for j in range(rows):
            for i in range(cols):
                cx = ox + i * cell; cy = oy + j * cell; d = cl(((cx / w - .5) * dx + (cy / h - .5) * dy) + .5)
                g = cl(e * 1.8 - d * .8)
                if g <= 0: continue
                out.append((circle(cx, cy, cell * .75 * g, 20), None))
    elif shape == "radial":
        nn = n0 or 6; big = far * 1.5
        for k in range(nn):
            a0 = 2 * math.pi * k / nn + sp * math.pi / 180 - math.pi / 2; span = 2 * math.pi / nn * e; o = [mx, my]
            for s in range(9): a = a0 + span * s / 8; o += [mx + math.cos(a) * big, my + math.sin(a) * big]
            out.append((o, None))
    elif shape == "rings":
        nn = n0 or 5; bw = far / nn * 1.02
        for k in range(nn):
            g = cl((e - k / nn * .5) / .5)
            if g <= 0: continue
            mid = (k + .5) * bw; half = bw / 2 * g * 1.04; inner = mid - half
            out.append((circle(mx, my, mid + half, 48), circle(mx, my, inner * math.cos(math.pi / 48), 48, False) if inner > .5 else None))
    elif shape == "bubbles":
        nn = n0 or 5; cell = short / nn; cols = math.ceil(w / cell); rows = math.ceil(h / cell); ox = (w - cols * cell) / 2; oy = (h - rows * cell) / 2
        for j in range(rows):
            for i in range(cols):
                id_ = j * cols + i
                cx = ox + (i + .5 + (hash01(id_ * 3 + 1, seed) - .5) * .5) * cell; cy = oy + (j + .5 + (hash01(id_ * 3 + 2, seed) - .5) * .5) * cell
                st = hash01(id_ * 3, seed) * .5; g = cl((e - st) / .5)
                if g <= 0: continue
                g = g * g * (3 - 2 * g); out.append((circle(cx, cy, cell * 1.06 * g, 24), None))
    elif shape in ("zigzag", "wave"):
        horiz = abs(wx) >= abs(wy); fwd = wx >= 0 if horiz else wy >= 0
        L = w if horiz else h; V = h if horiz else w
        nn = n0 or (8 if shape == "zigzag" else 3); A = (amp if amp > 0 else .06) * short
        steps = nn * 2 if shape == "zigzag" else 48; pts = []
        def put(u, v):
            uu = u if fwd else L - u; pts.extend([uu, v] if horiz else [v, uu])
        put(-2 * A - 2, V); put(-2 * A - 2, 0)
        for s in range(steps + 1):
            v = V * s / steps
            off = (-1 if s % 2 == 0 else 1) if shape == "zigzag" else math.sin(2 * math.pi * nn * s / steps + e * 3 * math.pi)
            put(e * (L + 2 * A) - A + A * off, v)
        out.append((pts, None))
    return out

"""Effect engine (renderer 4), reference implementation. The app's EffectScene.kt is a line-by-line port and a golden test
keeps them equal. Turns an effect preset + time into a list of draws for the shared shader (fx.glsl in the app).

Coordinates: source / output frame space is -1..1 with y UP (GL); "screen" particle space is height units, y DOWN
(x 0..aspect, y 0..1). Pose offsets (tx, ty, ax, ay) are fractions of the frame, +y down, as in the motion engine."""
import math
import sim_engine as se

FX_CH = ["swirl", "ripple", "pinch", "wave", "zoomblur", "glitch", "scan", "dissolve", "sweep", "tint", "gray", "bloom",
         "curl", "mask", "frame", "clone", "cloneA", "curtain", "flare", "hole", "smoke", "rainbow", "vignette", "leak", "pixel"]
FX_REST = [0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
FX_MIN = [-30, 0, -2, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, -3, 0, 0, 0, 0, 0, 0, 0, 0, 0]
FX_MAX = [30, 2, 2, 2, 1, 1, 1, 1, 2, 1, 1, 1.5, 1, 9, 1, 3, 1, 1, 2, 2, 1, 1, 1, 2, 1]
PIECE_CH = ["tx", "ty", "sx", "sy", "s", "rot", "rx", "ry", "alpha", "burst", "jitter", "spin"]
PIECE_REST = [0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0]
PIECE_MIN = [-4, -4, -8, -8, -8, -3600, -360, -360, 0, -4, -4, -3600]
PIECE_MAX = [4, 4, 8, 8, 8, 3600, 360, 360, 1, 4, 4, 3600]
SHAPES = ["circle", "diamond", "star", "heart", "hexagon", "rounded"]
MASK_K = [1.03, 1.45, 2.9, 3.3, 1.2, 1.12]      # mask size 1 = the shape just covers the frame
PARTS = ["dot", "sparkle", "star", "heart", "confetti", "balloon", "petal", "smoke", "drop", "bubble", "flower", "ring"]
OVERLAYS = {"curtain": 1, "flare": 2, "rays": 3, "hole": 4, "smoke": 5, "rainbow": 6, "vignette": 7, "frame": 8, "leak": 9}
OVER_CH = {"curtain": "curtain", "flare": "flare", "rays": "flare", "hole": "hole", "smoke": "smoke", "rainbow": "rainbow", "vignette": "vignette", "leak": "leak"}
# scene props (renderer 5): procedural objects drawn by fx.glsl PROP_FS (books, curtains, balloons, a phone...), each a posed rectangle
PROP_CH = ["tx", "ty", "sx", "sy", "s", "rot", "rx", "ry", "alpha", "p0", "p1", "p2", "p3"]
PROP_REST = [0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0]
PROP_MIN = [-4, -4, -8, -8, -8, -3600, -360, -360, 0, -50, -50, -50, -50]
PROP_MAX = [4, 4, 8, 8, 8, 3600, 360, 360, 1, 50, 50, 50, 50]
PROPS = {"book": 1, "shadow": 2, "stage": 3, "balloon": 4, "news": 5, "print": 6, "table": 7, "phone": 8, "glass": 9, "envback": 10,
         "envfront": 11, "flap": 12, "rocket": 13, "paw": 14, "arcade": 15, "door": 16, "backdrop": 17,
         "cracks": 18, "cube": 19}      # 18-19: renderer 6
MAX_PROPS = 12
ORDERS = ["index", "reverse", "center", "edges", "random", "lr", "rl", "tb", "bt", "angle"]
MAX_PIECES = 64
MAX_PARTICLES = 400
F32 = lambda x: x

def ihash(a, b, c):
    """Deterministic integer hash -> [0, 1). Same bits in Kotlin (32-bit wrap-around)."""
    x = ((a * 73856093) ^ (b * 19349663) ^ (c * 83492791)) & 0xffffffff
    x ^= x >> 13; x = (x * 0x5bd1e995) & 0xffffffff; x ^= x >> 15
    return x / 4294967296.0

def clamp(x, a, b): return a if x < a else b if x > b else x
def smooth(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0), 0.0, 1.0); return t * t * (3 - 2 * t)
def hexcol(h):
    h = h.lstrip("#"); return [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]

def channels(tracks, waves, names, rest, lo, hi, u):
    v = []
    for i, c in enumerate(names):
        tr = tracks.get(c); v.append(se.sample(tr, u) if tr else rest[i])
    for w in waves:
        if w["ch"] in names: v[names.index(w["ch"])] += se.wave(w, u)
    return [clamp(x, lo[i], hi[i]) for i, x in enumerate(v)]

def mat_mul(a, b): return [sum(a[r * 3 + k] * b[k * 3 + c] for k in range(3)) for r in range(3) for c in range(3)]
def mat_apply(h, x, y): return (h[0] * x + h[1] * y + h[2], h[3] * x + h[4] * y + h[5], h[6] * x + h[7] * y + h[8])
def inv3(m):
    a, b, c, d, e, f, g, h, i = m
    A = e * i - f * h; B = -(d * i - f * g); C = d * h - e * g
    det = a * A + b * B + c * C
    if abs(det) < 1e-9: return [0, 0, 1e6, 0, 0, 1e6, 0, 0, 1]
    k = 1.0 / det
    return [A * k, -(b * i - c * h) * k, (b * f - c * e) * k, B * k, (a * i - c * g) * k, -(a * f - c * d) * k, C * k, -(a * h - b * g) * k, (a * e - b * d) * k]
def forward(P, a):
    m = se.forward(P, a); return [float(m[r, c]) for r in range(3) for c in range(3)]
def pose_dict(tx=0., ty=0., sx=1., sy=1., rot=0., rx=0., ry=0., ax=0., ay=0.):
    return dict(tx=tx, ty=ty, sx=sx, sy=sy, rot=rot, rx=rx, ry=ry, ax=ax, ay=ay)

# ---------------- pieces ----------------
def make_pieces(split):
    """List of (polygon [(x, y)...] in source space -1..1 y up, row, col). Rows count from the top."""
    t = (split or {}).get("type", "none")
    out = []
    if t == "grid":
        cols = int(clamp(split.get("cols", 1), 1, 16)); rows = int(clamp(split.get("rows", 1), 1, 16))
        for r in range(rows):
            for c in range(cols):
                x0 = -1 + 2 * c / cols; x1 = -1 + 2 * (c + 1) / cols; y1 = 1 - 2 * r / rows; y0 = 1 - 2 * (r + 1) / rows
                out.append(([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r, c))
    elif t == "zag":
        n = int(clamp(split.get("teeth", 7), 2, 24)); amp = float(split.get("amp", .06)); pos = float(split.get("at", 0))
        edge = [(pos + (amp if k % 2 else -amp), 1 - 2 * k / n) for k in range(n + 1)]   # top -> bottom
        left = [(-1, 1)] + edge + [(-1, -1)]
        right = [(1, -1)] + edge[::-1] + [(1, 1)]
        out = [(left, 0, 0), (right, 0, 1)]
    elif t == "shards":
        cols = int(clamp(split.get("cols", 4), 1, 6)); rows = int(clamp(split.get("rows", 4), 1, 6)); seed = int(split.get("seed", 1))
        def vtx(i, j):
            x = -1 + 2 * i / cols; y = 1 - 2 * j / rows
            if 0 < i < cols: x += (ihash(seed, i, j * 7 + 1) - .5) * 1.2 / cols
            if 0 < j < rows: y += (ihash(seed, i * 5 + 3, j) - .5) * 1.2 / rows
            return (x, y)
        for j in range(rows):
            for i in range(cols):
                a, b, c, d = vtx(i, j), vtx(i + 1, j), vtx(i + 1, j + 1), vtx(i, j + 1)
                if (i + j) % 2: out += [([a, b, c], j, i), ([a, c, d], j, i)]
                else: out += [([a, b, d], j, i), ([b, c, d], j, i)]
    elif t == "pie":
        n = int(clamp(split.get("n", 6), 2, 24)); R = 3.0
        for k in range(n):
            a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + 1) / n
            poly = [(0.0, 0.0)] + [(R * math.sin(a0 + (a1 - a0) * s / 4), R * math.cos(a0 + (a1 - a0) * s / 4)) for s in range(5)]
            out.append((poly, 0, k))
    else:
        out = [([(-1, -1), (1, -1), (1, 1), (-1, 1)], 0, 0)]
    return out[:MAX_PIECES]

def clip_poly(poly):
    """Clips a polygon to the source frame -1..1 (Sutherland-Hodgman); pie slices go past the frame."""
    def clip(pts, inside, inter):
        res = []
        for i in range(len(pts)):
            p, q = pts[i], pts[(i + 1) % len(pts)]
            if inside(q):
                if not inside(p): res.append(inter(p, q))
                res.append(q)
            elif inside(p): res.append(inter(p, q))
        return res
    pts = list(poly)
    for ax_, s in ((0, 1), (0, -1), (1, 1), (1, -1)):
        if not pts: break
        def inside(p, ax_=ax_, s=s): return p[ax_] * s <= 1.0 + 1e-9
        def inter(p, q, ax_=ax_, s=s):
            t = (s - p[ax_]) / (q[ax_] - p[ax_]); return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        pts = clip(pts, inside, inter)
    return pts

def centroid(poly):
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))

def ranks(pieces, order, seed):
    n = len(pieces)
    if n <= 1: return [0.0] * n
    cs = [centroid(p[0]) for p in pieces]
    key = {
        "index": lambda i: i, "reverse": lambda i: -i,
        "center": lambda i: round(math.hypot(*cs[i]), 4), "edges": lambda i: -round(math.hypot(*cs[i]), 4),
        "random": lambda i: ihash(seed, i, 17), "lr": lambda i: round(cs[i][0], 4), "rl": lambda i: -round(cs[i][0], 4),
        "tb": lambda i: -round(cs[i][1], 4), "bt": lambda i: round(cs[i][1], 4),
        "angle": lambda i: round(math.atan2(cs[i][0], cs[i][1]) % (2 * math.pi), 4),
    }.get(order, lambda i: i)
    idx = sorted(range(n), key=lambda i: (key(i), i))
    # equal keys share a rank (pieces at the same distance move together)
    out = [0.0] * n; levels = []
    for i in idx:
        k = key(i)
        if not levels or levels[-1] != k: levels.append(k)
        out[i] = len(levels) - 1
    m = max(1, len(levels) - 1)
    return [r / m for r in out]

PIVOTS = {"center": (0, 0), "top": (0, -1), "bottom": (0, 1), "left": (-1, 0), "right": (1, 0)}

# ---------------- scene ----------------
def base_pose(p, u):
    """Whole-picture pose (the motion engine's channels; effect channels are read separately)."""
    return se.pose(dict(p, waves=[w for w in p.get("waves", []) if w["ch"] in se.CH]), u)

def scene(p, u, sec, aspect):
    """Draw list for preset p (renderer 4) at effect time u (0..1) and clip seconds sec, frame aspect w / h."""
    u = clamp(u, 0.0, 1.0)
    fx = p.get("fx", {})
    P = base_pose(p, u)
    tracks = p.get("tracks", {}); waves = p.get("waves", [])
    F = dict(zip(FX_CH, channels(tracks, waves, FX_CH, FX_REST, FX_MIN, FX_MAX, u)))
    As = aspect
    Hg = forward(P, As)
    draws = []
    # shared look of every picture draw
    mask = fx.get("mask", {})
    mshape = SHAPES.index(mask["shape"]) if mask.get("shape") in SHAPES else -1
    msize = F["mask"] * MASK_K[mshape] * math.sqrt(As * As + 1) if mshape >= 0 else 0.0
    seed = float(fx.get("seed", 0))
    look = {
        "D0": [F["swirl"], F["ripple"], F["pinch"], F["wave"]],
        "D1": [F["zoomblur"], F["glitch"], F["scan"], F["dissolve"]],
        "D2": [F["sweep"], F["tint"], F["gray"], clamp(P["glow"], 0, 1)],
        "D3": [clamp(P["alpha"], 0, 1), clamp(P["rgb"], 0, 1), clamp(P["blur"], 0, 1), sec],
        "D4": [As, seed, 1.0, float(mshape)],
        "D5": [msize, F["bloom"], F["pixel"], clamp(float((fx.get("curl") or {}).get("paper", 0)), 0, 1)],
        "C0": hexcol(fx.get("tintColor", "#FFB347")), "C1": hexcol(fx.get("sweepColor", "#FFF4D6")), "C2": hexcol(fx.get("edgeColor", "#FF9A3C")),
    }
    overlays = fx.get("overlay", [])
    def over_draws(behind):
        for o in overlays:
            if bool(o.get("behind", False)) != behind: continue
            t = o.get("type"); mode = OVERLAYS.get(t)
            if mode is None or t == "frame": continue
            amt = F[o.get("ch", OVER_CH[t])]
            if amt <= 0.001: continue
            path = o.get("path", [[.5, .5], [.5, .5]])
            e = se.ease("inOutSine", u)
            x = path[0][0] + (path[-1][0] - path[0][0]) * e; y = path[0][1] + (path[-1][1] - path[0][1]) * e
            draws.append({"kind": "over", "O0": [float(mode), amt, As, sec], "O1": [x, 1 - y, float(o.get("size", 1)), u],
                          "O2": [0.0, 0.0, 0.0, 0.0], "OC": hexcol(o.get("color", "#FFFFFF"))})
    def particle_draws(front):
        for sysi, ps in enumerate(fx.get("particles", [])):
            if bool(ps.get("front", True)) != front: continue
            q = particles(ps, sysi, u, As, sec)
            if q: draws.append({"kind": "parts", "quads": q})
    def prop_draws(front):
        for i, pr in enumerate(fx.get("props", [])[:MAX_PROPS]):
            if (pr.get("layer", "front") == "front") != front: continue
            d = prop_draw(pr, i, u, sec, As, P, Hg)
            if d: draws.append(d)
    over_draws(True); prop_draws(False); particle_draws(False)
    # clones (whole picture copies behind)
    cl = fx.get("clones")
    if cl and F["cloneA"] > 0.001:
        n = int(clamp(cl.get("n", 3), 1, 12)); mode = cl.get("mode", "trail")
        items = []
        for k in range(n, 0, -1):
            Pk = dict(P); a = F["cloneA"]
            if mode == "trail":
                Pk = base_pose(p, clamp(u - k * float(cl.get("lag", .06)), 0, 1)); a *= 1 - k / (n + 1)
            elif mode == "radial":
                th = 2 * math.pi * k / n + u * float(cl.get("spin", 0)) * 2 * math.pi
                R = F["clone"] * .5
                Pk["tx"] = P["tx"] + math.cos(th) * R / As; Pk["ty"] = P["ty"] + math.sin(th) * R
                sc = float(cl.get("scale", .5)); Pk["sx"] = P["sx"] * sc; Pk["sy"] = P["sy"] * sc
            elif mode in ("line", "stack"):
                dx, dy = cl.get("d", [.25, 0])
                Pk["tx"] = P["tx"] + k * dx * F["clone"]; Pk["ty"] = P["ty"] + k * dy * F["clone"]
                if mode == "stack": a *= 1 - .12 * k
            elif mode == "twin":
                dx, dy = cl.get("d", [.2, 0]); sgn = 1 if k % 2 else -1; step = (k + 1) // 2
                Pk["tx"] = P["tx"] + sgn * step * dx * F["clone"]; Pk["ty"] = P["ty"] + sgn * step * dy * F["clone"]
            elif mode == "fan":
                c = k - (n + 1) / 2.0 if n > 1 else 1
                if c == 0: continue
                ang = float(cl.get("angle", 18)); an = cl.get("anchor", [0, .5])
                Pk["rot"] = P["rot"] + c * ang * F["clone"]; Pk["ax"] = an[0]; Pk["ay"] = an[1]
            Hk = forward(Pk, As)
            items.append(picture_draw([(-1, -1), (1, -1), (1, 1), (-1, 1)], Hk, look, a * (1 - .15 * (k - 1) / max(1, n) if mode == "stack" else 1), 1.0 - (.12 * k if mode == "stack" else 0)))
        clone_items = [it for it in items if it]
        if not cl.get("front"): draws.extend(clone_items); clone_items = []
    else: clone_items = []
    # the picture: curl, or pieces
    curl = fx.get("curl")
    if curl is not None and F["curl"] > 0.0005:
        ang = math.radians(float(curl.get("angle", 30))); n = (math.cos(ang), math.sin(ang)); R = float(curl.get("radius", .2))
        E = abs(n[0]) * As + abs(n[1])
        L = E - F["curl"] * (2 * E + math.pi * R)
        d = dict(look); d = {k: list(v) for k, v in look.items()}
        draws.append({"kind": "curl", "Hi": inv3(Hg), "CU": [n[0], n[1], R, L], **d})
    else:
        split = fx.get("split"); pieces = make_pieces(split)
        piece = fx.get("piece", {})
        st = fx.get("stagger", {}); spread = clamp(float(st.get("spread", 0)), 0, .95)
        rk = ranks(pieces, st.get("order", "index"), int(fx.get("seed", 0)))
        ptr = piece.get("tracks", {}); pwv = piece.get("waves", []); alt = piece.get("alt", [])
        pivot = piece.get("pivot", "center"); cull = bool(piece.get("cull", False)); wph = float(piece.get("wavePhase", 0))
        items = []
        for i, (poly, row, col) in enumerate(pieces):
            ui = clamp((u - rk[i] * spread) / (1 - spread), 0, 1) if spread > 0 else u
            wv = [dict(w, phase=w.get("phase", 0) + rk[i] * wph) for w in pwv] if wph else pwv
            v = dict(zip(PIECE_CH, channels(ptr, wv, PIECE_CH, PIECE_REST, PIECE_MIN, PIECE_MAX, ui))) if (ptr or pwv) else dict(zip(PIECE_CH, PIECE_REST))
            if i % 2 == 1:
                for c in alt:
                    if c in v and c not in ("s", "sx", "sy", "alpha"): v[c] = -v[c]
            cpoly = clip_poly(poly)
            if len(cpoly) < 3: continue
            cx, cy = centroid(cpoly)
            fx_, fy_ = cx / 2, -cy / 2                        # centroid in pose units (+y down)
            minx = min(q[0] for q in cpoly); maxx = max(q[0] for q in cpoly); miny = min(q[1] for q in cpoly); maxy = max(q[1] for q in cpoly)
            if pivot == "inner":   # hinge on the side that faces the frame centre (folding paper)
                pv = ((-1 if fx_ > 0 else 1), 0) if abs(fx_) > abs(fy_) + 1e-9 else ((0, -1 if fy_ > 0 else 1) if abs(fy_) > 1e-9 else (0, 0))
            else: pv = PIVOTS.get(pivot, (0, 0))
            ax_ = fx_ + pv[0] * (maxx - minx) / 4; ay_ = fy_ + pv[1] * (maxy - miny) / 4
            if pivot == "frame": ax_, ay_ = 0.0, 0.0      # everything turns / grows about the frame centre
            h1, h2, h3 = ihash(int(fx.get("seed", 0)), i, 1), ihash(int(fx.get("seed", 0)), i, 2), ihash(int(fx.get("seed", 0)), i, 3)
            Pp = pose_dict(tx=v["tx"] + fx_ * v["burst"] + (h1 - .5) * v["jitter"], ty=v["ty"] + fy_ * v["burst"] + (h2 - .5) * v["jitter"],
                           sx=v["sx"] * v["s"], sy=v["sy"] * v["s"], rot=v["rot"] + (h3 * 2 - 1) * v["spin"], rx=v["rx"], ry=v["ry"], ax=ax_, ay=ay_)
            H = mat_mul(Hg, forward(Pp, As))
            shade = .72 + .28 * abs(math.cos(math.radians(Pp["rx"] + P["rx"])) * math.cos(math.radians(Pp["ry"] + P["ry"])))
            d = picture_draw(cpoly, H, look, v["alpha"], shade, cull)
            rim = clamp(float(piece.get("rim", 0)), 0, .2)
            if d and rim > 0:      # renderer 6: a bright glass edge behind the piece (white rim), glinting as the piece turns
                vis = clamp((abs(v["rx"]) + abs(v["ry"])) / 25.0, 0, 1)
                gl = abs(math.sin(math.radians(v["rx"] * 1.3 + v["ry"] + (v["rot"] + (h3 * 2 - 1) * v["spin"]) * .6) + i * .7)) ** 3
                rp = clip_poly([(cx + (x - cx) * (1 + rim), cy + (y - cy) * (1 + rim)) for (x, y) in cpoly])
                if len(rp) >= 3:
                    lk = {kk: list(vv) for kk, vv in look.items()}; lk["D2"][3] = 1.0; lk["D2"][0] = -1.0
                    rd = picture_draw(rp, H, lk, v["alpha"] * vis * (.3 + .7 * gl), shade, False)
                    if rd: rd["depth"] = d["depth"]; items.append(rd)
            if d: items.append(d)
        if any(abs(it["depth"] - items[0]["depth"]) > 1e-6 for it in items):
            items.sort(key=lambda it: -it["depth"])
        draws.extend(items)
    draws.extend(clone_items)          # clones drawn over the picture ("front": ghost echoes)
    prop_draws(True)
    over_draws(False)
    if mshape >= 0 and F["frame"] > 0.001 and msize > 0.02:
        fr = fx.get("mask", {})
        draws.append({"kind": "over", "O0": [8.0, F["frame"], As, sec], "O1": [.5, .5, 1.0, u], "O2": [float(mshape), msize, float(fr.get("width", .035)), 0.0], "OC": hexcol(fr.get("color", "#FFD54A"))})
    particle_draws(True)
    return draws

def prop_rect(pr, As):
    """Prop rectangle (x0, y0, x1, y1) in half-height units, y up (the frame spans x -As..As, y -1..1).
    pad: [l, b, r, t] around the picture (+ padw: [l, r] in picture widths); box: [cx (frame half-widths), cy, hw, hh];
    fit: [aspect, frac] sizes a box to fit frac of the frame keeping its aspect."""
    if "pad" in pr:
        l, b, r, t = [float(x) for x in pr["pad"]]; wl, wr = [float(x) for x in pr.get("padw", [0, 0])]
        return (-As - l - wl * 2 * As, -1 - b, As + r + wr * 2 * As, 1 + t)
    cx, cy, hw, hh = [float(x) for x in pr.get("box", [0, 0, .3, .3])]
    if "fit" in pr:
        ar, fr = [float(x) for x in pr["fit"]]; hh = min(fr, fr * As / ar); hw = hh * ar
    ox, oy = [float(x) for x in pr.get("off", [0, 0])]     # off: extra offset in half-height units (e.g. a paw just right of the picture)
    return (cx * As + ox - hw, cy + oy - hh, cx * As + ox + hw, cy + oy + hh)

def prop_draw(pr, i, u, sec, As, P, Hg):
    mode = PROPS.get(pr.get("kind"))
    if mode is None: return None
    v = dict(zip(PROP_CH, channels(pr.get("tracks", {}), pr.get("waves", []), PROP_CH, PROP_REST, PROP_MIN, PROP_MAX, u)))
    att = pr.get("attach", "frame") == "picture"
    alpha = v["alpha"] * (clamp(P["alpha"], 0, 1) if att else 1.0)
    if alpha <= 0.001: return None
    x0, y0, x1, y1 = prop_rect(pr, As)
    if x1 - x0 <= 1e-6 or y1 - y0 <= 1e-6: return None
    pv = pr.get("pivot", [0, 0])
    xs = ((x0 + x1) / 2 + float(pv[0]) * (x1 - x0) / 2) / As; ys = (y0 + y1) / 2 + float(pv[1]) * (y1 - y0) / 2
    Pp = pose_dict(tx=v["tx"], ty=v["ty"], sx=v["sx"] * v["s"], sy=v["sy"] * v["s"], rot=v["rot"], rx=v["rx"], ry=v["ry"], ax=xs / 2, ay=-ys / 2)
    H = forward(Pp, As)
    if att: H = mat_mul(Hg, H)
    quad = [(x0 / As, y0, 0.0, 0.0), (x1 / As, y0, 1.0, 0.0), (x1 / As, y1, 1.0, 1.0), (x0 / As, y1, 0.0, 1.0)]
    pts = [mat_apply(H, x, y) for (x, y, _, _) in quad]
    if any(w <= 1e-4 for (_, _, w) in pts): return None
    rx = v["rx"] + (P["rx"] if att else 0); ry = v["ry"] + (P["ry"] if att else 0)
    shade = .72 + .28 * abs(math.cos(math.radians(rx)) * math.cos(math.radians(ry)))
    W = x1 - x0; Hh = y1 - y0
    ndc = [(x / w, y / w) for (x, y, w) in pts]
    edge = lambda a, b: math.hypot((ndc[b][0] - ndc[a][0]) * As / 2, (ndc[b][1] - ndc[a][1]) / 2)
    hfrac = max((edge(0, 3) + edge(1, 2)) / 2, 1e-3)      # prop height on screen, in frame heights (for antialiasing)
    inner = [(-As - x0) / W * 2 - 1, (-1 - y0) / Hh * 2 - 1, (As - x0) / W * 2 - 1, (1 - y0) / Hh * 2 - 1]
    cols = [hexcol(c) for c in (pr.get("colors") or [])[:3]]
    cols += [[1.0, 1.0, 1.0]] * (3 - len(cols))
    return {"kind": "prop", "verts": [(x, y, w, a, b) for (x, y, w), (_, _, a, b) in zip(pts, quad)],
            "P0": [float(mode), alpha, W / Hh, sec], "P1": [v["p0"], v["p1"], v["p2"], v["p3"]], "P2": inner,
            "P3": [float(pr.get("seed", i)), As, shade, hfrac], "PC0": cols[0], "PC1": cols[1], "PC2": cols[2]}

def picture_draw(poly, H, look, alpha, shade, cull=False):
    if alpha <= 0.001: return None
    pts = [mat_apply(H, x, y) for (x, y) in poly]
    if any(w <= 1e-4 for (_, _, w) in pts): return None
    if cull:
        a = 0.0
        for i in range(len(pts)):
            x0, y0 = pts[i][0] / pts[i][2], pts[i][1] / pts[i][2]; x1, y1 = pts[(i + 1) % len(pts)][0] / pts[(i + 1) % len(pts)][2], pts[(i + 1) % len(pts)][1] / pts[(i + 1) % len(pts)][2]
            a += x0 * y1 - x1 * y0
        if a <= 0: return None
    d = {k: list(v) for k, v in look.items()}
    d["D3"][0] *= alpha; d["D4"][2] = shade
    return {"kind": "piece", "verts": [(x, y, w, (sx + 1) / 2, (sy + 1) / 2) for (x, y, w), (sx, sy) in zip(pts, poly)], "depth": sum(w for _, _, w in pts) / len(pts), **d}

def particles(ps, sysi, u, As, sec=0.0):
    k = PARTS.index(ps.get("type", "dot")) if ps.get("type") in PARTS else 0
    n = int(clamp(ps.get("n", 20), 1, 200)); emit = ps.get("emit", "burst")
    t0, t1 = ps.get("t", [0, 1]); life = clamp(float(ps.get("life", .6)), .05, 1)
    at = ps.get("at", [.5, .5]); ax, ay = at[0] * As, at[1]
    s0, s1 = ps.get("size", [.04, .08]); speed = float(ps.get("speed", .5)); grav = float(ps.get("gravity", 0))
    spin = float(ps.get("spin", 0)); sway = float(ps.get("sway", 0)); R = float(ps.get("radius", .4)); turns = float(ps.get("turns", 1))
    cols = [hexcol(c) for c in ps.get("colors", ["#FFFFFF"])]; op = float(ps.get("opacity", 1)); grow = ps.get("grow", "pop")
    seed = int(ps.get("seed", 1)) * 131 + sysi
    period = float(ps.get("period", 0))
    upright = bool(ps.get("upright", False)); stretch = clamp(float(ps.get("stretch", 1)), .2, 12)     # renderer 7
    L = life * (t1 - t0)
    if L <= 0 and period <= 0: return []
    out = []
    for i in range(n):
        if period > 0:        # loops forever: lifetime = period seconds, own phase per particle
            x0 = sec / period + ihash(seed, i, 99)
            cyc = math.floor(x0); a = x0 - cyc
            h = [ihash(seed + int(cyc) * 7919, i, j) for j in range(7)]
        else:
            h = [ihash(seed, i, j) for j in range(7)]
            birth = t0 + h[0] * (t1 - t0 - L)
            a = (u - birth) / L
            if a < 0 or a > 1: continue
        if emit == "burst":
            th = 2 * math.pi * h[1]; dist = speed * (.35 + .65 * h[2]) * se.ease("outCubic", a)
            x = ax + math.cos(th) * dist; y = ay + math.sin(th) * dist + grav * a * a
        elif emit == "rise":
            x = (.05 + .9 * h[1]) * As + math.sin(a * 8.17 + h[2] * 6.28) * sway * .05; y = 1.15 - a * 1.35 * speed * (.8 + .4 * h[3])
        elif emit == "rain":
            x = h[1] * As + math.sin(a * 6.28 + h[2] * 6.28) * sway * .05; y = -.15 + a * 1.3 * speed * (.8 + .4 * h[3])
        elif emit == "swirl":
            th = 2 * math.pi * h[1] + a * turns * 2 * math.pi; rr = R * (1 - se.ease("inQuad", a)) * (.6 + .4 * h[2])
            x = ax + math.cos(th) * rr; y = ay + math.sin(th) * rr
        elif emit == "spiral":
            th = 2 * math.pi * h[1] + a * turns * 2 * math.pi; rr = R * se.ease("outCubic", a) * (.5 + .5 * h[2])
            x = ax + math.cos(th) * rr; y = ay + math.sin(th) * rr
        elif emit == "orbit":
            th = 2 * math.pi * h[1] + u * turns * 2 * math.pi; rr = R * (.85 + .3 * h[2])
            x = ax + math.cos(th) * rr * As * .6; y = ay + math.sin(th) * rr
        elif emit == "fountain":
            vx = (h[1] - .5) * speed * .9; vy = -speed * (.8 + .4 * h[2])
            x = ax + vx * a; y = ay + vy * a + grav * a * a
        elif emit == "edge":
            per = h[1] * 4; side = int(per); f = per - side
            ex, ey = [(f * As, 0), (As, f), ((1 - f) * As, 1), (0, 1 - f)][min(side, 3)]
            dx, dy = ex - As / 2, ey - .5; dl = math.hypot(dx, dy) or 1
            x = ex + dx / dl * speed * a * .3; y = ey + dy / dl * speed * a * .3
        elif emit == "sweep":
            x = (-.15 + a * 1.3) * As; y = h[1] * 1.1 - .05 + math.sin(a * 6 + h[2] * 6) * .03
        else:  # float: twinkle in place, slow drift
            x = h[1] * As + math.sin(a * 2 + h[3] * 6) * .02; y = h[2] - a * speed * .15
        if grow == "none": sc = 1.0
        elif grow == "expand": sc = .4 + .9 * a
        elif grow == "twinkle": sc = smooth(0, .2, a) * (1 - smooth(.6, 1, a)) * (.7 + .3 * math.sin(a * 18.85 + h[4] * 6.28))
        else: sc = smooth(0, .12, a) * (1 - smooth(.7, 1, a))
        al = op * min(1.0, a / .08) * min(1.0, (1 - a) / .2) if grow != "none" else op * min(1.0, a / .05) * min(1.0, (1 - a) / .1)
        size = (s0 + (s1 - s0) * h[3]) * sc
        if size <= 1e-4 or al <= 1e-3: continue
        rot = math.radians((0.0 if upright else h[4] * 360) + spin * a)
        flip = math.cos(a * 12 * (.5 + h[5]) + h[5] * 6) if k == 4 else 1.0
        c = cols[int(h[5] * len(cols)) % len(cols)]
        hs = size / 2; cs_, sn_ = math.cos(rot), math.sin(rot)
        corners = []
        for qx, qy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            lx, ly = qx * hs * flip, qy * hs * stretch        # y-up local
            wx = lx * cs_ - ly * sn_; wy = lx * sn_ + ly * cs_
            X = x + wx; Y = y - wy                            # screen y is down
            corners.append((X / As * 2 - 1, 1 - Y * 2, qx, qy))
        out.append({"c": corners, "col": c + [al], "k": float(k)})
        if len(out) >= MAX_PARTICLES: break
    return out

"""Checks for effect animations (renderer 4): the fx block (types, sizes, colours, limits) and a pixel rest test with the app's shader:
an In effect must end exactly on the untouched picture, an Out effect must start on it (so cuts never jump)."""
import os, sys, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fx_engine as fe
FXR = dict(zip(fe.FX_CH, zip(fe.FX_MIN, fe.FX_MAX)))
PCR = dict(zip(fe.PIECE_CH, zip(fe.PIECE_MIN, fe.PIECE_MAX)))
HEX = re.compile(r"#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
SPLITS = {"none", "grid", "zag", "shards", "pie"}
EMITS = {"burst", "rise", "rain", "swirl", "spiral", "orbit", "fountain", "edge", "sweep", "float"}
GROWS = {"pop", "none", "expand", "twinkle"}
CLONE_MODES = {"trail", "radial", "line", "stack", "twin", "fan"}
PIVOTS = {"center", "top", "bottom", "left", "right", "inner", "frame"}
TARGETS = {"clip", "text", "sticker"}
FX_KEYS = {"split", "stagger", "piece", "clones", "mask", "curl", "particles", "overlay", "tintColor", "sweepColor", "edgeColor", "seed", "props"}
PRR = dict(zip(fe.PROP_CH, zip(fe.PROP_MIN, fe.PROP_MAX)))
PROP_KEYS = {"kind", "layer", "attach", "pad", "padw", "box", "fit", "off", "pivot", "tracks", "waves", "colors", "seed"}
REST_TOL = 0.006           # mean abs difference (0..1) allowed between the rest frame and the untouched picture

def num(x, lo, hi): return isinstance(x, (int, float)) and not isinstance(x, bool) and lo <= x <= hi

def check_keys(keys, rng, where, bad):
    for ch, kf in keys.items():
        if ch not in rng: bad(f"{where}: channel {ch}"); continue
        if not 1 <= len(kf) <= 256: bad(f"{where}: {ch} key count")
        last = -1
        for k in kf:
            if not (0 <= k[0] <= 1) or k[0] < last: bad(f"{where}: {ch} time {k[0]}")
            last = k[0]
            if not num(k[1], *rng[ch]): bad(f"{where}: {ch} value {k[1]}")

def check_fx(p, where, bad):
    fx = p.get("fx") or {}
    for k in fx:
        if k not in FX_KEYS: bad(f"{where}: fx key {k}")
    for k in ("tintColor", "sweepColor", "edgeColor"):
        if k in fx and not HEX.match(str(fx[k])): bad(f"{where}: {k}")
    sp = fx.get("split", {"type": "none"})
    if sp.get("type", "none") not in SPLITS: bad(f"{where}: split type")
    n = {"none": 1, "grid": sp.get("cols", 1) * sp.get("rows", 1), "zag": 2, "shards": 2 * sp.get("cols", 1) * sp.get("rows", 1), "pie": sp.get("n", 1)}.get(sp.get("type", "none"), 99)
    if not 1 <= n <= fe.MAX_PIECES: bad(f"{where}: {n} pieces (max {fe.MAX_PIECES})")
    if sp.get("type") == "grid" and not (1 <= sp.get("cols", 1) <= 16 and 1 <= sp.get("rows", 1) <= 16): bad(f"{where}: grid size")
    if sp.get("type") == "shards" and not (1 <= sp.get("cols", 1) <= 6 and 1 <= sp.get("rows", 1) <= 6): bad(f"{where}: shards size")
    st = fx.get("stagger", {})
    if st and (st.get("order", "index") not in fe.ORDERS or not num(st.get("spread", 0), 0, .95)): bad(f"{where}: stagger")
    pc = fx.get("piece", {})
    check_keys(pc.get("tracks", {}), PCR, where + " piece", bad)
    for w in pc.get("waves", []):
        if w.get("ch") not in PCR or not num(w.get("freq", 1), 0, 60): bad(f"{where}: piece wave {w}")
    if pc.get("pivot", "center") not in PIVOTS: bad(f"{where}: piece pivot")
    if "rim" in pc and not num(pc["rim"], 0, .2): bad(f"{where}: piece rim")
    for a in pc.get("alt", []):
        if a not in PCR: bad(f"{where}: piece alt {a}")
    cl = fx.get("clones")
    if cl and (cl.get("mode", "trail") not in CLONE_MODES or not 1 <= cl.get("n", 1) <= 12): bad(f"{where}: clones")
    mk = fx.get("mask")
    if mk and (mk.get("shape", "circle") not in fe.SHAPES or ("color" in mk and not HEX.match(mk["color"]))): bad(f"{where}: mask")
    ps = fx.get("particles", [])
    if len(ps) > 6: bad(f"{where}: too many particle systems")
    if sum(s.get("n", 0) for s in ps) > fe.MAX_PARTICLES: bad(f"{where}: more than {fe.MAX_PARTICLES} particles")
    for s in ps:
        if s.get("type") not in fe.PARTS or s.get("emit", "burst") not in EMITS or s.get("grow", "pop") not in GROWS or not 1 <= s.get("n", 0) <= 200: bad(f"{where}: particles {s.get('type')}")
        for c in s.get("colors", []):
            if not HEX.match(c): bad(f"{where}: particle colour {c}")
    ov = fx.get("overlay", [])
    if len(ov) > 6: bad(f"{where}: too many overlays")
    for o in ov:
        if o.get("type") not in fe.OVERLAYS or ("color" in o and not HEX.match(o["color"])): bad(f"{where}: overlay {o.get('type')}")
    pr = fx.get("props", [])
    if len(pr) > fe.MAX_PROPS: bad(f"{where}: too many props")
    for q in pr:
        for k in q:
            if k not in PROP_KEYS: bad(f"{where}: prop key {k}")
        if q.get("kind") not in fe.PROPS or q.get("layer", "front") not in ("front", "behind") or q.get("attach", "frame") not in ("frame", "picture"): bad(f"{where}: prop {q.get('kind')}")
        check_keys(q.get("tracks", {}), PRR, where + " prop", bad)
        for c in q.get("colors", []):
            if not HEX.match(c): bad(f"{where}: prop colour {c}")
        for k, n in (("pad", 4), ("padw", 2), ("box", 4), ("fit", 2), ("off", 2), ("pivot", 2)):
            if k in q and (len(q[k]) != n or not all(num(x, -20, 20) for x in q[k])): bad(f"{where}: prop {k}")
    if not set(p.get("targets", ["clip"])) <= TARGETS: bad(f"{where}: targets")
    if "dur" in p and not num(p["dur"], 200, 4000): bad(f"{where}: dur")

_img = None
def check_rest(p, where, bad):
    global _img
    import fx_render as fr
    from fx_distinct import sample_image
    if p["kind"] == "combo": return
    if _img is None: _img = sample_image(64, 64)
    ref = fr.frame({"id": "_", "kind": "in", "tracks": {}, "fx": {}}, 1.0, _img, 64, 64, 0).astype(np.float32) / 255
    u = 1.0 if p["kind"] == "in" else 0.0
    got = fr.frame(p, u, _img, 64, 64, u * p.get("dur", 1000) / 1000).astype(np.float32) / 255
    d = float(np.abs(got - ref).mean())
    if d > REST_TOL: bad(f"{where}: {'In must end' if u else 'Out must start'} on the untouched picture (difference {d:.3f})")

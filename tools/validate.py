#!/usr/bin/env python3
"""Validates motions/catalog.json and every preset (schema + safety + rest-pose rules). Exit 1 on any problem."""
import json, os, sys, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsl import renderer_for
import fx_validate
R = os.path.join(os.path.dirname(__file__), '..', 'motions')
EASES = set(json.load(open(os.path.join(R, 'schema.json')))['properties']['tracks']['patternProperties']['^(tx|ty|sx|sy|s|rot|rx|ry|alpha|blur|reveal|rgb|glow)$']['items']['prefixItems'][2]['enum'])
RANGE = {"tx": (-4, 4), "ty": (-4, 4), "sx": (-8, 8), "sy": (-8, 8), "s": (-8, 8), "rot": (-3600, 3600), "rx": (-180, 180), "ry": (-180, 180), "alpha": (0, 1), "blur": (0, 1), "reveal": (0, 1), "rgb": (0, 1), "glow": (0, 1)}
REST = {"tx": 0, "ty": 0, "sx": 1, "sy": 1, "s": 1, "rot": 0, "rx": 0, "ry": 0, "alpha": 1, "blur": 0, "reveal": 1, "rgb": 0, "glow": 0}
errs = []
def bad(m): errs.append(m)
def check(p, where):
    if p.get("format") != 1: bad(f"{where}: format")
    if not re.fullmatch(r"[a-z0-9_\-]{1,48}", str(p.get("id"))): bad(f"{where}: id")
    fxp = p.get("renderer", 1) >= 4          # effect animation: fx channels, Out kind, fx block, pixel rest test
    if p.get("kind") not in (("in", "out", "combo") if fxp else ("in", "combo")): bad(f"{where}: kind")
    if not isinstance(p.get("name"), str) or len(p["name"]) > 40: bad(f"{where}: name")
    tr = p.get("tracks", {}); wv = p.get("waves", [])
    if not tr and not wv: bad(f"{where}: empty")
    rng = dict(RANGE, **fx_validate.FXR) if fxp else RANGE
    for ch, keys in tr.items():
        if ch not in rng: bad(f"{where}: channel {ch}"); continue
        if not 1 <= len(keys) <= 256: bad(f"{where}: {ch} key count")
        last = -1
        for kf in keys:
            t, v = kf[0], kf[1]
            if not (0 <= t <= 1) or t < last: bad(f"{where}: {ch} time {t}")
            last = t
            lo, hi = rng[ch]
            if not (lo <= v <= hi): bad(f"{where}: {ch} value {v}")
            if len(kf) > 2 and kf[2] not in EASES: bad(f"{where}: ease {kf[2]}")
        if ch in REST and p.get("kind") == "in" and abs(keys[-1][1] - REST[ch]) > 1e-6: bad(f"{where}: In must end at rest ({ch}={keys[-1][1]})")
        if ch in REST and p.get("kind") == "out" and keys[0][0] == 0 and abs(keys[0][1] - REST[ch]) > 1e-6: bad(f"{where}: Out must start at rest ({ch}={keys[0][1]})")
    if len(wv) > 8: bad(f"{where}: waves")
    for w in wv:
        if w.get("ch") not in rng or not (0 <= w.get("freq", 1) <= 60): bad(f"{where}: wave {w}")
        if p.get("kind") == "in" and w.get("env") not in ("fadeOut", "bell"): bad(f"{where}: In waves must fade out")
        if p.get("kind") == "out" and w.get("env") not in ("fadeIn", "bell"): bad(f"{where}: Out waves must fade in")
    need = renderer_for(p)
    if p.get("renderer", 1) != need: bad(f"{where}: renderer should be {need}")
    if p.get("wipeShape") not in (None, "circle", "diamond", "splitx", "splity", "clock"): bad(f"{where}: wipeShape")
    if fxp:
        fx_validate.check_fx(p, where, bad); fx_validate.check_rest(p, where, bad)
    elif p.get("fx") is not None: bad(f"{where}: fx block needs renderer 4")
    if len(p.get("tags", [])) > 16 or any(len(t) > 24 for t in p.get("tags", [])): bad(f"{where}: tags (max 16, 24 chars each)")
cat = json.load(open(os.path.join(R, 'catalog.json')))
if cat.get("schema") != 1: bad("catalog schema")
seen = set()
for e in cat["motions"]:
    if e["id"] in seen: bad(f"duplicate {e['id']}")
    seen.add(e["id"])
    body = open(os.path.join(R, e["file"]), "rb").read()
    if hashlib.sha256(body).hexdigest() != e["sha256"] or len(body) != e["bytes"]: bad(f"{e['id']}: sha/bytes mismatch (run generate.py)")
    if len(body) > 128 * 1024: bad(f"{e['id']}: too big")
    p = json.loads(body); check(p, e["file"])
    if p.get("renderer", 1) >= 4:   # effects carry an animated thumbnail (sprite sheet) that must match the catalog entry
        th = e.get("thumb")
        if not th: bad(f"{e['id']}: effect without thumbnail (run generate.py)")
        else:
            tb = open(os.path.join(R, th["file"]), "rb").read()
            if hashlib.sha256(tb).hexdigest() != th["sha256"] or len(tb) != th["bytes"]: bad(f"{e['id']}: thumbnail sha/bytes mismatch (run generate.py)")
            if len(tb) > 160 * 1024 or th["frames"] > th["cols"] * 8: bad(f"{e['id']}: thumbnail too big")
    for f in ("kind", "renderer", "category"):
        if p.get(f, {"renderer": 1}.get(f)) != e[f]: bad(f"{e['id']}: {f} differs from catalog")
ids = {e["id"] for e in cat["motions"]}
for old, new in cat.get("aliases", {}).items():
    if old in ids: bad(f"alias {old}: still exists as a motion")
    if new not in ids: bad(f"alias {old} -> {new}: target missing")
for e in cat["motions"]:
    if e["category"] not in cat["categories"]: bad(f"{e['id']}: category {e['category']} not in catalog categories")
TCH = {"tx": (-4, 4), "ty": (-4, 4), "s": (0, 8), "sx": (0, 8), "sy": (0, 8), "rot": (-3600, 3600), "rx": (-180, 180), "ry": (-180, 180), "alpha": (0, 1), "blur": (0, 1),
       "rgb": (0, 1), "reveal": (0, 1), "mask": (0, 1), "flash": (0, 1), "slice": (-1, 1), "ghost": (0, 1),
       "sweep": (0, 1), "kx": (-2, 2), "gray": (0, 1), "pixel": (0, 1)}          # last four: renderer 2
import trans_geom as tg
SHAPES = {"circle", "diamond", "heart", "star", "rect", "blinds", "bars", "clock", "diagonal"} | tg.SHAPES2
TT = dict(zip(tg.TCH, zip(tg.TMIN, tg.TMAX)))
def tile_gone(tl):
    tr = tl.get("tracks", {}); v = {c: (tr[c][-1][1] if c in tr else d) for c, d in zip(tg.TCH, tg.TREST)}
    return v["alpha"] <= .01 or v["s"] * min(v["sx"], v["sy"]) <= .05 or abs(v["tx"]) >= 1 or abs(v["ty"]) >= 1 or abs(v["rx"]) >= 89 or abs(v["ry"]) >= 89
def end(tr, ch, d): return tr[ch][-1][1] if ch in tr else d
for e in cat.get("transitions", []):
    if e["id"] in seen: bad(f"duplicate {e['id']}")
    seen.add(e["id"])
    body = open(os.path.join(R, e["file"]), "rb").read()
    if hashlib.sha256(body).hexdigest() != e["sha256"] or len(body) != e["bytes"]: bad(f"{e['id']}: sha/bytes mismatch (run generate.py)")
    p = json.loads(body); where = e["file"]
    if p.get("kind") != "transition" or e["kind"] != "transition": bad(f"{where}: kind")
    tr = p.get("tracks", {})
    if not tr: bad(f"{where}: empty")
    for ch, keys in tr.items():
        if ch not in TCH: bad(f"{where}: channel {ch}"); continue
        last = -1
        for kf in keys:
            if not (0 <= kf[0] <= 1) or kf[0] < last: bad(f"{where}: {ch} time")
            last = kf[0]
            if not (TCH[ch][0] <= kf[1] <= TCH[ch][1]): bad(f"{where}: {ch} value {kf[1]}")
            if len(kf) > 2 and kf[2] not in EASES: bad(f"{where}: ease {kf[2]}")
    if "mask" in p and p["mask"].get("shape") not in SHAPES: bad(f"{where}: mask shape")
    mk = p.get("mask") or {}
    if not (0 <= mk.get("n", 0) <= 24 and 0 <= mk.get("amp", 0) <= .25 and -720 <= mk.get("spin", 0) <= 720): bad(f"{where}: mask n / amp / spin")
    tl = p.get("tiles")
    if tl:
        if not (1 <= tl.get("cols", 1) <= 16 and 1 <= tl.get("rows", 1) <= 16 and tl.get("order", "index") in tg.ORDERS and 0 <= tl.get("spread", 0) <= .95): bad(f"{where}: tiles")
        if not tl.get("tracks"): bad(f"{where}: tiles without tracks")
        for ch, keys in tl.get("tracks", {}).items():
            if ch not in TT: bad(f"{where}: tile channel {ch}"); continue
            for kf in keys:
                if not (TT[ch][0] <= kf[1] <= TT[ch][1]) or len(kf) > 2 and kf[2] not in EASES: bad(f"{where}: tile {ch} key {kf}")
        for c in tl.get("alt", []):
            if c not in TT: bad(f"{where}: tile alt {c}")
    import generate as _g
    if p.get("renderer") != _g.trans_renderer(p) or e["renderer"] != p.get("renderer"): bad(f"{where}: renderer should be {_g.trans_renderer(p)}")
    # at p = 1 the outgoing clip must be gone, so the cut lands cleanly on B
    gone = (end(tr, "alpha", 1) <= .01 or end(tr, "mask", 0) >= .99 or end(tr, "reveal", 1) <= .01 or abs(end(tr, "tx", 0)) >= 1 or abs(end(tr, "ty", 0)) >= 1
            or end(tr, "s", 1) * min(end(tr, "sx", 1), end(tr, "sy", 1)) <= .05 or abs(end(tr, "ry", 0)) >= 89 or abs(end(tr, "rx", 0)) >= 89)
    if mk.get("invert") and end(tr, "mask", 0) < .99: gone = False           # an inverted mask keeps A inside the shape until mask reaches 1
    if tl and not tile_gone(tl) and not (end(tr, "alpha", 1) <= .01 or end(tr, "mask", 0) >= .99 or end(tr, "reveal", 1) <= .01): gone = False
    elif tl: gone = True
    if not gone: bad(f"{where}: clip A is still visible at the end")
print(f"{len(cat.get('transitions', []))} transitions checked")
import distinct
dp, dw = distinct.check()
for x in dp: bad(x)
print(f"{len(dw)} close (not failing) pairs; run tools/distinct.py --report to list them")
# transitions: the newest batch must not look like any other transition (numpy port of the app's Canvas transition renderer)
import trans_render
_tp, _tr, _tb = trans_render.check()
for d, a, b in _tb: bad(f"transition '{a}' looks like '{b}' (distance {d:.3f} < {trans_render.FAIL})")
print(f"transitions distinct: {len(_tb)} too similar (newest batch vs all; closest new pair gated at {trans_render.FAIL})")
import fx_distinct
fxp_ = [json.loads(open(os.path.join(R, e["file"]), "rb").read()) for e in cat["motions"] if e["renderer"] >= 4]
fp, fclose = fx_distinct.check(fxp_)
for x in fp: bad(x)
print(f"effects: {len(fxp_)} checked for distinctness ({len(fp)} too similar); run tools/fx_distinct.py --report for the closest pairs")
import vfx_lint
for x in vfx_lint.check(): bad(x)
print(f"{len(cat['motions'])} presets checked, {len(errs)} problems")
for x in errs: print(" -", x)
sys.exit(1 if errs else 0)

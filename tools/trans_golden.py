#!/usr/bin/env python3
"""Writes <app>/app/src/test/resources/motions/trans-golden.json: tile ranks / tile values and renderer-2 mask polygons from the
Python reference (trans_geom.py) for every renderer-2 transition, so the Kotlin port (TransGeom.kt) is checked against it."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import trans_geom as tg
R = os.path.join(HERE, "..", "motions")
def r(x): return round(float(x), 4)
if __name__ == "__main__":
    app = os.environ.get("EMMAV_APP", os.path.join(HERE, "..", "..", "emmavengers-android"))
    cat = json.load(open(os.path.join(R, "catalog.json"))); cases = []
    for e in cat["transitions"]:
        if e["renderer"] < 2: continue
        p = json.load(open(os.path.join(R, e["file"])))
        for prog in (.137, .5, .861):
            c = {"id": p["id"], "p": prog}
            if p.get("tiles"):
                tl = p["tiles"]; rk = tg.ranks(tl); c["ranks"] = [r(x) for x in rk]
                c["tiles"] = [[r(x) for x in tg.tile_values(tl, i, rk[i], prog)] for i in range(len(rk))]
            mk = p.get("mask") or {}
            if mk.get("shape") in tg.SHAPES2:
                for w, h in ((1080, 1920), (1920, 1080)):
                    wx, wy = p.get("wipe") or [1, 0]
                    items = tg.mask(mk["shape"], prog, w, h, mk.get("cx", .5) * w, mk.get("cy", .5) * h, mk.get("n", 0), mk.get("amp", 0), wx, wy, mk.get("spin", 0), p.get("seed", 0))
                    c.setdefault("masks", []).append({"w": w, "h": h, "items": [[[r(x) for x in o], [r(x) for x in hh] if hh else None] for o, hh in items]})
            cases.append(c)
    out = os.path.join(app, "app", "src", "test", "resources", "motions", "trans-golden.json")
    json.dump({"cases": cases}, open(out, "w"), separators=(",", ":"))
    print(len(cases), "cases ->", out, os.path.getsize(out) // 1024, "KB")

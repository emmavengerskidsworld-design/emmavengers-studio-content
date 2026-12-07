"""Writes golden scenes for the app's parity test: the Kotlin port (EffectScene.kt) must produce the same draw lists as this
reference for every effect. Output: <app>/app/src/test/resources/motions/fx-golden.json (presets + expected draws)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fx_engine as fe, generate
MOMENTS = [(.183, 9 / 16), (.471, 9 / 16), (.829, 16 / 9)]   # off round numbers: a saw/pulse wave edge must not fall exactly on a sample
def r(x): return round(float(x), 5)
def flat(d):
    k = d["kind"]; o = {"kind": k}
    if k in ("piece", "curl"):
        o["look"] = [r(x) for n in ("D0", "D1", "D2", "D3", "D4", "D5", "C0", "C1", "C2") for x in d[n]]
    if k == "prop":
        o["verts"] = [r(x) for v in d["verts"] for x in v]
        o["prop"] = [r(x) for n in ("P0", "P1", "P2", "P3", "PC0", "PC1", "PC2") for x in d[n]]
    if k == "piece": o["verts"] = [r(x) for v in d["verts"] for x in v]
    if k == "curl": o["hi"] = [r(x) for x in d["Hi"]]; o["cu"] = [r(x) for x in d["CU"]]
    if k == "over": o["over"] = [r(x) for n in ("O0", "O1", "O2", "OC") for x in d[n]]
    if k == "parts":
        out = []
        for q in d["quads"]:
            for i in (0, 1, 2, 0, 2, 3): out += [r(x) for x in list(q["c"][i]) + list(q["col"]) + [q["k"]]]
        o["parts"] = out
    return o
if __name__ == "__main__":
    app = os.environ.get("EMMAV_APP", os.path.join(HERE, "..", "..", "emmavengers-android"))
    cases = []; presets = {}
    for p, _, _ in generate.load_library():
        if p.get("renderer", 1) < 4: continue
        presets[p["id"]] = p
        for u, a in MOMENTS:
            sec = u * (3.2 if p["kind"] == "combo" else p.get("dur", 1000) / 1000)
            cases.append({"id": p["id"], "u": u, "sec": r(sec), "aspect": r(a), "draws": [flat(d) for d in fe.scene(p, u, r(sec), r(a))]})
    out = os.path.join(app, "app", "src", "test", "resources", "motions", "fx-golden.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"presets": list(presets.values()), "cases": cases}, open(out, "w"), separators=(",", ":"))
    print(len(cases), "cases ->", out, os.path.getsize(out) // 1024, "KB")

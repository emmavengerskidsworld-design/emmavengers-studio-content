"""Distinctness gate for effect animations (renderer 4): renders every effect with the app's own shader and flags pairs that
look nearly the same over time. Compared per tab, as the Animations sheet lists them:
In = In effects; Out = Out effects + In effects played backwards; Combo = Combo effects.
Distance = mean absolute colour difference over 12 moments (0..1), on a 48x48 render of the sample picture."""
import os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FAIL = 0.035      # below this two effects are treated as copies (calibrated on batch 003: closest real pair ~0.06)
N = 12; S = 48

def sample_image(w, h):
    from PIL import Image
    p = os.path.join(HERE, "assets", "sample.png")
    return np.asarray(Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS))

def film(p, img, reverse=False):
    import fx_render as fr
    out = []
    for i in range(N):
        u = i / (N - 1)
        if reverse: u = 1 - u
        sec = u * (4.0 if p["kind"] == "combo" else p.get("dur", 1000) / 1000)
        out.append(fr.frame(p, u, img, S, S, sec).astype(np.float32) / 255)
    return np.stack(out)

def check(presets, report=False):
    img = sample_image(S, S)
    fx = [p for p in presets if p.get("renderer", 1) >= 4]
    films = {}
    def f(p, rev=False):
        k = (p["id"], rev)
        if k not in films: films[k] = film(p, img, rev)
        return films[k]
    tabs = {"in": [(p, False) for p in fx if p["kind"] == "in"],
            "out": [(p, False) for p in fx if p["kind"] == "out"] + [(p, True) for p in fx if p["kind"] == "in"],
            "combo": [(p, False) for p in fx if p["kind"] == "combo"]}
    problems = []; closest = []
    for tab, items in tabs.items():
        for (a, ra), (b, rb) in itertools.combinations(items, 2):
            if tab == "out" and ra and rb: continue          # two reversed In effects were already compared in the In tab
            d = float(np.abs(f(a, ra) - f(b, rb)).mean())
            closest.append((d, tab, a["id"] + ("~rev" if ra else ""), b["id"] + ("~rev" if rb else "")))
            if d < FAIL: problems.append(f"{tab}: '{a['id']}' and '{b['id']}' look the same (distance {d:.3f} < {FAIL})")
    closest.sort()
    if report:
        for c in closest[:15]: print("  %.3f  %-5s %s  vs  %s" % c)
    return problems, closest[:1]

if __name__ == "__main__":
    import generate
    lib = generate.load_library()
    probs, c = check([p for p, _, _ in lib], report="--report" in sys.argv)
    print("\n".join(probs) or "effects: all distinct; closest pair %s" % (c,))

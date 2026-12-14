#!/usr/bin/env python3
"""Safety and quality gate for the Effects track's video effects (run by validate.py; standalone: python3 tools/vfx_lint.py [--report]).

Every effect: static rules (tools/vfx.py: no preprocessor, no new uniforms or direct texture access, bounded loops, a texture-read
budget, size cap), compiles headless as GLSL ES 1.00 in the renderer-2 program (and the v0.7.8 program for fxRenderer 1), draws the same
pixels twice, is not a black frame, changes the picture at some moment, and its published file / catalog entry / app-bundle copy match.
New (non-legacy) effects must also look different from every other effect: a pair counts as a copy when their mean colour distance is
below FAIL and also below half of what the stronger of the two changes in the picture (so two subtle but different effects pass)."""
import os, sys, json, hashlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vfx
FAIL = 0.035                  # same gate as the effect animations (fx_distinct.py)
TIMES = (0.25, 0.8, 1.1, 1.7, 2.2, 2.6)      # seconds into a 3 s layer
W, H = 72, 128
R = os.path.join(HERE, "..", "motions")

def films(lib, bad):
    import vfx_render as vr
    c = vr.ctx(); out = {}; warn = []
    hd = vfx.head(lib["headRenderer"])
    for e in lib["effects"]:
        i = e["id"]; b = vfx.body(i); legacy, v2 = vfx.sources(b, hd)
        try:
            fr = [c.draw(v2, W, H, t, seed=i) for t in TIMES]
            if e["fxRenderer"] == 1: c.compile(legacy)
        except vr.CompileError as x:
            bad(f"vfx {i}: does not compile: {str(x).strip()[:300]}"); continue
        if any(not np.array_equal(f, c.draw(v2, W, H, t, seed=i)) for f, t in zip(fr, TIMES)): bad(f"vfx {i}: not deterministic")
        if max(f.mean() for f in fr) < 6: bad(f"vfx {i}: draws a black frame")
        ch = max(np.abs(f.astype(int) - c.pic_img.astype(int)).mean() for f in fr)
        if ch < .5: (warn.append(i) if e.get("legacy") else bad(f"vfx {i}: does not change the picture"))
        out[i] = np.stack(fr).astype(np.float32) / 255
    pic = c.pic_img.astype(np.float32) / 255
    return out, warn, c.renderer, pic

# the same unsafe bodies the app's VfxCatalogTest feeds its VfxGuard: both sides must refuse them for the same reason
SELFTEST = {
    "uniform float X;\nvec4 fx(vec2 u){ return src(u); }": "uniform",
    "vec4 fx(vec2 u){ return texture2D(T, u); }": "texture2D",
    "#define X 1\nvec4 fx(vec2 u){ return src(u); }": "#",
    "vec4 fx(vec2 u){ float k = 0.; while (k < 3.) { k += 1.; } return src(u); }": "while",
    "vec4 fx(vec2 u){ vec4 c = vec4(0.); for (int i = 0; i < 100; i++){ c += src(u); } return c; }": "100 times",
    "vec4 fx(vec2 u){ vec4 c = vec4(0.); for (int i = 0; i < 40; i++){ for (int j = 0; j < 40; j++){ c += src(u); } } return c; }": "nested",
    "vec4 fx(vec2 u){ vec4 c = vec4(0.); for (int i = 0; i < 8; i++){ c += blurD(u, .1); } return c; }": "texture reads",
    "vec4 fx(vec2 u){ vec4 c = vec4(0.); for (float i = 0.; i < 8.; i += 1.){ c += src(u); } return c; }": "loop must look like",
    "vec4 fx(vec2 u){ gl_FragColor = src(u); return src(u); }": "gl_FragColor",
    "vec4 other(vec2 u){ return src(u); }": "missing",
    "vec4 fx(vec2 u){ return src(u); } // \u00e9": "non-ASCII",
    "vec4 fx(vec2 u){ return src(u); }" + " " * vfx.MAX_BODY: "characters",
}
def selftest(bad):
    for src, why in SELFTEST.items():
        p, _ = vfx.static_check(src)
        if not any(why in x for x in p): bad(f"vfx_lint self-test: a body breaking '{why}' was not refused ({p})")
    p, _ = vfx.static_check("// uniform #define while texture2D\n/* gl_FragColor */ vec4 fx(vec2 u){ return src(u); }")
    if p: bad(f"vfx_lint self-test: comments were treated as code ({p})")

def check(report=False):
    errs = []; bad = errs.append
    selftest(bad)
    lib = vfx.library(); vfx.check_meta(lib, bad)
    for e in lib["effects"]:
        p, _ = vfx.static_check(vfx.body(e["id"]))
        for x in p: bad(f"vfx {e['id']}: {x}")
    # published files, catalog section and app bundle agree
    cat = json.load(open(os.path.join(R, "catalog.json")))
    ents = {e["id"]: e for e in cat.get("videoEffects", [])}
    if set(ents) != {e["id"] for e in lib["effects"]}: bad("catalog videoEffects differ from vfx/library.json (run generate.py)")
    for i, ce in ents.items():
        fb = open(os.path.join(R, ce["file"]), "rb").read()
        if hashlib.sha256(fb).hexdigest() != ce["sha256"] or len(fb) != ce["bytes"]: bad(f"vfx {i}: sha/bytes mismatch (run generate.py)")
        d = json.loads(fb)
        if d.get("id") != i or d.get("format") != 1 or d.get("body") != vfx.body(i) or d.get("rev") != ce["rev"] or d.get("fxRenderer") != ce["fxRenderer"]: bad(f"vfx {i}: published file differs (run generate.py)")
        th = ce.get("thumb")
        if not th: bad(f"vfx {i}: no moving thumbnail (run generate.py)")
        elif any(th.get(k) != v for k, v in vfx.THUMB.items()) or th["bytes"] > 128 * 1024: bad(f"vfx {i}: thumbnail spec / size")
        if ce.get("core") and not os.path.exists(os.path.join(HERE, "..", "app-bundle", "vfx-thumbs", i + ".webp")): bad(f"vfx {i}: core effect without APK thumbnail (run generate.py)")
        if th:
            tb = open(os.path.join(R, th["file"]), "rb").read()
            if hashlib.sha256(tb).hexdigest() != th["sha256"] or len(tb) != th["bytes"]: bad(f"vfx {i}: thumbnail sha/bytes mismatch (run generate.py)")
    if [c[0] for c in cat.get("videoEffectCategories", [])] != [c[0] for c in lib["categories"]]: bad("catalog videoEffectCategories differ (run generate.py)")
    bun = json.load(open(os.path.join(HERE, "..", "app-bundle", "vfx.json")))
    if bun["head"] != vfx.head(lib["headRenderer"]): bad("app-bundle/vfx.json head differs (run generate.py)")
    core = {e["id"]: e for e in lib["effects"] if e.get("core")}
    if {x["id"] for x in bun["items"]} != set(core): bad("app-bundle/vfx.json items differ from the core effects (run generate.py)")
    for x in bun["items"]:
        if x["body"] != vfx.body(x["id"]) or x.get("rev") != core.get(x["id"], {}).get("rev"): bad(f"vfx {x['id']}: app-bundle copy differs (run generate.py)")
    fl, warn, rend, pic = films(lib, bad)
    chg = {i: float(np.abs(f - pic).mean()) for i, f in fl.items()}
    # distinctness: new effects against everything
    new = [e["id"] for e in lib["effects"] if not e.get("legacy") and e["id"] in fl]
    close = []
    for a, b in itertools.combinations(fl, 2):
        if a not in new and b not in new and not report: continue
        d = float(np.abs(fl[a] - fl[b]).mean()); close.append((d, a, b))
        if d < FAIL and d < .5 * max(chg[a], chg[b]) and (a in new or b in new): bad(f"vfx '{a}' looks like '{b}' (distance {d:.3f} < {FAIL}, changes {chg[a]:.3f} / {chg[b]:.3f})")
    close.sort()
    if report:
        print("closest pairs:"); [print(f"  {d:.3f} {a} ({chg[a]:.3f}) {b} ({chg[b]:.3f})") for d, a, b in close[:15]]
    print(f"video effects: {len(lib['effects'])} checked on {rend} ({len(new)} new gated for distinctness; {len(warn)} legacy effects idle at the sample moments: {', '.join(warn) or '-'})")
    return errs

if __name__ == "__main__":
    e = check("--report" in sys.argv)
    for x in e: print(" -", x)
    print("PASS" if not e else f"{len(e)} problems"); sys.exit(1 if e else 0)

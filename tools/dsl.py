"""Tiny DSL to write motion presets. A batch file does `from dsl import *` and calls m(...).
Every preset is original work. See README.md for how a batch is published."""
def renderer_for(d):
    """Lowest renderer version that can play a preset (older apps skip entries that need a newer one)."""
    tr = d.get("tracks", {}); wv = d.get("waves", [])
    r = 1
    if d.get("anchor") or "rgb" in tr or any(w.get("shape") == "noise" or w["ch"] == "rgb" for w in wv): r = 2
    if "glow" in tr or any(w["ch"] == "glow" for w in wv) or d.get("wipeShape"): r = 3
    if d.get("fx") is not None or d.get("kind") == "out" or any(c in FX_CH for c in tr) or any(w["ch"] in FX_CH for w in wv): r = 4
    if (d.get("fx") or {}).get("props") or "pixel" in tr or any(w["ch"] == "pixel" for w in wv): r = 5     # scene props, pixelate
    fx_ = d.get("fx") or {}
    if any(q.get("kind") in ("cracks", "cube") for q in fx_.get("props", [])) or (fx_.get("piece") or {}).get("rim"): r = 6     # glass cracks, cube faces, piece rims
    if any(q.get("upright") or float(q.get("stretch", 1)) != 1 for q in fx_.get("particles", [])): r = 7     # upright / stretched particles (rain streaks)
    return r
FX_CH = {"swirl", "ripple", "pinch", "wave", "zoomblur", "glitch", "scan", "dissolve", "sweep", "tint", "gray", "bloom",
         "curl", "mask", "frame", "clone", "cloneA", "curtain", "flare", "hole", "smoke", "rainbow", "vignette", "leak", "pixel"}
REG = []          # presets registered by the batch files that are loaded
def reset(): REG.clear()
def m(id, name, kind, cat, tags, tracks=None, waves=None, kids=False, wipe=None, anchor=None, blur=False, targets=None,
      shape=None, keywords=None, added=None):
    """kind: "in" | "combo" (an In preset also serves as Out: the app plays it backwards).
    keywords: extra search words (synonyms) on top of tags. shape: reveal shape (circle, diamond, splitx, splity)."""
    d = {"format": 1, "id": id, "name": name, "kind": kind, "category": cat, "tags": list(tags) + list(keywords or []), "renderer": 1, "tracks": tracks or {}}
    if waves: d["waves"] = waves
    if kids: d["kids"] = True
    if wipe: d["wipe"] = wipe
    if anchor: d["anchor"] = anchor
    if blur: d["motionBlur"] = True
    if targets: d["targets"] = targets
    if shape: d["wipeShape"] = shape
    d["renderer"] = renderer_for(d)
    d["_added"] = added
    REG.append(d)
    return d
def k(*pairs, e="outCubic"):
    """k((0, a), (1, b)): keyframes, the same easing on every segment."""
    return [[t, v, e] if i < len(pairs) - 1 else [t, v] for i, (t, v) in enumerate(pairs)]
def kk(*trip):
    """kk((t, v, ease), ...): explicit easing per segment (the last one's easing is ignored)."""
    return [list(x) for x in trip]
def w(ch, amp, freq, shape="sin", env="none", phase=0):
    return {"ch": ch, "amp": amp, "freq": freq, "phase": phase, "shape": shape, "env": env}
A = lambda e="outCubic", f=.5: k((0, 0), (f, 1), e=e)   # alpha 0 -> 1 over the first f of the animation
D = {"l": (1, 0), "r": (-1, 0), "u": (0, 1), "d": (0, -1)}
DN = {"l": "left", "r": "right", "u": "up", "d": "down"}

def fx(id, name, kind, cat, tags, tracks=None, waves=None, kids=False, keywords=None, added=None, dur=1000, trending=False, anchor=None, **effect):
    """An effect animation (renderer 4): a layered scene described as data (see README "Effects").
    kind: "in" (hidden -> rest), "out" (rest -> gone; listed in Out only) or "combo" (whole clip, loops).
    effect keys: split, stagger, piece, clones, mask, curl, particles, overlay, tintColor, sweepColor, edgeColor, seed."""
    d = {"format": 1, "id": id, "name": name, "kind": kind, "category": cat, "tags": list(tags) + list(keywords or []), "renderer": 4,
         "tracks": tracks or {}, "targets": ["clip"], "fx": effect}
    if waves: d["waves"] = waves
    if kids: d["kids"] = True
    if kind != "combo": d["dur"] = dur
    if anchor: d["anchor"] = anchor
    if trending: d["trending"] = True
    d["renderer"] = renderer_for(d)
    d["_added"] = added
    REG.append(d)
    return d
def P(type, n, emit, **kw):
    """A particle system: type dot|sparkle|star|heart|confetti|balloon|petal|smoke|drop|bubble|flower|ring.
    Renderer 7: upright=True (no random base rotation), stretch=k (height x k: a stretched soft dot is a rain streak)."""
    return dict(type=type, n=n, emit=emit, **kw)
def Prop(kind, **kw):
    """A scene prop (renderer 5): book|shadow|stage|balloon|news|print|table|phone|glass|envback|envfront|flap|rocket|paw|arcade|door|backdrop|cracks|cube (renderer 6).
    layer front|behind, attach frame|picture, pad/padw or box (+fit, off), pivot, tracks (tx ty sx sy s rot rx ry alpha p0..p3), colors, seed."""
    return dict(kind=kind, **kw)
def O(type, **kw):
    """An overlay: curtain|flare|rays|hole|smoke|rainbow|vignette|leak (its strength is the channel of the same name)."""
    return dict(type=type, **kw)

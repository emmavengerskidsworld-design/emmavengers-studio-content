"""Tiny DSL to write motion presets. A batch file does `from dsl import *` and calls m(...).
Every preset is original work. See README.md for how a batch is published."""
def renderer_for(d):
    """Lowest renderer version that can play a preset (older apps skip entries that need a newer one)."""
    tr = d.get("tracks", {}); wv = d.get("waves", [])
    r = 1
    if d.get("anchor") or "rgb" in tr or any(w.get("shape") == "noise" or w["ch"] == "rgb" for w in wv): r = 2
    if "glow" in tr or any(w["ch"] == "glow" for w in wv) or d.get("wipeShape"): r = 3
    return r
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

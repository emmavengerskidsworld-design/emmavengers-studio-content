#!/usr/bin/env python3
"""Generates motions/presets/*.json, motions/catalog.json and the app bundle (app-bundle/builtin.json).
How to add animations (a "batch"): copy tools/batches/002_online_batch.py to tools/batches/NNN_name.py, add m(...) lines,
then run  python3 tools/generate.py && python3 tools/validate.py  and publish (see README.md). Nothing else to edit.
All motions here are original."""
import json, os, hashlib, datetime, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dsl
from dsl import renderer_for
OUT = os.path.join(HERE, '..', 'motions')
BUNDLE = os.path.join(HERE, '..', 'app-bundle')
IN_CATS = ["fade", "zoom", "slide", "spin", "3d", "reveal", "bounce", "glitch", "kids"]
COMBO_CATS = ["loop", "kenburns"]
FX_CATS = ["scenes", "light", "glitch", "mask", "3d", "vibration", "particles", "kids"]      # effect animations (renderers 4-5)
# chips of the Animations sheet, in order ("trending" = entries flagged trending, "basic" = the simple motions, renderer 1-3)
CHIPS = ["trending", "scenes", "basic", "light", "glitch", "mask", "3d", "vibration", "particles", "kids"]
ALL_CATS = list(dict.fromkeys(IN_CATS + COMBO_CATS + FX_CATS))

def load_library():
    """Returns [(preset, core, added)]. Order: frozen legacy motions, then batches in file-name order (a later id replaces an earlier one)."""
    lib = {}
    for p in json.load(open(os.path.join(HERE, "legacy_kept.json"))):
        p = dict(p); p["format"] = 1; p["renderer"] = renderer_for(p)
        lib[p["id"]] = (p, True, "2026-11-04")
    for f in sorted(glob.glob(os.path.join(HERE, "batches", "*.py"))):
        dsl.reset(); env = {}
        exec(compile(open(f).read(), f, "exec"), env)
        core = bool(env.get("CORE", False)); added = env.get("ADDED", "2026-12-06")
        for p in dsl.REG:
            p = dict(p); p.pop("_added", None)
            old = lib.get(p["id"])   # an effect (renderer 4) must never take over a simple motion's id: saved projects and old apps rely on it
            if old and (old[0].get("renderer", 1) >= 4) != (renderer_for(p) >= 4): raise SystemExit(f"{f}: id {p['id']} is already a motion of another generation; pick a new id")
            lib[p["id"]] = (p, core, added)
    return list(lib.values())

# ================= TRANSITIONS (kind "transition"): the outgoing clip A animates away over the incoming B =================
T = []
def t(id, name, cat, tags, tracks, kids=False, **extra):
    d = {"format": 1, "id": id, "name": name, "kind": "transition", "category": cat, "tags": tags, "renderer": 1, "tracks": tracks}
    if kids: d["kids"] = True
    d.update(extra); d["_added"] = "2026-11-04"; T.append(d)
def lin(a, b, e="inOutCubic", t0=0, t1=1): return [[t0, a, e], [t1, b]]
FADE = lambda e="inOutCubic": [[0, 1, e], [1, 0]]
# basic
t("cross_soft", "Soft dissolve", "basic", ["dissolve", "fade", "cross"], {"alpha": FADE("inOutSine")})
t("dip_black_fast", "Quick dip to black", "basic", ["dip", "black", "fade"], {"alpha": [[0, 1, "linear"], [.5, 1, "hold"], [.5, 0]], "flash": [[0, 0, "inQuad"], [.5, 1, "outQuad"], [1, 0]]}, flash="#000000")
t("dip_white_soft", "Dip to white", "basic", ["dip", "white", "fade"], {"alpha": [[0, 1, "linear"], [.5, 1, "hold"], [.5, 0]], "flash": [[0, 0, "inOutSine"], [.5, 1, "inOutSine"], [1, 0]]}, flash="#FFFFFF")
t("dip_gold", "Dip to gold", "basic", ["dip", "gold", "warm"], {"alpha": [[0, 1, "linear"], [.5, 1, "hold"], [.5, 0]], "flash": [[0, 0, "inOutSine"], [.5, 1, "inOutSine"], [1, 0]]}, flash="#FFCC33")
t("blur_cross", "Blur dissolve", "basic", ["blur", "dissolve", "dreamy"], {"blur": lin(0, 1, "outCubic"), "alpha": FADE("inCubic")})
t("fade_zoom", "Fade zoom", "basic", ["fade", "zoom", "soft"], {"s": lin(1, 1.15, "outCubic"), "alpha": FADE()})
t("film_burn", "Film burn", "basic", ["film", "burn", "vintage", "flash"], {"alpha": FADE("inQuad"), "flash": [[0, 0, "inQuad"], [.45, .9, "outQuad"], [1, 0]], "blur": lin(0, .5)}, flash="#FF8A3D")
# slide & push
for d, (x, y) in {"l": (-1, 0), "r": (1, 0), "u": (0, -1), "d": (0, 1)}.items():
    nm = {"l": "left", "r": "right", "u": "up", "d": "down"}[d]
    t(f"push_{d}", f"Push {nm}", "slide", ["push", "slide", nm], {"tx": lin(0, x), "ty": lin(0, y)})
    t(f"smooth_slide_{d}", f"Smooth slide {nm}", "slide", ["slide", "smooth", nm], {"tx": lin(0, x * .35, "inOutSine"), "ty": lin(0, y * .35, "inOutSine"), "alpha": FADE("inOutSine")})
    t(f"whip_trail_{d}", f"Whip trail {nm}", "slide", ["whip", "fast", "trail", nm], {"tx": lin(0, x * 1.2, "inExpo"), "ty": lin(0, y * 1.2, "inExpo"), "ghost": [[0, 0, "inQuad"], [.6, 1, "linear"], [1, 1]], "blur": lin(0, .6, "inQuad")}, ghosts=4)
t("swoop_l", "Swoop", "slide", ["swoop", "curve", "slide"], {"tx": lin(0, -1, "inCubic"), "ty": [[0, 0, "outQuad"], [.5, -.12, "inQuad"], [1, 0]], "rot": lin(0, -12, "inCubic")})
t("card_slide", "Card slide", "slide", ["card", "slide", "shrink"], {"s": lin(1, .8, "outCubic"), "tx": [[0, 0, "linear"], [.3, 0, "inCubic"], [1, -1.1]]})
# masks & shapes
for sh, nm in [("circle", "Iris"), ("diamond", "Diamond iris"), ("heart", "Heart iris"), ("star", "Star iris"), ("rect", "Box open")]:
    t(f"mask_{sh}", nm, "mask", [sh, "iris", "shape", "reveal"], {"mask": lin(0, 1)}, mask={"shape": sh})
t("mask_circle_corner", "Corner iris", "mask", ["circle", "corner", "iris"], {"mask": lin(0, 1)}, mask={"shape": "circle", "cx": 0, "cy": 1})
t("blinds_v", "Vertical blinds", "mask", ["blinds", "bars", "stripes"], {"mask": lin(0, 1)}, mask={"shape": "bars"}, slices={"n": 10, "axis": "y"})
t("blinds_h", "Shutters", "mask", ["blinds", "shutter", "stripes"], {"mask": lin(0, 1)}, mask={"shape": "blinds"}, slices={"n": 6, "axis": "x"})
t("clock_wipe", "Clock wipe", "mask", ["clock", "radial", "wipe"], {"mask": lin(0, 1, "linear")}, mask={"shape": "clock"})
t("diagonal_wipe", "Diagonal wipe", "mask", ["diagonal", "wipe"], {"mask": lin(0, 1)}, mask={"shape": "diagonal"})
for d, w in {"l": [-1, 0], "r": [1, 0], "u": [0, -1], "d": [0, 1]}.items():
    nm = {"l": "left", "r": "right", "u": "up", "d": "down"}[d]
    t(f"soft_wipe_{d}", f"Wipe {nm}", "mask", ["wipe", nm], {"reveal": [[0, 1, "inOutCubic"], [1, 0]]}, wipe=w)
# zoom
t("zoom_punch", "Zoom punch", "zoom", ["zoom", "punch", "fast"], {"s": lin(1, 2.5, "inExpo"), "alpha": [[0, 1, "linear"], [.7, 1, "inQuad"], [1, 0]], "blur": lin(0, .8, "inQuad")})
t("zoom_away", "Zoom away", "zoom", ["zoom", "out", "shrink"], {"s": lin(1, .2, "inCubic"), "alpha": FADE("inQuad")})
t("zoom_spin", "Zoom spin", "zoom", ["zoom", "spin", "rotate"], {"s": lin(1, 2, "inCubic"), "rot": lin(0, 120, "inCubic"), "alpha": FADE("inQuad"), "blur": lin(0, .7)})
t("spin_away", "Spin away", "zoom", ["spin", "rotate", "away"], {"s": lin(1, 0, "inBack"), "rot": lin(0, -360, "inCubic")})
t("warp_in", "Warp", "zoom", ["warp", "speed", "zoom", "blur"], {"s": lin(1, 3, "inExpo"), "blur": lin(0, 1, "inQuad"), "alpha": [[0, 1, "linear"], [.6, 1, "inQuad"], [1, 0]], "flash": [[0, 0, "linear"], [.8, 0, "outQuad"], [.9, .6, "inQuad"], [1, 0]]})
t("pull_back", "Pull back", "zoom", ["zoom", "pull", "camera"], {"s": lin(1, .6, "inOutCubic"), "ty": lin(0, -1.2, "inCubic", .4, 1)})
t("lens_zoom", "Lens zoom", "zoom", ["lens", "zoom", "focus"], {"s": lin(1, 1.4, "inOutCubic"), "blur": lin(0, 1, "inOutCubic"), "alpha": FADE("inCubic")})
# 3D
t("cube_turn_l", "Cube turn left", "3d", ["cube", "3d", "rotate"], {"ry": lin(0, -90, "inOutCubic"), "tx": lin(0, -.5, "inOutCubic"), "alpha": [[0, 1, "linear"], [.85, 1, "linear"], [1, 0]]})
t("cube_turn_r", "Cube turn right", "3d", ["cube", "3d", "rotate"], {"ry": lin(0, 90, "inOutCubic"), "tx": lin(0, .5, "inOutCubic"), "alpha": [[0, 1, "linear"], [.85, 1, "linear"], [1, 0]]})
t("flip_away", "Flip", "3d", ["flip", "3d", "card"], {"ry": lin(0, 90, "inCubic"), "alpha": [[0, 1, "linear"], [.95, 1, "linear"], [1, 0]]})
t("flip_down", "Flip down", "3d", ["flip", "3d", "vertical"], {"rx": lin(0, -90, "inCubic"), "alpha": [[0, 1, "linear"], [.95, 1, "linear"], [1, 0]]})
t("page_peel", "Page peel", "3d", ["page", "book", "peel"], {"ry": lin(0, -80, "inOutCubic"), "tx": lin(0, -.45, "inOutCubic"), "s": lin(1, .9), "alpha": [[0, 1, "linear"], [.9, 1, "linear"], [1, 0]]})
t("tumble_away", "Tumble away", "3d", ["tumble", "3d", "fall"], {"rx": lin(0, 60, "inCubic"), "ty": lin(0, 1.2, "inCubic"), "rot": lin(0, 15, "inCubic"), "alpha": [[0, 1, "linear"], [.7, 1, "inQuad"], [1, 0]]})  # alpha: ends on B (perspective kept A on screen at p=1)
t("door_open", "Door open", "3d", ["door", "3d", "open"], {"ry": lin(0, -95, "inOutCubic"), "tx": lin(0, -.5, "inOutCubic"), "s": lin(1, .8)})
# glitch & social
t("glitch_slices", "Glitch slices", "glitch", ["glitch", "slices", "digital"], {"slice": [[0, 0, "linear"], [.3, .15, "hold"], [.45, -.2, "hold"], [.6, .3, "hold"], [.8, -.4, "linear"], [1, 0]], "alpha": [[0, 1, "linear"], [.8, 1, "hold"], [1, 0]]}, slices={"n": 12, "axis": "x"})
t("rgb_shift", "RGB shift", "glitch", ["rgb", "split", "chromatic"], {"rgb": lin(0, 1, "inQuad"), "alpha": FADE("inQuad"), "s": lin(1, 1.08)})
t("shutter_slice", "Shutter slices", "glitch", ["shutter", "slices"], {"slice": lin(0, 1, "inCubic"), "alpha": [[0, 1, "linear"], [.7, 1, "inQuad"], [1, 0]]}, slices={"n": 8, "axis": "y"})
t("datamosh", "Data mosh", "glitch", ["datamosh", "glitch", "blur"], {"slice": [[0, 0, "inQuad"], [1, .5]], "blur": lin(0, .6), "rgb": lin(0, .7), "alpha": FADE("inQuad")}, slices={"n": 16, "axis": "x"})
t("flash_cut", "Flash cut", "glitch", ["flash", "cut", "beat"], {"alpha": [[0, 1, "hold"], [.35, 0]], "flash": [[0, 0, "outQuad"], [.3, 1, "inQuad"], [1, 0]]}, flash="#FFFFFF")
t("strobe_cut", "Strobe", "glitch", ["strobe", "party", "flash"], {"alpha": [[0, 1, "hold"], [.2, 0, "hold"], [.4, 1, "hold"], [.6, 0]], "flash": [[0, 0, "hold"], [.2, .8, "hold"], [.3, 0, "hold"], [.6, .8, "outQuad"], [1, 0]]})
t("vhs_roll", "VHS roll", "glitch", ["vhs", "retro", "roll"], {"ty": lin(0, -1, "inCubic"), "rgb": lin(0, .8), "slice": [[0, 0, "linear"], [.5, .1, "linear"], [1, 0]]}, slices={"n": 10, "axis": "x"})
# light
t("light_leak_t", "Light leak", "light", ["light", "leak", "warm", "film"], {"alpha": FADE("inOutSine"), "flash": [[0, 0, "inOutSine"], [.5, .75, "inOutSine"], [1, 0]]}, flash="#FFB060")
t("lens_flare", "Flare", "light", ["flare", "light", "bright"], {"s": lin(1, 1.1), "alpha": FADE("inQuad"), "flash": [[0, 0, "inExpo"], [.5, 1, "outExpo"], [1, 0]]}, flash="#FFF6D8")
t("neon_flash", "Neon flash", "light", ["neon", "flash", "pink"], {"alpha": FADE("inQuad"), "rgb": lin(0, .6), "flash": [[0, 0, "inQuad"], [.45, .8, "outQuad"], [1, 0]]}, flash="#FF3DCB")
t("cyan_glow", "Cyan glow", "light", ["glow", "cyan", "cool"], {"blur": lin(0, .8), "alpha": FADE(), "flash": [[0, 0, "inOutSine"], [.5, .6, "inOutSine"], [1, 0]]}, flash="#3DE0FF")
t("sunburst", "Sunburst", "light", ["sun", "burst", "bright"], {"mask": lin(0, 1, "inCubic"), "flash": [[0, 0, "inQuad"], [.6, .7, "outQuad"], [1, 0]]}, mask={"shape": "star"}, flash="#FFE066")
# kids
t("bubble_pop_t", "Bubble pop", "kids", ["bubble", "pop", "circle", "fun"], {"mask": lin(0, 1, "outBack")}, kids=True, mask={"shape": "circle"})
t("heart_burst", "Heart burst", "kids", ["heart", "love", "burst"], {"mask": lin(0, 1, "outBack"), "flash": [[0, 0, "linear"], [.5, .3, "linear"], [1, 0]]}, kids=True, mask={"shape": "heart"}, flash="#FF7AA8")
t("star_zoom", "Star zoom", "kids", ["star", "zoom", "magic"], {"mask": lin(0, 1, "outCubic"), "rot": lin(0, 30)}, kids=True, mask={"shape": "star"})
t("bouncy_drop", "Bouncy drop", "kids", ["bounce", "drop", "fun"], {"ty": lin(0, 1.2, "inBack")}, kids=True)
t("cartoon_spin", "Cartoon spin", "kids", ["spin", "cartoon", "dizzy"], {"rot": lin(0, 720, "inCubic"), "s": lin(1, 0, "inBack")}, kids=True)
t("rocket_up", "Rocket up", "kids", ["rocket", "up", "space"], {"ty": lin(0, -1.3, "inBack"), "sy": lin(1, 1.4, "inQuad"), "sx": lin(1, .7, "inQuad")}, kids=True, ghosts=3)
t("jelly_wobble", "Jelly wobble", "kids", ["jelly", "wobble", "squish"], {"sx": [[0, 1, "inOutSine"], [.25, 1.2, "inOutSine"], [.5, .8, "inOutSine"], [.75, 1.3, "inQuad"], [1, 0]], "sy": [[0, 1, "inOutSine"], [.25, .8, "inOutSine"], [.5, 1.2, "inOutSine"], [.75, .7, "inQuad"], [1, 0]]}, kids=True)
t("rainbow_wipe", "Rainbow wipe", "kids", ["rainbow", "wipe", "colour"], {"reveal": [[0, 1, "inOutCubic"], [1, 0]], "flash": [[0, 0, "linear"], [.5, .35, "linear"], [1, 0]]}, kids=True, wipe=[1, 0], flash="#A66BFF")

# ---- New Pack (2026-12-13): 29 more transitions, every one a different move (renderer 1, so every app version plays them).
#      tools/trans_render.py renders them for previews and fails when a new one looks like any other.
def tn(*a, **k):
    t(*a, **k); T[-1]["_added"] = "2026-12-13"
GONE = lambda t0=.85: [[0, 1, "linear"], [t0, 1, "inQuad"], [1, 0]]
tn("heart_corner_pop", "Heart Corner Pop", "kids", ["heart", "corner", "love", "pop"], {"mask": lin(0, 1, "inCubic"), "flash": [[0, 0, "linear"], [.4, .25, "linear"], [1, 0]]}, kids=True, mask={"shape": "heart", "cx": 0, "cy": 1}, flash="#FF7AB6")
tn("shooting_star", "Shooting Star", "kids", ["star", "shooting", "wish", "corner"], {"mask": lin(0, 1, "inOutCubic"), "s": lin(1, 1.12), "flash": [[0, 0, "linear"], [.5, .3, "linear"], [1, 0]]}, kids=True, mask={"shape": "star", "cx": 1, "cy": 0}, flash="#FFD54A")
tn("diamond_drop", "Diamond Drop", "mask", ["diamond", "drop", "top", "gem"], {"mask": lin(0, 1, "inCubic"), "ty": lin(0, .08)}, mask={"shape": "diamond", "cx": .5, "cy": 0})
tn("spin_iris", "Spin Iris", "mask", ["iris", "spin", "zoom", "circle"], {"mask": lin(0, 1, "inCubic"), "rot": lin(0, 90, "inCubic"), "s": lin(1, 1.35, "inCubic")}, mask={"shape": "circle"})
tn("barcode_wipe", "Barcode", "glitch", ["barcode", "bars", "stripes", "scan"], {"mask": lin(0, 1, "inOutQuad"), "rgb": lin(0, .5)}, mask={"shape": "bars"}, slices={"n": 28, "axis": "y"})
tn("wide_shutters", "Wide Shutters", "mask", ["shutters", "wide", "window", "blinds"], {"mask": lin(0, 1, "outCubic"), "s": lin(1, 1.06)}, mask={"shape": "blinds"}, slices={"n": 3, "axis": "x"})
tn("drain_away", "Drain Away", "zoom", ["drain", "corner", "shrink", "spin"], {"s": lin(1, 0, "inCubic"), "rot": lin(0, -200, "inCubic"), "tx": lin(0, -.45, "inCubic"), "ty": lin(0, .45, "inCubic")})
tn("trapdoor", "Trapdoor", "3d", ["trapdoor", "fall", "3d", "floor"], {"rx": lin(0, 90, "inCubic"), "ty": lin(0, .5, "inCubic"), "alpha": GONE(.95)})
tn("paper_plane", "Paper Plane", "kids", ["paper plane", "fly", "away", "sky"], {"tx": lin(0, 1.3, "inCubic"), "ty": lin(0, -.9, "inCubic"), "rot": lin(0, -28, "outCubic"), "s": lin(1, .35, "inOutCubic"), "rx": lin(0, 35)}, kids=True)
tn("elastic_snap", "Elastic Snap", "slide", ["elastic", "snap", "anticipation", "spring"], {"tx": [[0, 0, "outQuad"], [.3, .12, "inBack"], [1, -1.1]], "sx": [[0, 1, "outQuad"], [.3, .9, "inQuad"], [.7, 1.2, "linear"], [1, 1.2]]})
tn("tv_switch_off", "TV Switch Off", "glitch", ["tv", "off", "crt", "retro"], {"sy": [[0, 1, "inExpo"], [.55, .02, "linear"], [1, .02]], "sx": [[0, 1, "linear"], [.55, 1, "inCubic"], [.9, 0, "linear"], [1, 0]], "flash": [[0, 0, "linear"], [.5, 0, "outQuad"], [.6, .5, "inQuad"], [1, 0]]}, flash="#FFFFFF")
tn("squeeze_shut", "Squeeze Shut", "3d", ["squeeze", "narrow", "close", "squash"], {"sx": lin(1, 0, "inBack"), "sy": lin(1, 1.25, "inOutSine")})
tn("ball_drop", "Ball Drop", "kids", ["ball", "drop", "bounce", "shrink"], {"s": [[0, 1, "outBack"], [.4, .45, "linear"], [1, .45]], "ty": [[0, 0, "linear"], [.4, 0, "inBack"], [1, 1.2]]}, kids=True)
tn("glitch_zoom", "Glitch Zoom", "glitch", ["glitch", "zoom", "slices", "punch"], {"s": lin(1, 1.6, "inExpo"), "slice": [[0, 0, "hold"], [.25, .1, "hold"], [.5, -.25, "hold"], [.75, .45, "linear"], [1, .6]], "alpha": GONE(.75)}, slices={"n": 9, "axis": "x"})
tn("ghost_spin", "Ghost Spin", "zoom", ["ghost", "spin", "trail", "vanish"], {"rot": lin(0, 180, "inCubic"), "s": lin(1, 0, "inCubic"), "tx": lin(0, .6, "inCubic"), "ghost": lin(0, 1)}, ghosts=5)
tn("purple_portal", "Purple Portal", "light", ["portal", "magic", "purple", "swirl"], {"mask": lin(0, 1, "inQuad"), "rot": lin(0, -160, "inQuad"), "s": lin(1, .7), "flash": [[0, 0, "inQuad"], [.5, .45, "outQuad"], [1, 0]]}, mask={"shape": "circle"}, flash="#9B5CFF")
tn("cloud_lift", "Cloud Lift", "kids", ["cloud", "sky", "lift", "dreamy"], {"ty": lin(0, -1.1, "inOutCubic"), "s": lin(1, .75), "blur": lin(0, .6), "flash": [[0, 0, "inOutSine"], [.5, .45, "inOutSine"], [1, 0]]}, kids=True, flash="#CFEFFF")
tn("starry_dip", "Starry Night Dip", "light", ["night", "dip", "navy", "bedtime"], {"alpha": [[0, 1, "linear"], [.5, 1, "hold"], [.5, 0]], "blur": lin(0, .5, "inQuad", 0, .5), "s": lin(1, .92, "inOutSine", 0, .5), "flash": [[0, 0, "inOutSine"], [.5, 1, "inOutSine"], [1, 0]]}, flash="#101C4A")
tn("corner_push", "Corner Push", "slide", ["corner", "diagonal", "push", "slide"], {"tx": lin(0, -1), "ty": lin(0, -1)})
tn("swipe_card", "Swipe Card", "slide", ["swipe", "card", "tilt", "dating"], {"tx": lin(0, 1.3, "inCubic"), "rot": lin(0, 18, "inCubic"), "ty": lin(0, .12, "inCubic")})
tn("roll_away", "Roll Away", "kids", ["roll", "wheel", "tumble", "fun"], {"tx": lin(0, -1.5, "inBack"), "rot": lin(0, -270, "inBack"), "s": lin(1, .6)}, kids=True)
tn("pinpoint", "Pinpoint", "zoom", ["pinpoint", "dot", "shrink", "flash"], {"s": lin(1, 0, "inExpo"), "flash": [[0, 0, "linear"], [.85, 0, "outQuad"], [.93, .7, "inQuad"], [1, 0]]}, flash="#FFFFFF")
tn("strobe_slices", "Strobe Slices", "glitch", ["strobe", "slices", "vertical", "beat"], {"slice": [[0, 0, "hold"], [.2, .2, "hold"], [.4, -.3, "hold"], [.6, .5, "hold"], [.8, -.7, "linear"], [1, 1]], "alpha": [[0, 1, "hold"], [.8, .6, "linear"], [1, 0]]}, slices={"n": 6, "axis": "y"})
tn("split_shift", "Split Shift", "slide", ["split", "halves", "shift", "editorial"], {"slice": lin(0, 1, "inOutCubic"), "alpha": GONE(.7)}, slices={"n": 2, "axis": "x"})
tn("tilt_fall", "Tilt Fall", "3d", ["tilt", "fall", "forward", "3d"], {"rx": lin(0, -89.5, "inQuad"), "ty": lin(0, -.25, "inQuad"), "s": lin(1, .9), "alpha": [[0, 1, "linear"], [.7, 1, "inQuad"], [1, 0]]})  # alpha: edge-on 89.5 deg still covered 75% on Android
tn("hinge_swing", "Hinge Swing", "3d", ["hinge", "swing", "door", "corner"], {"rot": [[0, 0, "outBack"], [.35, 12, "inCubic"], [1, 75]], "ty": lin(0, 1.3, "inCubic", .35, 1), "tx": lin(0, .3, "inCubic", .35, 1)})
tn("rgb_spin_out", "RGB Spin Out", "glitch", ["rgb", "spin", "chromatic", "party"], {"rgb": lin(0, 1, "inQuad"), "rot": lin(0, 45, "inCubic"), "s": lin(1, 0, "inBack")})
tn("sunset_slide", "Sunset Slide", "light", ["sunset", "warm", "slide", "golden"], {"ty": lin(0, 1, "inOutCubic"), "flash": [[0, 0, "inOutSine"], [.5, .5, "inOutSine"], [1, 0]], "blur": lin(0, .3)}, flash="#FF8A3D")
tn("jelly_squash", "Jelly Squash", "kids", ["jelly", "squash", "boing", "down"], {"sy": [[0, 1, "outQuad"], [.25, .7, "inOutSine"], [.45, 1.25, "inCubic"], [1, 0]], "sx": [[0, 1, "outQuad"], [.25, 1.3, "inOutSine"], [.45, .85, "inCubic"], [1, 1.6]], "ty": lin(0, .5, "inCubic", .45, 1)}, kids=True)

# ---- Transition engine v2 (renderer 2, 2026-12-13): 3D tile grids, pattern / edge masks, invert + spin, and the sweep kx gray pixel channels.
#      Apps with TransCodec.RENDERER < 2 (v0.7.5) skip these entries; renderer-1 transitions are untouched.
T2_SHAPES = {"hexagon", "triangle", "cross", "checker", "dots", "radial", "rings", "bubbles", "zigzag", "wave"}
def trans_renderer(p):
    mk = p.get("mask") or {}
    if p.get("tiles") or mk.get("shape") in T2_SHAPES or mk.get("invert") or mk.get("spin") or any(c in p.get("tracks", {}) for c in ("sweep", "kx", "gray", "pixel")): return 2
    return 1
def t2(id, name, cat, tags, tracks, kids=False, **extra):
    t(id, name, cat, tags, tracks, kids=kids, **extra); T[-1]["_added"] = "2026-12-13"
def TL(cols, rows, order, spread, tracks, alt=None, seed=0):
    d = {"cols": cols, "rows": rows, "order": order, "spread": spread, "tracks": tracks}
    if alt: d["alt"] = alt
    if seed: d["seed"] = seed
    return d
KEEP = {"alpha": [[0, 1]]}
# 3D tile grids
t2("mosaic_flip", "Mosaic Flip", "3d", ["mosaic", "tiles", "flip", "3d"], KEEP, tiles=TL(6, 4, "diag", .6, {"rx": lin(0, 90, "inCubic")}))
t2("domino_drop", "Domino Drop", "3d", ["domino", "fall", "strips", "chain"], KEEP, tiles=TL(7, 1, "lr", .6, {"rx": lin(0, 90, "inQuad"), "ty": lin(0, .25, "inQuad")}))
t2("tile_avalanche", "Tile Avalanche", "kids", ["tiles", "fall", "avalanche", "blocks"], KEEP, kids=True, tiles=TL(6, 4, "random", .7, {"ty": lin(0, 1.4, "inCubic"), "rot": lin(0, 35, "inQuad")}, alt=["rot"], seed=5))
t2("curtain_strips", "Curtain Strips", "slide", ["curtain", "strips", "lift", "theatre"], KEEP, tiles=TL(10, 1, "lr", .55, {"ty": lin(0, -1.1, "inCubic")}))
t2("piano_keys", "Piano Keys", "slide", ["piano", "keys", "music", "strips"], KEEP, tiles=TL(8, 1, "center", .5, {"ty": lin(0, 1.1, "inOutCubic")}, alt=["ty"]))
t2("venetian_flip", "Venetian Flip", "3d", ["venetian", "blinds", "flip", "rows"], KEEP, tiles=TL(1, 8, "center", .6, {"rx": lin(0, 90, "inOutSine"), "s": lin(1, .9)}))
t2("cube_tiles", "Cube Tiles", "3d", ["cube", "tiles", "turn", "columns"], KEEP, tiles=TL(4, 1, "lr", .45, {"ry": lin(0, 90, "inCubic"), "s": lin(1, .85)}))
t2("pinwheel_tiles", "Spinning Tiles", "zoom", ["tiles", "spin", "shrink", "grid"], KEEP, tiles=TL(4, 4, "center", .4, {"s": lin(1, 0, "inBack"), "rot": lin(0, 180, "inCubic")}))
t2("pixel_scatter", "Pixel Scatter", "glitch", ["pixel", "scatter", "dissolve", "blocks"], KEEP, tiles=TL(12, 7, "random", .8, {"s": lin(1, 0, "inCubic")}, seed=11))
t2("origami_tiles", "Origami Tiles", "3d", ["origami", "paper", "fold", "tiles"], KEEP, tiles=TL(3, 3, "diag", .5, {"ry": lin(0, 90, "inOutCubic"), "rot": lin(0, 10)}, alt=["ry", "rot"]))
t2("split_horizon", "Split Horizon", "slide", ["split", "halves", "horizon", "slide"], KEEP, tiles=TL(1, 2, "index", 0, {"tx": lin(0, 1.05, "inOutCubic")}, alt=["tx"]))
t2("card_toss", "Triple Card Toss", "kids", ["cards", "toss", "three", "throw"], KEEP, kids=True, tiles=TL(3, 1, "lr", .5, {"tx": lin(0, 1.3, "inBack"), "rot": lin(0, 25, "inCubic"), "ty": lin(0, -.15)}))
t2("checker_flip", "Checker Flip", "3d", ["checker", "flip", "tiles", "board"], KEEP, tiles=TL(6, 4, "index", .3, {"ry": lin(0, 90, "inOutCubic")}, alt=["ry"]))
# pattern & edge masks
t2("hex_iris", "Hex Iris", "mask", ["hexagon", "iris", "honeycomb", "geometric"], {"mask": lin(0, 1, "inCubic")}, mask={"shape": "hexagon", "spin": 30})
t2("triangle_reveal", "Triangle Reveal", "mask", ["triangle", "reveal", "geometric", "prism"], {"mask": lin(0, 1, "inOutCubic"), "s": lin(1, 1.3, "inQuad"), "rot": lin(0, -30)}, mask={"shape": "triangle", "cx": .5, "cy": .62, "spin": 200})
t2("swiss_cross", "Swiss Cross", "kids", ["cross", "plus", "spin", "first aid"], {"mask": lin(0, 1, "inCubic"), "flash": [[0, 0, "linear"], [.5, .2, "linear"], [1, 0]]}, kids=True, mask={"shape": "cross", "spin": 45}, flash="#FF5A5A")
t2("checkerboard", "Checkerboard", "mask", ["checker", "board", "squares", "chess"], {"mask": lin(0, 1, "linear")}, mask={"shape": "checker", "n": 6})
t2("checker_twist", "Checker Twist", "mask", ["checker", "twist", "spin", "squares"], {"mask": lin(0, 1, "inOutSine")}, mask={"shape": "checker", "n": 3, "spin": 90})
t2("halftone_pop", "Halftone Pop", "glitch", ["halftone", "dots", "comic", "print"], {"mask": lin(0, 1, "linear")}, mask={"shape": "dots", "n": 12}, wipe=[1, 1])
t2("polka_rise", "Polka Dot Rise", "kids", ["polka", "dots", "rise", "fun"], {"mask": lin(0, 1, "inOutSine"), "flash": [[0, 0, "linear"], [.5, .15, "linear"], [1, 0]]}, kids=True, mask={"shape": "dots", "n": 7}, wipe=[0, -1], flash="#FF7AB6")
t2("pinwheel_sweep", "Pinwheel Sweep", "kids", ["pinwheel", "wedges", "spin", "windmill"], {"mask": lin(0, 1, "inOutCubic")}, kids=True, mask={"shape": "radial", "n": 6, "spin": 60})
t2("fan_wipe", "Twin Fan Wipe", "mask", ["fan", "radial", "wedge", "sweep"], {"mask": lin(0, 1, "inOutSine"), "rot": lin(0, -20, "inQuad"), "s": lin(1, 1.12)}, mask={"shape": "radial", "n": 2, "spin": -90})
t2("ripple_rings", "Ripple Rings", "light", ["ripple", "rings", "water", "pond"], {"mask": lin(0, 1, "linear")}, mask={"shape": "rings", "n": 6})
t2("bullseye_close", "Bullseye Close", "mask", ["bullseye", "target", "rings", "close"], {"mask": lin(0, 1, "inOutSine")}, mask={"shape": "rings", "n": 3, "invert": True})
t2("bubble_burst", "Bubble Burst", "kids", ["bubbles", "burst", "pop", "circles"], {"mask": lin(0, 1, "linear")}, kids=True, mask={"shape": "bubbles", "n": 4}, seed=7)
t2("soda_fizz", "Soda Fizz", "light", ["soda", "fizz", "bubbles", "sparkling"], {"mask": lin(0, 1, "linear"), "gray": lin(0, .6)}, mask={"shape": "bubbles", "n": 10}, seed=3)
t2("sawtooth_rip", "Sawtooth Rip", "mask", ["sawtooth", "zigzag", "rip", "torn"], {"mask": lin(0, 1, "inOutCubic"), "tx": lin(0, .25, "inQuad"), "rot": lin(0, 8, "inQuad"), "s": lin(1, .9), "rgb": [[0, 0, "linear"], [.5, .6, "linear"], [1, 0]]}, mask={"shape": "zigzag", "n": 5, "amp": .14}, wipe=[1, 0])
t2("shark_teeth", "Shark Teeth", "kids", ["shark", "teeth", "zigzag", "chomp"], {"mask": lin(0, 1, "inOutQuad"), "ty": lin(0, .3, "inCubic"), "sy": lin(1, .75, "inCubic"), "gray": lin(0, .7), "flash": [[0, 0, "linear"], [.5, .2, "linear"], [1, 0]]}, kids=True, mask={"shape": "zigzag", "n": 6, "amp": .12}, wipe=[0, 1], flash="#2A6FDB")
t2("ocean_wave", "Ocean Wave Wipe", "kids", ["ocean", "wave", "water", "sea"], {"mask": lin(0, 1, "inOutSine"), "ty": lin(0, -.12, "inQuad"), "flash": [[0, 0, "inOutSine"], [.5, .35, "inOutSine"], [1, 0]]}, kids=True, mask={"shape": "wave", "n": 2, "amp": .07}, wipe=[0, -1], flash="#3FC7F0")
t2("silk_wave", "Silk Wave", "light", ["silk", "wave", "gold", "elegant"], {"mask": lin(0, 1, "inOutCubic"), "sweep": lin(0, 1, "linear"), "s": lin(1, 1.12), "flash": [[0, 0, "inOutSine"], [.5, .3, "inOutSine"], [1, 0]]}, mask={"shape": "wave", "n": 4, "amp": .04}, wipe=[-1, 0], sweepColor="#FFD98A", flash="#FFD98A")
t2("cartoon_iris_out", "Cartoon Iris Out", "kids", ["iris", "cartoon", "the end", "circle"], {"mask": lin(0, 1, "outQuad")}, kids=True, mask={"shape": "circle", "cx": .5, "cy": .45, "invert": True})
t2("heart_goodbye", "Heart Goodbye", "kids", ["heart", "goodbye", "love", "close"], {"mask": lin(0, 1, "inOutCubic"), "flash": [[0, 0, "linear"], [.8, .2, "linear"], [1, 0]]}, kids=True, mask={"shape": "heart", "invert": True}, flash="#FF7AB6")
t2("star_spin_close", "Star Spin Close", "mask", ["star", "spin", "close", "magic"], {"mask": lin(0, 1, "outQuad"), "rot": lin(0, -90, "inCubic"), "s": lin(1, 1.25), "flash": [[0, 0, "linear"], [.7, .25, "linear"], [1, 0]]}, mask={"shape": "star", "invert": True, "spin": 180}, flash="#FFD54A")
# new channels
t2("pixel_mosaic_cut", "Pixel Mosaic Cut", "glitch", ["pixel", "mosaic", "8-bit", "retro"], {"pixel": lin(0, 1, "inQuad"), "alpha": [[0, 1, "linear"], [.6, 1, "inQuad"], [1, 0]]})
t2("prism_sweep", "Prism Light Sweep", "light", ["prism", "gleam", "shine", "sweep"], {"sweep": lin(0, 1, "linear"), "s": lin(1, 1.06), "alpha": [[0, 1, "linear"], [.55, 1, "inQuad"], [1, 0]]}, sweepColor="#E9F4FF")
t2("skew_swipe", "Skew Swipe", "slide", ["skew", "italic", "swipe", "fast"], {"kx": lin(0, .8, "inCubic"), "tx": lin(0, -1.3, "inCubic"), "sy": lin(1, 1.15, "inCubic")})
t2("silver_screen", "Silver Screen Fade", "basic", ["black and white", "silent film", "gray", "fade"], {"gray": lin(0, 1, "inOutSine", 0, .5), "blur": lin(0, .3, "inQuad", .4, 1), "alpha": [[0, 1, "linear"], [.45, 1, "inOutSine"], [1, 0]]})
t2("gleam_spin", "Gleam Spin", "zoom", ["gleam", "spin", "shine", "shrink"], {"rot": lin(0, -35, "inCubic"), "s": lin(1, 0, "inBack"), "sweep": lin(0, 1, "linear", 0, .8)}, sweepColor="#FFFFFF")

def entry(p, folder, added, core=False, batch=None):
    body = json.dumps(p, separators=(",", ":"), sort_keys=True).encode()
    e = {"id": p["id"], "name": p["name"], "kind": p["kind"], "category": p["category"], "tags": p["tags"], "kids": p.get("kids", False),
         "renderer": p["renderer"], "file": folder + "/" + p["id"] + ".json", "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "added": added}
    if p.get("targets") and set(p["targets"]) != {"clip", "text", "sticker"}: e["targets"] = p["targets"]
    if p.get("dur"): e["dur"] = p["dur"]
    if p.get("trending"): e["trending"] = True
    return body, e

def main():
    d = os.path.join(OUT, "presets"); td = os.path.join(OUT, "transitions")
    os.makedirs(d, exist_ok=True); os.makedirs(td, exist_ok=True); os.makedirs(BUNDLE, exist_ok=True)
    import fx_render, shutil
    if os.path.exists(fx_render.APP_GLSL):   # the app's shader is the source of truth; keep the copy CI renders with in sync
        os.makedirs(os.path.dirname(fx_render.COPY_GLSL), exist_ok=True); shutil.copyfile(fx_render.APP_GLSL, fx_render.COPY_GLSL)
    lib = load_library()
    import thumbs
    thd = os.path.join(OUT, "thumbs"); bth = os.path.join(BUNDLE, "thumbs"); os.makedirs(thd, exist_ok=True); os.makedirs(bth, exist_ok=True)
    tkeep_ = set(); bkeep = set()
    ids = set(); entries = []; keep = set(); core = []
    for p, is_core, added in lib:
        assert p["id"] not in ids, p["id"]; ids.add(p["id"])
        p = dict(p, renderer=renderer_for(p))
        body, e = entry(p, "presets", added)
        open(os.path.join(d, p["id"] + ".json"), "wb").write(body); keep.add(p["id"] + ".json")
        e["core"] = is_core
        if p["renderer"] >= 4:   # effect: animated thumbnail (sprite sheet) next to the preset
            sb = thumbs.sprite(p); fn = p["id"] + ".webp"
            open(os.path.join(thd, fn), "wb").write(sb); tkeep_.add(fn)
            e["thumb"] = thumbs.meta(sb, "thumbs/" + fn)
            if is_core: open(os.path.join(bth, fn), "wb").write(sb); bkeep.add(fn)
        entries.append(e)
        if is_core: core.append(p)
    for f in os.listdir(d):  # a motion removed from the library disappears from the catalog and the folder
        if f not in keep: os.remove(os.path.join(d, f))
    for folder, kp in ((thd, tkeep_), (bth, bkeep)):
        for f in os.listdir(folder):
            if f not in kp and not f.startswith("_"): os.remove(os.path.join(folder, f))   # "_" files are app-owned (e.g. _sample.webp)
    tentries = []; tkeep = set()
    for p in T:
        assert p["id"] not in ids, p["id"]; ids.add(p["id"])
        added = p.pop("_added"); p["renderer"] = trans_renderer(p)
        body, e = entry(p, "transitions", added)
        open(os.path.join(td, p["id"] + ".json"), "wb").write(body); tkeep.add(p["id"] + ".json")
        tentries.append(e)
    for f in os.listdir(td):
        if f not in tkeep: os.remove(os.path.join(td, f))
    aliases = json.load(open(os.path.join(HERE, "aliases.json")))
    mids = {e["id"] for e in entries}
    for a, b in aliases.items(): assert a not in mids and b in mids, (a, b)
    old = {}
    try: old = json.load(open(os.path.join(OUT, "catalog.json")))
    except Exception: pass
    # video effects of the Effects track (vfx/): motions/vfx/<id>.json + app-bundle/vfx.json (tools/vfx.py)
    import vfx
    ctr = os.path.join(fx_render.APP, "app", "build", "vfx-src", "_contract.json")   # written by the app's FxShaderTest
    if os.path.exists(ctr): shutil.copyfile(ctr, vfx.CONTRACT)
    ventries, vcats = vfx.publish(os.path.join(OUT, "vfx"), os.path.join(BUNDLE, "vfx.json"), os.path.join(HERE, "..", "vfx", "revs.lock.json"), datetime.date.today().isoformat())
    import vfx_thumbs   # moving thumbnails (sprite sheets drawn with the app's own program): motions/vfx-thumbs + app-bundle/vfx-thumbs (core)
    vfx_thumbs.build(vfx.library(), os.path.join(OUT, "vfx-thumbs"), os.path.join(BUNDLE, "vfx-thumbs"))
    for e in ventries:
        th = os.path.join(OUT, "vfx-thumbs", e["id"] + ".webp")
        if os.path.exists(th):
            import thumbs as _t; tb = open(th, "rb").read(); e["thumb"] = dict(_t.meta(tb, "vfx-thumbs/" + e["id"] + ".webp"), **vfx.THUMB)
    version = old.get("version", 0) + (1 if [e["sha256"] for e in old.get("motions", []) + old.get("transitions", [])] + [e["sha256"] + str(e.get("thumb", {}).get("sha256")) + str(e.get("cost")) for e in old.get("videoEffects", [])]
                                         != [e["sha256"] for e in entries + tentries] + [e["sha256"] + str(e.get("thumb", {}).get("sha256")) + str(e.get("cost")) for e in ventries] else 0)
    cats = ALL_CATS
    cat = {"schema": 1, "version": max(version, 1), "updated": datetime.date.today().isoformat(), "minRenderer": 1, "categories": cats, "chips": CHIPS,
           "thumbSpec": {"frames": thumbs.FRAMES, "cols": thumbs.COLS, "fps": thumbs.FPS, "size": thumbs.SIZE}, "motions": entries,
           "aliases": dict(sorted(aliases.items())),   # retired id -> the motion that replaces it (saved projects keep working)
           "transitionCategories": ["basic", "slide", "mask", "zoom", "3d", "glitch", "light", "kids"], "transitions": tentries,
           # Effects track (old apps ignore these keys; each entry carries the effects renderer it needs, apps skip newer ones)
           "videoEffectCategories": vcats, "videoEffects": ventries}
    json.dump(cat, open(os.path.join(OUT, "catalog.json"), "w"), indent=1)
    # the offline set bundled inside the app: the core motions + the alias table
    core.sort(key=lambda p: (p.get("renderer", 1) >= 4, ["in", "out", "combo"].index(p["kind"]), ALL_CATS.index(p["category"]), p["id"]))
    json.dump({"presets": core, "aliases": dict(sorted(aliases.items()))}, open(os.path.join(BUNDLE, "builtin.json"), "w"), separators=(",", ":"), sort_keys=True)
    n_in = sum(1 for e in entries if e["kind"] == "in"); n_out = sum(1 for e in entries if e["kind"] == "out"); n_co = len(entries) - n_in - n_out
    n_fx = sum(1 for e in entries if e["renderer"] >= 4)
    print(len(ventries), "video effects;", len(entries), "motions (", n_in, "In,", n_out, "Out,", n_co, "Combo;", n_fx, "effects ),", len(core), "bundled,", len(tentries), "transitions, catalog version", cat["version"])

if __name__ == "__main__": main()

#!/usr/bin/env python3
"""Generates motions/presets/*.json and motions/catalog.json. All motions here are original.
Add a motion: add a line in the right section below (or drop a hand-written JSON into motions/presets/),
then run  python3 tools/generate.py && python3 tools/validate.py  and push."""
import json, os, hashlib, datetime, glob

OUT = os.path.join(os.path.dirname(__file__), '..', 'motions')
P = []
def m(id, name, kind, cat, tags, tracks=None, waves=None, kids=False, wipe=None, anchor=None, blur=False, targets=None, added=None):
    d = {"format": 1, "id": id, "name": name, "kind": kind, "category": cat, "tags": tags, "renderer": 1, "tracks": tracks or {}}
    if waves: d["waves"] = waves
    if kids: d["kids"] = True
    if wipe: d["wipe"] = wipe
    if anchor: d["anchor"] = anchor
    if blur: d["motionBlur"] = True
    if targets: d["targets"] = targets
    if anchor or "rgb" in d["tracks"] or any(w.get("shape") == "noise" or w["ch"] == "rgb" for w in (waves or [])): d["renderer"] = 2
    d["_added"] = added or "2026-11-04"
    P.append(d)
def k(*pairs, e="outCubic"):  # k((0,a),(1,b)) -> keyframes with ease on every segment
    return [[t, v, e] if i < len(pairs) - 1 else [t, v] for i, (t, v) in enumerate(pairs)]
def kk(*trip):  # explicit [t, v, ease]
    return [list(x) for x in trip]
def w(ch, amp, freq, shape="sin", env="none", phase=0): return {"ch": ch, "amp": amp, "freq": freq, "phase": phase, "shape": shape, "env": env}
A = lambda e="outCubic", f=.5: k((0, 0), (f, 1), e=e)  # alpha in

D = {"l": (1, 0), "r": (-1, 0), "u": (0, 1), "d": (0, -1)}
DN = {"l": "left", "r": "right", "u": "up", "d": "down"}

# ---------------- cinematic (In) ----------------
for d, (x, y) in D.items():
    m(f"glide_{d}", f"Glide {DN[d]}", "in", "cinematic", ["glide", "slide", "smooth", DN[d]],
      {"tx": k((0, .35 * x), (1, 0), e="outQuint"), "ty": k((0, .35 * y), (1, 0), e="outQuint"), "alpha": A()})
    m(f"whip_{d}", f"Whip pan {DN[d]}", "in", "cinematic", ["whip", "pan", "fast", "transition", DN[d]],
      {"tx": k((0, 1.1 * x), (1, 0), e="outExpo"), "ty": k((0, 1.1 * y), (1, 0), e="outExpo"), "blur": k((0, 1), (.6, 0), e="outCubic")}, blur=True)
m("parallax_push", "Parallax push", "in", "cinematic", ["parallax", "push", "depth", "zoom"], {"s": k((0, 1.3), (1, 1), e="outQuint"), "ty": k((0, .08), (1, 0)), "blur": k((0, .6), (.7, 0)), "alpha": A()})
m("dolly_zoom", "Dolly zoom", "in", "cinematic", ["dolly", "vertigo", "zoom", "3d"], {"s": k((0, 1.5), (1, 1), e="inOutCubic"), "rx": k((0, 8), (1, 0), e="inOutCubic")})
m("light_leak", "Light leak flash", "in", "cinematic", ["flash", "light", "leak", "glow"], {"alpha": kk((0, 0, "outQuad"), (.12, 1, "inQuad"), (.25, .55, "outCubic"), (1, 1)), "s": k((0, 1.06), (1, 1))})
m("cine_rise", "Cinematic rise", "in", "cinematic", ["rise", "up", "title", "epic"], {"ty": k((0, .15), (1, 0), e="outQuint"), "s": k((0, 1.08), (1, 1), e="outQuint"), "alpha": A()})
m("lens_focus", "Lens focus", "in", "cinematic", ["focus", "blur", "lens", "rack"], {"blur": k((0, 1), (1, 0), e="outCubic"), "s": k((0, 1.1), (1, 1))})
m("crane_down", "Crane down", "in", "cinematic", ["crane", "camera", "down", "tilt"], {"ty": k((0, -.25), (1, 0), e="inOutCubic"), "rx": k((0, -14), (1, 0), e="inOutCubic"), "alpha": A()})
m("crane_up", "Crane up", "in", "cinematic", ["crane", "camera", "up", "tilt"], {"ty": k((0, .25), (1, 0), e="inOutCubic"), "rx": k((0, 14), (1, 0), e="inOutCubic"), "alpha": A()})
m("fade_black", "Fade from black", "in", "cinematic", ["fade", "black", "dip"], {"alpha": k((0, 0), (1, 1), e="inOutSine")})
m("epic_reveal", "Epic reveal", "in", "cinematic", ["reveal", "epic", "trailer", "zoom"], {"s": k((0, 1.6), (1, 1), e="outExpo"), "blur": k((0, .8), (.5, 0)), "alpha": A("outQuad", .3)}, blur=True)
m("letterbox_open", "Letterbox open", "in", "cinematic", ["wipe", "reveal", "cinema"], {"reveal": k((0, 0), (1, 1), e="inOutCubic"), "s": k((0, 1.05), (1, 1))}, wipe=[0, 1])
m("orbit_in", "Orbit in", "in", "cinematic", ["orbit", "3d", "rotate"], {"ry": k((0, -40), (1, 0), e="outQuint"), "tx": k((0, .3), (1, 0), e="outQuint"), "alpha": A()})
m("slow_reveal_l", "Slow reveal left", "in", "cinematic", ["wipe", "reveal", "slow"], {"reveal": k((0, 0), (1, 1), e="inOutSine")}, wipe=[-1, 0])
m("slow_reveal_r", "Slow reveal right", "in", "cinematic", ["wipe", "reveal", "slow"], {"reveal": k((0, 0), (1, 1), e="inOutSine")}, wipe=[1, 0])
m("film_drop", "Film drop", "in", "cinematic", ["drop", "film", "vintage"], {"ty": kk((0, -.08, "outCubic"), (.5, .01, "inOutSine"), (1, 0)), "alpha": kk((0, 0, "hold"), (.1, .7, "hold"), (.18, .3, "hold"), (.26, 1, "linear"), (1, 1))})

# ---------------- social (In) ----------------
m("snap_zoom", "Snap zoom", "in", "social", ["snap", "zoom", "punch", "fast", "tiktok"], {"s": k((0, 2), (1, 1), e="outExpo")}, blur=True)
m("snap_zoom_out", "Snap zoom out", "in", "social", ["snap", "zoom", "fast"], {"s": k((0, .4), (1, 1), e="outExpo"), "alpha": A("outQuad", .2)})
m("glitch_in", "Glitch", "in", "social", ["glitch", "rgb", "digital", "error"], {"rgb": kk((0, 1, "hold"), (.2, .3, "hold"), (.35, .9, "hold"), (.55, .2, "outCubic"), (1, 0)), "alpha": A("hold", .1)},
  waves=[w("tx", .04, 9, "noise", "fadeOut", 3), w("ty", .015, 7, "noise", "fadeOut", 9)])
m("rgb_split_in", "RGB split", "in", "social", ["rgb", "split", "chromatic", "glitch"], {"rgb": k((0, 1), (1, 0), e="outCubic"), "s": k((0, 1.1), (1, 1))})
m("beat_bounce", "Beat bounce", "in", "social", ["beat", "bounce", "music", "pop"], {"s": kk((0, .6, "outQuad"), (.35, 1.15, "inOutQuad"), (.6, .95, "inOutQuad"), (.8, 1.03, "inOutQuad"), (1, 1)), "alpha": A("outQuad", .2)})
m("punch_in", "Punch in", "in", "social", ["punch", "zoom", "impact"], {"s": kk((0, 1.25, "outExpo"), (.4, .97, "outCubic"), (1, 1))})
m("swipe_up", "Swipe up", "in", "social", ["swipe", "up", "story"], {"ty": k((0, 1), (1, 0), e="outExpo"), "s": k((0, .9), (1, 1), e="outExpo")}, blur=True)
m("swipe_down", "Swipe down", "in", "social", ["swipe", "down", "story"], {"ty": k((0, -1), (1, 0), e="outExpo"), "s": k((0, .9), (1, 1), e="outExpo")}, blur=True)
m("flash_pop", "Flash pop", "in", "social", ["flash", "pop", "beat"], {"alpha": kk((0, 0, "hold"), (.08, 1, "hold"), (.16, .2, "outCubic"), (1, 1)), "s": k((0, 1.2), (1, 1), e="outExpo")})
m("shake_in2", "Impact shake", "in", "social", ["shake", "impact", "hit"], {"s": k((0, 1.15), (.5, 1), e="outCubic")}, waves=[w("tx", .05, 8, "sin", "fadeOut"), w("rot", 3, 6, "sin", "fadeOut", .25)])
m("zoom_twist", "Zoom twist", "in", "social", ["zoom", "twist", "rotate", "spin"], {"s": k((0, 1.8), (1, 1), e="outExpo"), "rot": k((0, -30), (1, 0), e="outExpo")})
m("stretch_in", "Stretch", "in", "social", ["stretch", "squash", "elastic"], {"sx": kk((0, 2.2, "outBack"), (1, 1)), "sy": kk((0, .3, "outBack"), (1, 1)), "alpha": A("outQuad", .2)})
m("vhs_in", "VHS", "in", "social", ["vhs", "retro", "glitch", "rgb"], {"rgb": k((0, .8), (1, 0)), "alpha": kk((0, 0, "hold"), (.1, .6, "hold"), (.2, .2, "hold"), (.3, 1, "linear"), (1, 1))}, waves=[w("ty", .02, 12, "noise", "fadeOut", 5)])
m("strobe_in", "Strobe", "in", "social", ["strobe", "flash", "party"], {"alpha": kk((0, 0, "hold"), (.1, 1, "hold"), (.2, 0, "hold"), (.3, 1, "hold"), (.4, 0, "hold"), (.5, 1, "linear"), (1, 1))})
m("spin_snap", "Spin snap", "in", "social", ["spin", "snap", "rotate"], {"rot": k((0, 180), (1, 0), e="outExpo"), "s": k((0, .3), (1, 1), e="outExpo")}, blur=True)
m("slide_blur_l", "Speed slide left", "in", "social", ["slide", "speed", "blur"], {"tx": k((0, .6), (1, 0), e="outExpo"), "blur": k((0, 1), (.5, 0))}, blur=True)
m("slide_blur_r", "Speed slide right", "in", "social", ["slide", "speed", "blur"], {"tx": k((0, -.6), (1, 0), e="outExpo"), "blur": k((0, 1), (.5, 0))}, blur=True)
m("drop_hit", "Drop hit", "in", "social", ["drop", "hit", "bass"], {"ty": k((0, -.4), (1, 0), e="outBounce"), "s": kk((0, 1, "linear"), (.35, 1, "outQuad"), (.45, 1.08, "outCubic"), (1, 1))})
m("zoom_glitch", "Zoom glitch", "in", "social", ["zoom", "glitch", "rgb"], {"s": k((0, 1.5), (1, 1), e="outExpo"), "rgb": k((0, 1), (.6, 0))}, waves=[w("tx", .03, 10, "noise", "fadeOut", 1)])

# ---------------- elegant (In) ----------------
m("soft_rise", "Soft rise", "in", "elegant", ["soft", "rise", "gentle", "wedding"], {"ty": k((0, .06), (1, 0), e="inOutSine"), "alpha": k((0, 0), (1, 1), e="inOutSine")})
m("blur_dissolve", "Blur dissolve", "in", "elegant", ["blur", "dissolve", "dreamy"], {"blur": k((0, 1), (1, 0), e="inOutSine"), "alpha": k((0, 0), (.7, 1), e="inOutSine")})
m("luxury_zoom", "Luxury slow zoom", "in", "elegant", ["luxury", "zoom", "slow", "premium"], {"s": k((0, 1.15), (1, 1), e="inOutSine"), "alpha": k((0, 0), (.6, 1), e="inOutSine")})
m("silk_l", "Silk left", "in", "elegant", ["silk", "slide", "smooth"], {"tx": k((0, .12), (1, 0), e="inOutSine"), "alpha": k((0, 0), (1, 1), e="inOutSine")})
m("silk_r", "Silk right", "in", "elegant", ["silk", "slide", "smooth"], {"tx": k((0, -.12), (1, 0), e="inOutSine"), "alpha": k((0, 0), (1, 1), e="inOutSine")})
m("petal", "Petal", "in", "elegant", ["petal", "float", "romantic"], {"rot": k((0, 8), (1, 0), e="inOutSine"), "ty": k((0, .08), (1, 0), e="inOutSine"), "alpha": A("inOutSine", .8)})
m("drift_in", "Drift", "in", "elegant", ["drift", "float", "calm"], {"tx": k((0, .05), (1, 0), e="outCubic"), "ty": k((0, -.05), (1, 0), e="outCubic"), "s": k((0, 1.05), (1, 1)), "alpha": A()})
m("haze", "Haze", "in", "elegant", ["haze", "fog", "dreamy", "blur"], {"blur": k((0, .7), (1, 0), e="outCubic"), "s": k((0, .95), (1, 1)), "alpha": A("inOutSine", .9)})
m("bloom", "Bloom", "in", "elegant", ["bloom", "grow", "flower"], {"s": k((0, .85), (1, 1), e="outBack"), "alpha": A("outCubic", .5), "blur": k((0, .4), (.6, 0))})
m("curtain", "Curtain", "in", "elegant", ["curtain", "wipe", "reveal"], {"reveal": k((0, 0), (1, 1), e="inOutCubic"), "ty": k((0, .03), (1, 0))}, wipe=[0, -1])
m("veil", "Veil", "in", "elegant", ["veil", "fade", "wedding"], {"alpha": k((0, 0), (1, 1), e="inOutSine"), "blur": k((0, .5), (1, 0), e="inOutSine"), "s": k((0, 1.03), (1, 1))})
m("grace_tilt", "Grace tilt", "in", "elegant", ["tilt", "3d", "gentle"], {"rx": k((0, 20), (1, 0), e="inOutSine"), "alpha": A("inOutSine", .7)})
m("glow_fade", "Glow fade", "in", "elegant", ["glow", "fade", "light"], {"alpha": kk((0, 0, "outCubic"), (.4, .8, "inOutSine"), (1, 1)), "blur": k((0, .6), (.8, 0)), "s": k((0, 1.04), (1, 1))})
m("pearl_pop", "Pearl pop", "in", "elegant", ["pop", "soft", "scale"], {"s": k((0, .9), (1, 1), e="outBack"), "alpha": A("outCubic", .4)})

# ---------------- 3D (In) ----------------
for d, (x, y) in D.items():
    if x: m(f"cube_{d}", f"Cube {DN[d]}", "in", "3d", ["cube", "3d", "rotate", DN[d]], {"ry": k((0, -80 * x), (1, 0), e="outCubic"), "s": kk((0, .85, "outCubic"), (1, 1))}, anchor=[-.5 * x, 0])
    else: m(f"cube_{d}", f"Cube {DN[d]}", "in", "3d", ["cube", "3d", "rotate", DN[d]], {"rx": k((0, 80 * y), (1, 0), e="outCubic"), "s": kk((0, .85, "outCubic"), (1, 1))}, anchor=[0, .5 * y])
m("card_swing", "Card swing", "in", "3d", ["card", "swing", "hinge"], {"rx": k((0, -85), (1, 0), e="outElastic")}, anchor=[0, -.5])
m("card_swing_side", "Card swing side", "in", "3d", ["card", "swing", "hinge"], {"ry": k((0, 85), (1, 0), e="outElastic")}, anchor=[-.5, 0])
m("page_turn", "Page turn", "in", "3d", ["page", "book", "turn", "flip"], {"ry": k((0, -100), (1, 0), e="inOutCubic"), "alpha": kk((0, 0, "hold"), (.05, 1, "linear"), (1, 1))}, anchor=[-.5, 0])
m("page_turn_r", "Page turn back", "in", "3d", ["page", "book", "turn", "flip"], {"ry": k((0, 100), (1, 0), e="inOutCubic"), "alpha": kk((0, 0, "hold"), (.05, 1, "linear"), (1, 1))}, anchor=[.5, 0])
m("flip_y3d", "Vertical flip", "in", "3d", ["flip", "3d", "vertical"], {"rx": k((0, 90), (1, 0), e="outBack")})
m("tumble", "Tumble", "in", "3d", ["tumble", "3d", "roll"], {"rx": k((0, 60), (1, 0), e="outCubic"), "ry": k((0, -45), (1, 0), e="outCubic"), "rot": k((0, 20), (1, 0)), "alpha": A()})
m("swivel", "Swivel", "in", "3d", ["swivel", "3d", "turn"], {"ry": k((0, -60), (1, 0), e="outBack"), "tx": k((0, -.15), (1, 0))})
m("fold_down", "Fold down", "in", "3d", ["fold", "3d", "paper"], {"rx": k((0, -90), (1, 0), e="outBounce")}, anchor=[0, -.5])
m("fold_up", "Fold up", "in", "3d", ["fold", "3d", "paper"], {"rx": k((0, 90), (1, 0), e="outBounce")}, anchor=[0, .5])
m("portal", "Portal", "in", "3d", ["portal", "3d", "zoom", "spin"], {"s": k((0, .1), (1, 1), e="outQuint"), "ry": k((0, 70), (1, 0), e="outQuint"), "rot": k((0, -90), (1, 0), e="outQuint")})
m("deck_deal", "Deal card", "in", "3d", ["card", "deal", "slide", "3d"], {"tx": k((0, .8), (1, 0), e="outQuint"), "rot": k((0, 25), (1, 0), e="outQuint"), "rx": k((0, 30), (1, 0), e="outQuint")})
m("billboard", "Billboard", "in", "3d", ["billboard", "rotate", "3d", "sign"], {"ry": kk((0, 180, "outCubic"), (1, 0)), "alpha": kk((0, 0, "hold"), (.5, 1, "linear"), (1, 1))})
m("door_slam", "Door slam", "in", "3d", ["door", "3d", "hinge", "slam"], {"ry": k((0, -100), (1, 0), e="outBounce")}, anchor=[-.5, 0])

# ---------------- kids (In) ----------------
m("boing_boing", "Boing boing", "in", "kids", ["boing", "bounce", "spring", "fun"], {"ty": k((0, -.7), (1, 0), e="outBounce"), "sy": kk((0, 1.3, "linear"), (.35, 1.3, "outElastic"), (1, 1)), "sx": kk((0, .8, "linear"), (.35, .8, "outElastic"), (1, 1))}, kids=True)
m("sneeze", "Sneeze", "in", "kids", ["sneeze", "funny", "shake"], {"s": kk((0, .9, "inQuad"), (.4, 1.1, "outExpo"), (.55, .95, "outCubic"), (1, 1))}, waves=[w("tx", .03, 6, "sin", "fadeOut")], kids=True)
m("hop_in", "Hop", "in", "kids", ["hop", "jump", "bunny"], {"tx": k((0, .6), (1, 0), e="linear")}, waves=[w("ty", -.12, 3, "abs", "fadeOut")], kids=True)
m("rocket_launch", "Rocket launch", "in", "kids", ["rocket", "space", "launch"], {"ty": k((0, 1.3), (1, 0), e="outBack"), "sy": k((0, 1.6), (1, 1), e="outBack"), "sx": k((0, .6), (1, 1), e="outBack")}, waves=[w("tx", .01, 15, "sin", "fadeOut")], kids=True, blur=True)
m("gumball", "Gumball", "in", "kids", ["gum", "bubble", "pop"], {"s": k((0, 0), (1, 1), e="outElastic")}, kids=True)
m("silly_spin", "Silly spin", "in", "kids", ["spin", "silly", "dizzy"], {"rot": k((0, 540), (1, 0), e="outBack"), "s": k((0, .2), (1, 1), e="outBack")}, kids=True)
m("wiggle_worm", "Wiggle worm", "in", "kids", ["wiggle", "worm", "funny"], {"tx": k((0, -.5), (1, 0))}, waves=[w("rot", 15, 4, "sin", "fadeOut"), w("sy", .15, 4, "sin", "fadeOut", .25)], kids=True)
m("trampoline", "Trampoline", "in", "kids", ["trampoline", "jump", "bounce"], {"ty": kk((0, .6, "outQuad"), (.3, -.3, "inQuad"), (.6, 0, "outQuad"), (.75, -.08, "inQuad"), (.9, 0, "linear"), (1, 0)), "sy": kk((0, 1, "linear"), (.58, 1, "outQuad"), (.62, .8, "outElastic"), (1, 1))}, kids=True)
m("magic_poof", "Magic poof", "in", "kids", ["magic", "poof", "sparkle", "appear"], {"s": kk((0, 0, "outBack"), (.5, 1.2, "inOutQuad"), (1, 1)), "blur": k((0, 1), (.4, 0)), "rot": k((0, -45), (1, 0), e="outBack")}, kids=True)
m("frog_jump", "Frog jump", "in", "kids", ["frog", "jump", "animal"], {"tx": k((0, -.8), (1, 0), e="outCubic"), "ty": kk((0, .3, "outQuad"), (.5, -.25, "inQuad"), (1, 0)), "rot": k((0, -20), (1, 0))}, kids=True)
m("jack_box", "Jack in the box", "in", "kids", ["surprise", "box", "spring", "pop"], {"ty": k((0, .6), (1, 0), e="outElastic"), "sy": k((0, .2), (1, 1), e="outElastic")}, kids=True, anchor=[0, .5])
m("cartoon_squash", "Cartoon squash", "in", "kids", ["squash", "stretch", "cartoon"], {"ty": kk((0, -1, "inQuad"), (.45, 0, "linear"), (1, 0)), "sy": kk((0, 1.3, "linear"), (.45, 1.3, "linear"), (.5, .65, "outElastic"), (1, 1)), "sx": kk((0, .8, "linear"), (.45, .8, "linear"), (.5, 1.3, "outElastic"), (1, 1))}, kids=True)
m("balloon_float", "Balloon float", "in", "kids", ["balloon", "float", "party"], {"ty": k((0, 1), (1, 0), e="outCubic")}, waves=[w("rot", 8, 2, "sin", "fadeOut"), w("tx", .03, 2, "sin", "fadeOut", .25)], kids=True)
m("teleport", "Teleport", "in", "kids", ["teleport", "zap", "space"], {"sx": kk((0, .05, "outExpo"), (.6, 1.1, "outCubic"), (1, 1)), "sy": kk((0, 3, "outExpo"), (.6, .9, "outCubic"), (1, 1)), "rgb": k((0, 1), (.6, 0))}, kids=True)
m("snowball", "Snowball", "in", "kids", ["snow", "roll", "winter"], {"tx": k((0, 1), (1, 0), e="outCubic"), "rot": k((0, 360), (1, 0), e="outCubic"), "s": k((0, .3), (1, 1), e="outCubic")}, kids=True)
m("puppy_peek", "Puppy peek", "in", "kids", ["peek", "hide", "cute"], {"ty": kk((0, .7, "outBack"), (.4, .25, "linear"), (.6, .25, "outBack"), (1, 0)), "rot": kk((0, 0, "linear"), (.4, 0, "inOutSine"), (.5, 10, "inOutSine"), (.6, 0, "linear"), (1, 0))}, kids=True)
m("unicorn_dash", "Unicorn dash", "in", "kids", ["unicorn", "dash", "rainbow", "magic"], {"tx": k((0, 1.2), (1, 0), e="outBack"), "rgb": k((0, .7), (.7, 0))}, waves=[w("ty", -.05, 4, "abs", "fadeOut")], kids=True)
m("dino_stomp", "Dino stomp", "in", "kids", ["dinosaur", "stomp", "shake"], {"ty": k((0, -.8), (.5, 0), e="inQuad")}, waves=[w("ty", .03, 8, "sin", "fadeOut"), w("rot", 2, 7, "sin", "fadeOut")], kids=True)

# ---------------- camera / loop (Combo) ----------------
L = "combo"
m("handheld", "Handheld", L, "camera", ["handheld", "camera", "shake", "real"], {"s": [[0, 1.06]]}, waves=[w("tx", .012, 3, "noise", "none", 1), w("ty", .01, 2.5, "noise", "none", 7), w("rot", .8, 2, "noise", "none", 4)])
m("handheld_walk", "Walking cam", L, "camera", ["walk", "handheld", "vlog", "camera"], {"s": [[0, 1.08]]}, waves=[w("ty", .015, 6, "abs"), w("tx", .01, 3, "sin"), w("rot", 1, 3, "noise", "none", 2)])
m("earthquake", "Earthquake", L, "camera", ["earthquake", "shake", "strong"], {"s": [[0, 1.1]]}, waves=[w("tx", .03, 14, "noise", "none", 2), w("ty", .03, 12, "noise", "none", 5), w("rot", 2, 9, "noise", "none", 8)])
m("gentle_shake", "Gentle shake", L, "camera", ["shake", "subtle"], {"s": [[0, 1.04]]}, waves=[w("tx", .006, 8, "noise", "none", 3), w("ty", .006, 7, "noise", "none", 6)])
m("zoom_punch_loop", "Zoom punch", L, "camera", ["zoom", "punch", "beat"], {}, waves=[w("s", .12, 4, "pulse")])
m("beat_pulse_100", "Beat pulse 100", L, "camera", ["beat", "pulse", "music", "bpm"], {}, waves=[w("s", .06, 6, "pulse")])
m("beat_pulse_120", "Beat pulse 120", L, "camera", ["beat", "pulse", "music", "bpm"], {}, waves=[w("s", .06, 8, "pulse")])
m("beat_pulse_140", "Beat pulse 140", L, "camera", ["beat", "pulse", "music", "bpm"], {}, waves=[w("s", .06, 10, "pulse")])
m("bass_drop", "Bass drop", L, "camera", ["bass", "beat", "shake", "rgb"], {}, waves=[w("s", .08, 6, "pulse"), w("rgb", .6, 6, "pulse"), w("tx", .01, 6, "pulse", "none", .05)])
m("drone_orbit", "Drone orbit", L, "camera", ["drone", "orbit", "3d"], {"s": [[0, 1.1]]}, waves=[w("ry", 10, 1, "sin"), w("tx", .03, 1, "sin", "none", .25)])
m("dolly_creep", "Dolly creep", L, "camera", ["dolly", "push", "slow", "zoom"], {"s": k((0, 1), (1, 1.15), e="linear")})
m("dolly_pull", "Dolly pull", L, "camera", ["dolly", "pull", "slow", "zoom"], {"s": k((0, 1.15), (1, 1), e="linear")})
m("glitch_loop", "Glitch loop", L, "social", ["glitch", "rgb", "loop"], {"s": [[0, 1.03]]}, waves=[w("rgb", .7, 5, "pulse"), w("tx", .015, 5, "noise", "none", 11)])
m("neon_flicker", "Neon flicker", L, "social", ["neon", "flicker", "light"], {"alpha": [[0, .85]]}, waves=[w("alpha", .15, 7, "square")])
m("vibe_sway", "Vibe sway", L, "social", ["sway", "vibe", "music"], {}, waves=[w("rot", 3, 2, "sin"), w("s", .03, 4, "cos01")])
m("orbit_loop", "Orbit", L, "loop", ["orbit", "circle", "loop"], {"s": [[0, 1.08]]}, waves=[w("tx", .025, 1, "sin"), w("ty", .025, 1, "sin", "none", .25)])
m("pendulum", "Pendulum", L, "loop", ["pendulum", "swing", "clock"], {}, waves=[w("rot", 10, 2, "sin")], anchor=[0, -.5])
m("float_3d", "Float 3D", L, "loop", ["float", "3d", "dreamy"], {"s": [[0, 1.06]]}, waves=[w("rx", 6, 1, "sin"), w("ry", 6, 1, "sin", "none", .25), w("ty", .015, 1, "sin")])
m("breathe_glow", "Breathe glow", L, "elegant", ["breathe", "glow", "calm"], {}, waves=[w("s", .03, 2, "cos01"), w("blur", .15, 2, "cos01")])
m("tilt_shift_loop", "Rocking chair", L, "loop", ["rock", "tilt", "slow"], {"s": [[0, 1.05]]}, waves=[w("rot", 2.5, 1.5, "sin")], anchor=[0, .5])
m("jiggle", "Jiggle", L, "kids", ["jiggle", "jelly", "funny"], {}, waves=[w("sx", .05, 6, "sin"), w("sy", -.05, 6, "sin")], kids=True)
m("hiccup", "Hiccup", L, "kids", ["hiccup", "jump", "funny"], {}, waves=[w("ty", -.05, 3, "pulse"), w("s", .05, 3, "pulse")], kids=True)
m("happy_dance", "Happy dance", L, "kids", ["dance", "happy", "party"], {}, waves=[w("rot", 10, 4, "sin"), w("ty", -.04, 8, "abs")], kids=True)
m("tick_tock", "Tick tock", L, "kids", ["clock", "tick", "swing"], {}, waves=[w("rot", 8, 4, "square")], kids=True, anchor=[0, .5])
m("bubble_float", "Bubble float", L, "kids", ["bubble", "float", "underwater"], {"s": [[0, 1.05]]}, waves=[w("ty", .02, 1.5, "sin"), w("sx", .03, 3, "sin"), w("sy", -.03, 3, "sin")], kids=True)

# ---------------- Ken Burns (photos) ----------------
KB = [("kb_zoom_in", "Zoom in", 1, 1.2, 0, 0, 0, 0), ("kb_zoom_out", "Zoom out", 1.2, 1, 0, 0, 0, 0),
      ("kb_pan_l", "Pan left", 1.15, 1.15, .05, -.05, 0, 0), ("kb_pan_r", "Pan right", 1.15, 1.15, -.05, .05, 0, 0),
      ("kb_pan_u", "Pan up", 1.15, 1.15, 0, 0, .05, -.05), ("kb_pan_d", "Pan down", 1.15, 1.15, 0, 0, -.05, .05),
      ("kb_tl", "Into top-left", 1, 1.2, 0, .06, 0, .06), ("kb_tr", "Into top-right", 1, 1.2, 0, -.06, 0, .06),
      ("kb_bl", "Into bottom-left", 1, 1.2, 0, .06, 0, -.06), ("kb_br", "Into bottom-right", 1, 1.2, 0, -.06, 0, -.06),
      ("kb_drift_out", "Drift out", 1.25, 1.05, -.04, .03, .03, -.02), ("kb_reveal", "Slow reveal", 1.3, 1.0, 0, 0, .05, 0)]
for id, name, s0, s1, x0, x1, y0, y1 in KB:
    t = {"s": k((0, s0), (1, s1), e="inOutSine")}
    if x0 or x1: t["tx"] = k((0, x0), (1, x1), e="inOutSine")
    if y0 or y1: t["ty"] = k((0, y0), (1, y1), e="inOutSine")
    m(id, "Ken Burns " + name.lower(), L, "kenburns", ["ken burns", "photo", "pan", "zoom", "slideshow"], t)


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
t("tumble_away", "Tumble away", "3d", ["tumble", "3d", "fall"], {"rx": lin(0, 60, "inCubic"), "ty": lin(0, 1.2, "inCubic"), "rot": lin(0, 15, "inCubic")})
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

def main():
    d = os.path.join(OUT, "presets"); os.makedirs(d, exist_ok=True)
    ids = set(); entries = []
    hand = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(d, "*.json"))} - {p["id"] for p in P}
    for p in P:
        assert p["id"] not in ids, p["id"]; ids.add(p["id"])
        added = p.pop("_added")
        body = json.dumps(p, separators=(",", ":"), sort_keys=True).encode()
        open(os.path.join(d, p["id"] + ".json"), "wb").write(body)
        entries.append({"id": p["id"], "name": p["name"], "kind": p["kind"], "category": p["category"], "tags": p["tags"], "kids": p.get("kids", False),
                        "renderer": p["renderer"], "file": "presets/" + p["id"] + ".json", "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "added": added})
    for h in sorted(hand):  # hand-written presets dropped into the folder
        body = open(os.path.join(d, h + ".json"), "rb").read(); p = json.loads(body)
        entries.append({"id": p["id"], "name": p["name"], "kind": p["kind"], "category": p.get("category", "basic"), "tags": p.get("tags", []), "kids": p.get("kids", False),
                        "renderer": p.get("renderer", 1), "file": "presets/" + h + ".json", "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "added": p.get("added", "2026-11-04")})
    td = os.path.join(OUT, "transitions"); os.makedirs(td, exist_ok=True)
    tentries = []
    for p in T:
        assert p["id"] not in ids, p["id"]; ids.add(p["id"])
        added = p.pop("_added")
        body = json.dumps(p, separators=(",", ":"), sort_keys=True).encode()
        open(os.path.join(td, p["id"] + ".json"), "wb").write(body)
        tentries.append({"id": p["id"], "name": p["name"], "kind": "transition", "category": p["category"], "tags": p["tags"], "kids": p.get("kids", False),
                         "renderer": p["renderer"], "file": "transitions/" + p["id"] + ".json", "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "added": added})
    old = {}
    try: old = json.load(open(os.path.join(OUT, "catalog.json")))
    except Exception: pass
    version = old.get("version", 0) + (1 if [e["sha256"] for e in old.get("motions", []) + old.get("transitions", [])] != [e["sha256"] for e in entries + tentries] else 0)
    cats = ["cinematic", "social", "elegant", "3d", "camera", "loop", "kenburns", "kids"]
    cat = {"schema": 1, "version": max(version, 1), "updated": datetime.date.today().isoformat(), "minRenderer": 1, "categories": cats, "motions": entries,
           "transitionCategories": ["basic", "slide", "mask", "zoom", "3d", "glitch", "light", "kids"], "transitions": tentries}
    json.dump(cat, open(os.path.join(OUT, "catalog.json"), "w"), indent=1)
    print(len(entries), "motions,", len(tentries), "transitions, catalog version", cat["version"])

if __name__ == "__main__": main()

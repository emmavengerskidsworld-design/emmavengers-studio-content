"""Batch 001 - new and redesigned core motions (bundled in the app as the offline set AND published in the catalog).
Design rules: every animation is clearly different from every other (tools/validate.py enforces it), the move is big enough to read on a phone,
In = hidden -> rest, pre-eased; Combo loops use whole cycles per clip (freq) so they tile cleanly."""
from dsl import *
CORE = True
ADDED = "2026-12-06"
CAT = "fade zoom slide spin 3d reveal bounce glitch kids"   # categories used by In

# ---- fade & blur ----
m("sink", "Sink", "in", "fade", ["sink", "down", "drop", "soft"], {"ty": k((0, -.28), (1, 0), e="outCubic"), "alpha": A("outCubic", .55)}, keywords=["fall", "lower"])
# ---- zoom & pop ----
m("slam", "Slam", "in", "zoom", ["slam", "smash", "impact", "hit", "heavy"],
  {"s": kk((0, 2.6, "inCubic"), (.55, .92, "outCubic"), (1, 1)), "alpha": k((0, 0), (.3, 1), e="outQuad")},
  waves=[w("tx", .018, 14, "noise", "fadeOut", 2), w("ty", .014, 11, "noise", "fadeOut", 7)], blur=True, keywords=["crash", "punch"])
m("zoom_twist", "Zoom twist", "in", "spin", ["zoom", "twist", "spiral", "rotate", "spin"], {"s": k((0, 2.2), (1, 1), e="outExpo"), "rot": k((0, -110), (1, 0), e="outExpo"), "alpha": A("outQuad", .15)}, keywords=["whirl", "swirl", "vortex"])
# ---- slide ----
m("skid_l", "Skid in", "in", "slide", ["skid", "slide", "lean", "drift", "left"], {"tx": k((0, 1.05), (1, 0), e="outBack"), "rot": k((0, 11), (1, 0), e="outBack")}, keywords=["car", "overshoot"])
m("skid_r", "Skid in right", "in", "slide", ["skid", "slide", "lean", "drift", "right"], {"tx": k((0, -1.05), (1, 0), e="outBack"), "rot": k((0, -11), (1, 0), e="outBack")}, keywords=["car", "overshoot"])
# ---- spin ----
m("hang", "Hang swing", "in", "spin", ["hang", "swing", "pendulum", "pivot", "top"], {"rot": k((0, -75), (1, 0), e="outElastic"), "ty": k((0, -.15), (1, 0), e="outCubic"), "alpha": A("outQuad", .2)}, anchor=[0, -.5], keywords=["sign", "dangle"])
# ---- 3D ----
# ---- reveal shapes ----
m("iris", "Iris open", "in", "reveal", ["iris", "circle", "reveal", "open", "round"], {"reveal": k((0, 0), (1, 1), e="inOutCubic"), "s": k((0, 1.08), (1, 1), e="outCubic")}, shape="circle", keywords=["circle wipe", "porthole"])
m("diamond_open", "Diamond open", "in", "reveal", ["diamond", "reveal", "open", "shape"], {"reveal": k((0, 0), (1, 1), e="inOutCubic")}, shape="diamond", keywords=["rhombus", "wipe"])
m("barn_doors", "Barn doors", "in", "reveal", ["barn", "doors", "split", "open", "center"], {"reveal": k((0, 0), (1, 1), e="inOutCubic")}, shape="splitx", keywords=["curtains", "split screen", "theatre"])
m("shutter", "Shutter", "in", "reveal", ["shutter", "split", "open", "horizontal", "cinema"], {"reveal": k((0, 0), (1, 1), e="inOutCubic"), "sy": k((0, 1.1), (1, 1))}, shape="splity", keywords=["blinds", "letterbox"])
# ---- glow & flash (renderer 3) ----
m("flash_in", "Flash", "in", "glitch", ["flash", "white", "camera", "photo", "pop"], {"glow": k((0, 1), (1, 0), e="outExpo"), "s": k((0, 1.05), (1, 1), e="outExpo")}, keywords=["flashbulb", "paparazzi", "bright"])
m("glow_in", "Glow in", "in", "fade", ["glow", "bloom", "light", "dreamy", "soft"], {"glow": k((0, .9), (1, 0), e="inOutSine"), "alpha": k((0, 0), (.7, 1), e="inOutSine"), "blur": k((0, .5), (.8, 0), e="outCubic")}, keywords=["shine", "radiant", "angelic"])
m("neon_on", "Neon on", "in", "glitch", ["neon", "flicker", "light", "sign", "on"],
  {"alpha": kk((0, 0, "hold"), (.12, .8, "hold"), (.2, .1, "hold"), (.3, .9, "hold"), (.38, .2, "hold"), (.5, 1, "linear"), (1, 1)),
   "glow": kk((0, 0, "hold"), (.12, .5, "hold"), (.2, 0, "hold"), (.3, .45, "hold"), (.38, 0, "hold"), (.5, .3, "outCubic"), (1, 0))}, keywords=["flicker", "lamp", "bulb"])
m("rgb_split_in", "RGB split", "in", "glitch", ["rgb", "split", "chromatic", "glitch", "color"],
  {"rgb": kk((0, 1, "hold"), (.35, .85, "outCubic"), (1, 0)), "alpha": A("outQuad", .12)}, waves=[w("tx", .035, 9, "noise", "fadeOut", 4)], keywords=["aberration", "anaglyph", "3d glasses"])
# ---- shake ----
m("rattle", "Rattle in", "in", "bounce", ["rattle", "shake", "shiver", "vibrate", "hit"], {"s": k((0, 1.22), (.6, 1), e="outCubic"), "alpha": A("outQuad", .15)},
  waves=[w("tx", .11, 6, "sin", "fadeOut"), w("rot", 5, 5, "sin", "fadeOut", .25)], keywords=["earthquake", "tremble", "jitter"])
# ---- squash & stretch ----
m("elastic_x", "Elastic stretch", "in", "bounce", ["elastic", "stretch", "squeeze", "wide", "horizontal"], {"sx": k((0, .05), (1, 1), e="outElastic"), "alpha": A("outQuad", .1)}, keywords=["rubber", "spring"])
m("grow_up", "Grow up", "in", "bounce", ["grow", "up", "plant", "rise", "baseline"], {"sy": k((0, .02), (1, 1), e="outBack"), "alpha": A("outQuad", .2)}, anchor=[0, .5], keywords=["sprout", "stand"])

# ================= COMBO / LOOPS =================
# Whole-clip loops: freq = cycles over the clip. Amplitudes are big enough to read on a phone screen.
CL = "combo"
m("pulse", "Pulse", CL, "loop", ["pulse", "beat", "zoom", "throb"], {}, waves=[w("s", .10, 4, "cos01")], keywords=["music", "rhythm"])
m("heartbeat", "Heartbeat", CL, "loop", ["heartbeat", "thump", "love", "lub dub"], {}, waves=[w("s", .13, 3, "pulse"), w("s", .08, 3, "pulse", "none", -.24)], keywords=["heart", "romantic", "double beat"])
m("zoom_cycle", "Zoom cycle", CL, "loop", ["zoom", "cycle", "push", "repeat", "saw"], {}, waves=[w("s", .22, 2, "saw")], keywords=["endless", "tunnel", "approach"])
m("float", "Float", CL, "loop", ["float", "hover", "levitate", "up", "down"], {"s": [[0, 1.08]]}, waves=[w("ty", .045, 2, "sin")], keywords=["drift", "bob", "balloon"])
m("hop_loop", "Hop", CL, "loop", ["hop", "bounce", "jump", "bunny"], {"s": [[0, 1.0]]}, waves=[w("ty", .08, 4, "abs"), w("sy", -.05, 4, "abs", "none", .0)], keywords=["bouncy", "skip"], kids=True)
m("sway", "Sway", CL, "loop", ["sway", "side", "left right", "drift"], {"s": [[0, 1.14]]}, waves=[w("tx", .07, 2, "sin"), w("rot", 3, 2, "sin", "none", .25)], keywords=["wave", "ocean", "boat"])
m("rock", "Rock", CL, "loop", ["rock", "tilt", "rotate", "metronome"], {"s": [[0, 1.12]]}, waves=[w("rot", 7, 2.5, "sin")], keywords=["see-saw", "cradle", "wiggle"])
m("pendulum", "Pendulum", CL, "loop", ["pendulum", "swing", "hang", "pivot"], {"s": [[0, 1.0]]}, waves=[w("rot", 14, 1.5, "sin")], anchor=[0, -.5], keywords=["clock", "hypnotic", "swing"])
m("jelly_loop", "Jelly wobble", CL, "loop", ["jelly", "wobble", "squish", "gelatin"], {}, waves=[w("sx", .09, 3, "sin"), w("sy", -.09, 3, "sin")], keywords=["squash", "stretch", "rubber"], kids=True)
m("orbit_sway", "Orbit sway", CL, "loop", ["orbit", "3d", "turn", "left right"], {"s": [[0, 1.06]]}, waves=[w("ry", 22, 1.5, "sin"), w("tx", .03, 1.5, "sin", "none", .25)], keywords=["rotate", "carousel", "perspective"])
m("nod_3d", "Nod", CL, "loop", ["nod", "tilt", "3d", "up down", "head"], {"s": [[0, 1.06]]}, waves=[w("rx", 16, 2, "sin")], keywords=["yes", "forward back", "perspective"])
m("flip_loop", "Coin flip", CL, "loop", ["flip", "coin", "turn", "3d", "spin"], {"ry": [[0, -180]]}, waves=[w("ry", 360, 2, "saw", "none", .5)], keywords=["rotate", "card", "revolve"])
m("spin_loop", "Spin", CL, "loop", ["spin", "rotate", "turn", "wheel"], {"rot": k((0, 0), (1, 360), e="linear"), "s": [[0, 1.4]]}, keywords=["roll", "merry go round", "roulette"], kids=True)
m("handheld", "Handheld drift", CL, "loop", ["handheld", "camera", "drift", "documentary", "steady"], {"s": [[0, 1.08]]}, waves=[w("tx", .024, 1, "sin"), w("ty", .02, 2, "sin", "none", .25), w("rot", 1.3, 1, "sin", "none", .5)], keywords=["vlog", "realistic", "slow"])
m("shake_loop", "Shake", CL, "loop", ["shake", "jitter", "rattle", "vibrate"], {"s": [[0, 1.14]]}, waves=[w("tx", .05, 16, "noise", "none", 2), w("ty", .05, 13, "noise", "none", 6), w("rot", 2.2, 15, "noise", "none", 11)], keywords=["tremble", "shiver", "nervous"])
m("quake", "Earthquake", CL, "loop", ["earthquake", "quake", "rumble", "heavy", "impact"], {"s": [[0, 1.18]]}, waves=[w("tx", .06, 9, "noise", "none", 3), w("ty", .07, 7, "noise", "none", 8), w("rot", 3.5, 8, "noise", "none", 12)], keywords=["explosion", "tremor", "disaster"], blur=True)
m("glitch_loop", "Glitch", CL, "loop", ["glitch", "rgb", "digital", "error", "cyber"], {}, waves=[w("rgb", .9, 4, "pulse"), w("tx", .09, 4, "pulse", "none", 0), w("ty", .03, 5, "noise")], keywords=["hack", "vhs", "matrix"])
m("flash_loop", "Flash beat", CL, "loop", ["flash", "strobe", "light", "party", "club"], {}, waves=[w("glow", .75, 4, "pulse"), w("s", .05, 4, "pulse")], keywords=["disco", "lights", "camera flash"])
m("neon_flicker", "Neon flicker", CL, "loop", ["neon", "flicker", "light", "bulb"], {}, waves=[w("alpha", -.55, 7, "noise", "none", 4), w("glow", .45, 7, "noise", "none", 4)], keywords=["lamp", "sign", "broken"])
m("glow_breathe", "Glow breathe", CL, "loop", ["glow", "shine", "bright", "dreamy"], {}, waves=[w("glow", .38, 1.5, "cos01"), w("blur", .14, 1.5, "cos01"), w("s", .03, 1.5, "cos01")], keywords=["radiant", "soft light", "angel"])
m("focus_breathe", "Focus breathe", CL, "loop", ["focus", "blur", "lens", "rack"], {}, waves=[w("blur", .7, 2, "cos01")], keywords=["defocus", "camera", "depth"])
m("chroma_pulse", "Chroma pulse", CL, "loop", ["chroma", "rgb", "split", "color", "pulse"], {"s": [[0, 1.03]]}, waves=[w("rgb", .85, 3, "cos01")], keywords=["aberration", "psychedelic", "trippy"])
m("dance", "Dance", CL, "loop", ["dance", "groove", "party", "step"], {"s": [[0, 1.1]]}, waves=[w("rot", 5, 2, "square"), w("ty", .035, 4, "abs"), w("tx", .03, 2, "sin")], keywords=["groove", "disco", "move"], kids=True)
m("tick_tock", "Tick tock", CL, "loop", ["tick", "tock", "clock", "step", "metronome"], {"s": [[0, 1.1]]}, waves=[w("rot", 6, 4, "square")], keywords=["stepping", "robot", "ticking"], kids=True)
m("hiccup", "Hiccup", CL, "loop", ["hiccup", "jolt", "jump", "funny"], {}, waves=[w("ty", -.1, 5, "pulse"), w("sy", .1, 5, "pulse")], keywords=["startle", "jerk"], kids=True)

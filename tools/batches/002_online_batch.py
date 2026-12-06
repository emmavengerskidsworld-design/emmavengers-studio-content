"""Batch 002 - online-only. These are NOT bundled in the app: they appear in the Animations panel (and in search) once the app has
refreshed the catalog, and download on first use. This is the template for every future batch:
copy this file to tools/batches/NNN_name.py, change ADDED, add m(...) lines, then  python3 tools/generate.py && python3 tools/validate.py ."""
from dsl import *
CORE = False            # False = online only. True = also bundled into the next app build as an offline motion.
ADDED = "2026-12-06"

m("clock_open", "Clock open", "in", "reveal", ["clock", "radial", "sweep", "reveal", "open"], {"reveal": k((0, 0), (1, 1), e="inOutCubic")}, shape="clock", keywords=["radar", "pie", "timer", "round wipe"])
m("corner_wipe", "Diagonal wipe", "in", "reveal", ["diagonal", "wipe", "reveal", "corner", "slash"], {"reveal": k((0, 0), (1, 1), e="inOutCubic")}, wipe=[.7071, .7071], keywords=["angle", "corner wipe"])
m("speed_stretch", "Speed stretch", "in", "slide", ["stretch", "speed", "slide", "fast", "streak"], {"tx": k((0, 1.1), (1, 0), e="outExpo"), "sx": k((0, 2.2), (.6, 1), e="outCubic"), "alpha": A("outQuad", .15)}, keywords=["zip", "dash", "cartoon speed"])
m("pop_flash", "Pop flash", "in", "zoom", ["pop", "flash", "glow", "burst", "bright"], {"s": kk((0, .4, "outBack"), (.5, 1.12, "inOutQuad"), (1, 1)), "glow": k((0, .9), (.8, 0), e="outCubic"), "alpha": A("outQuad", .1)}, keywords=["sparkle", "camera flash", "shine"])
m("gyro_tilt", "Gyro tilt", "combo", "loop", ["gyro", "tilt", "3d", "hover", "orbit"], {"s": [[0, 1.08]]}, waves=[w("rx", 11, 2, "sin"), w("ry", 13, 2, "sin", "none", .25)], keywords=["hologram", "floating card", "parallax"])
m("seasick", "Seasick", "combo", "loop", ["seasick", "dizzy", "wave", "boat", "drift"], {"s": [[0, 1.1]]}, waves=[w("rot", 5, 1, "sin"), w("s", .06, 2, "cos01"), w("ty", .03, 1, "sin", "none", .25)], keywords=["ocean", "sway", "wobble", "drunk"])

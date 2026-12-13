"""Batch 003 - EFFECT animations (renderer 4). Each one is a small layered scene described as data: 3D perspective, the picture
split into panels / strips / shards with staggered motion, clones and echoes, distortions, light, glitch, masks and frames,
page curl, and procedural particles / overlays. All original designs and names; drawn by the app's own shader (fx.glsl).
CORE = True: bundled in the app (offline) AND published in the catalog. Thumbnails: tools/thumbs.py (sprite sheets)."""
from dsl import *
CORE = True
ADDED = "2026-12-06"
GOLD = "#FFD54A"; PINK = "#FF7AB6"; SKY = "#7FD3FF"; WARM = "#FFB45C"
FADE_IN = lambda t=.25, e="outQuad": k((0, 0), (t, 1), e=e)
SWEEP = lambda a=0, b=.85: kk((0, -1, "hold"), (a, -.35, "linear"), (b, 1.35, "hold"), (1, -1))

# ====================================== LIGHT ======================================
fx("sunrise_rays", "Sunrise Rays", "in", "light", ["sunrise", "rays", "light", "dawn", "glow"],
   {"glow": kk((0, 1, "linear"), (.25, .85, "outCubic"), (1, 0)), "bloom": k((0, 1.2), (1, 0), e="inOutSine"), "s": k((0, 1.12), (1, 1), e="outCubic"),
    "flare": kk((0, 1.6, "linear"), (.35, 1.2, "inOutSine"), (1, 0)), "alpha": FADE_IN(.2)},
   overlay=[O("rays", path=[[.5, -.05], [.5, -.02]], color="#FFE9A8")], dur=1300, trending=True, keywords=["heaven", "holy", "shine", "god rays"])
fx("lens_sweep", "Lens Sweep", "in", "light", ["lens", "flare", "sweep", "shine", "light"],
   {"tx": k((0, .06), (1, 0), e="outCubic"), "s": k((0, 1.06), (1, 1), e="outCubic"), "alpha": FADE_IN(.18),
    "flare": kk((0, 0, "outQuad"), (.25, 1.3, "inOutSine"), (.85, .6, "inQuad"), (1, 0)), "sweep": SWEEP(.1, .9)},
   overlay=[O("flare", path=[[-.1, .15], [1.1, .7]], color="#FFF1CC")], dur=1200, keywords=["anamorphic", "cinematic", "sun"])
fx("spotlight", "Spotlight", "in", "light", ["spotlight", "stage", "circle", "light", "reveal"],
   {"mask": kk((0, 0, "outBack"), (.45, .32, "inOutCubic"), (.62, .32, "inCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.6, 1, "inQuad"), (1, 0)),
    "vignette": kk((0, 1, "linear"), (.6, 1, "inQuad"), (1, 0)), "glow": kk((0, .5, "outCubic"), (.4, 0, "linear"), (1, 0))},
   mask=dict(shape="circle", color="#FFF6D0", width=.025), overlay=[O("vignette")], dur=1300, keywords=["theatre", "show", "focus", "iris"])
fx("flash_bang", "Flash Bang", "in", "light", ["flash", "bang", "impact", "white", "punch"],
   {"glow": kk((0, 1, "hold"), (.08, 1, "outExpo"), (.7, 0, "linear"), (1, 0)), "s": kk((0, 1.35, "outExpo"), (.35, .96, "outBack"), (1, 1)),
    "zoomblur": k((0, .9), (.5, 0), e="outCubic")},
   waves=[w("tx", .02, 18, "noise", "fadeOut", 1), w("ty", .02, 15, "noise", "fadeOut", 4)],
   particles=[P("sparkle", 26, "burst", t=[0, .7], life=1, speed=.55, size=[.04, .1], colors=["#FFFFFF", "#FFF2B0"], seed=3)], dur=900, trending=True,
   keywords=["boom", "camera flash", "explosion", "hit"])
fx("light_leak_out", "Light Leak Out", "out", "light", ["light", "leak", "warm", "film", "burn"],
   {"leak": kk((0, 0, "inQuad"), (.7, 1.6, "linear"), (1, 2)), "glow": kk((0, 0, "inCubic"), (.55, .25, "inQuad"), (1, 1)),
    "bloom": k((0, 0), (1, 1.2), e="inQuad"), "s": k((0, 1), (1, 1.1), e="inQuad"), "tint": k((0, 0), (1, .6), e="inQuad")},
   overlay=[O("leak", path=[[1.0, 0.0], [.6, .4]], color="#FF9B4A")], tintColor="#FFC27A", dur=1200, keywords=["film burn", "vintage", "sunlight"])
fx("neon_pulse", "Neon Pulse", "combo", "light", ["neon", "pulse", "club", "glow", "party"],
   {"tint": [[0, .45]], "bloom": [[0, .5]], "s": [[0, 1.04]], "scan": [[0, .25]]},
   waves=[w("bloom", .6, 6, "pulse"), w("s", .05, 6, "pulse"), w("rgb", .5, 6, "pulse"), w("tint", .3, 3, "sin")],
   tintColor="#FF4FD8", dur=0, keywords=["synthwave", "retro", "magenta", "beat"])
fx("golden_hour", "Golden Hour", "combo", "light", ["golden", "warm", "sun", "sweep", "dreamy"],
   {"s": k((0, 1.02), (1, 1.12), e="inOutSine"), "tint": [[0, .3]], "leak": [[0, .45]], "bloom": [[0, .15]],
    "sweep": kk((0, -.35, "inOutSine"), (.5, 1.35, "hold"), (.5, -.35, "inOutSine"), (1, 1.35))},
   waves=[w("leak", .25, 2, "sin")], overlay=[O("leak", path=[[0, 0], [.3, .1]], color="#FFB35C")], tintColor="#FFC46B", sweepColor="#FFF0C0",
   keywords=["sunset", "warm", "glow", "summer"])

# ====================================== GLITCH ======================================
fx("pixel_storm", "Pixel Storm", "in", "glitch", ["glitch", "pixel", "digital", "storm", "rgb"],
   {"glitch": kk((0, 1, "linear"), (.55, .5, "outCubic"), (1, 0)), "rgb": k((0, 1), (.8, 0), e="outCubic"), "scan": k((0, .8), (1, 0), e="linear"),
    "alpha": kk((0, 0, "hold"), (.06, .9, "hold"), (.12, .2, "hold"), (.2, 1, "linear"), (1, 1)), "s": k((0, 1.08), (1, 1), e="outCubic")},
   waves=[w("tx", .03, 20, "noise", "fadeOut", 2)], seed=4, dur=1000, trending=True, keywords=["error", "hack", "cyber", "matrix"])
fx("signal_lost", "Signal Lost", "out", "glitch", ["tv", "off", "signal", "retro", "glitch"],
   {"glitch": kk((0, 0, "inQuad"), (.45, .8, "linear"), (1, .8)), "scan": k((0, 0), (.4, .7)), "gray": k((0, 0), (.5, 1)),
    "sy": kk((0, 1, "linear"), (.5, 1, "inExpo"), (.78, .012, "linear"), (1, .012)), "sx": kk((0, 1, "linear"), (.78, 1, "inCubic"), (1, 0)),
    "glow": kk((0, 0, "linear"), (.55, 0, "inQuad"), (.78, 1, "linear"), (1, 1))},
   seed=9, dur=1100, keywords=["television", "switch off", "crt", "old tv"])
fx("laser_cut", "Laser Cut", "in", "glitch", ["laser", "cut", "slice", "strips", "sharp"],
   {"glow": kk((0, .6, "linear"), (.6, .3, "outQuad"), (1, 0)), "sweep": SWEEP(.45, .95)},
   split=dict(type="grid", cols=1, rows=7), stagger=dict(order="tb", spread=.55),
   piece=dict(tracks={"tx": k((0, 1.15), (1, 0), e="outExpo"), "alpha": FADE_IN(.15)}, alt=["tx"]), sweepColor="#FF4D6D", dur=1100,
   keywords=["blade", "sword", "slash", "lines"])
fx("data_stream", "Data Stream", "combo", "glitch", ["data", "glitch", "digital", "stream", "cyber"],
   {"scan": [[0, .3]], "tint": [[0, .25]]},
   waves=[w("glitch", 1, 6, "pulse"), w("rgb", 1, 6, "pulse", phase=.02), w("tx", .05, 6, "pulse"), w("s", .06, 6, "pulse")], tintColor="#5CFFB0", seed=2,
   keywords=["hacker", "computer", "code", "error"])
fx("vhs_rewind", "VHS Rewind", "in", "glitch", ["vhs", "tape", "rewind", "retro", "wave"],
   {"wave": k((0, 1.4), (1, 0), e="outCubic"), "scan": k((0, .9), (1, 0), e="inQuad"), "rgb": k((0, .9), (1, 0), e="outCubic"),
    "gray": k((0, 1), (.8, 0), e="inOutSine"), "ty": kk((0, -.6, "outCubic"), (.35, .15, "outBack"), (1, 0)), "alpha": FADE_IN(.15)},
   dur=1200, keywords=["video tape", "80s", "90s", "analog"])

# ====================================== MASK ======================================
fx("heart_window", "Heart Window", "in", "mask", ["heart", "love", "window", "frame", "reveal"],
   {"mask": kk((0, 0, "outBack"), (.5, .42, "inOutCubic"), (.65, .42, "inCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.65, 1, "inQuad"), (1, 0)),
    "s": k((0, 1.1), (1, 1), e="outCubic")},
   mask=dict(shape="heart", color=PINK, width=.04), kids=True, dur=1300, trending=True, keywords=["valentine", "romance", "wedding", "cute"])
fx("star_window", "Star Window", "in", "mask", ["star", "window", "reveal", "magic", "frame"],
   {"mask": kk((0, 0, "outBack"), (.5, .38, "inOutCubic"), (.62, .38, "inCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.62, 1, "inQuad"), (1, 0))},
   mask=dict(shape="star", color=GOLD, width=.035),
   particles=[P("sparkle", 18, "burst", t=[.05, .75], life=1, speed=.45, size=[.04, .08], colors=["#FFE680", "#FFFFFF"], seed=8)], dur=1300,
   keywords=["superstar", "shine", "award", "celebrity"])
fx("gem_frame", "Gem Frame", "in", "mask", ["diamond", "gem", "frame", "luxury", "reveal"],
   {"mask": kk((0, 0, "outQuint"), (.55, .5, "linear"), (.7, .5, "inOutCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.7, 1, "inQuad"), (1, 0)),
    "sweep": SWEEP(.15, .7), "rot": k((0, -12), (.7, 0), e="outCubic")},
   mask=dict(shape="diamond", color="#E8F4FF", width=.03), sweepColor="#FFFFFF", dur=1300, keywords=["jewel", "rhombus", "elegant", "crystal"])
fx("velvet_curtains", "Velvet Curtains", "in", "mask", ["curtain", "theatre", "stage", "open", "show"],
   {"curtain": kk((0, 1, "linear"), (.12, 1, "inOutCubic"), (1, 0)), "s": k((0, 1.12), (1, 1), e="outCubic"), "vignette": k((0, .6), (1, 0))},
   overlay=[O("curtain", color="#B3122E"), O("vignette")], dur=1500, trending=True, keywords=["red curtain", "premiere", "opening", "drama"])
fx("pop_away", "Pop Away", "out", "particles", ["pop", "burst", "poof", "vanish", "sparkle"],
   {"sx": kk((0, 1, "inOutSine"), (.36, 1.14, "outBack"), (.52, .9, "inQuad"), (.62, 1.08, "linear"), (1, 1)),
    "sy": kk((0, 1, "inOutSine"), (.36, .84, "outBack"), (.52, 1.12, "inQuad"), (.62, 1.04, "linear"), (1, 1)),
    "s": kk((0, 1, "linear"), (.52, 1, "outQuad"), (.6, 1.12, "inBack"), (.68, 0, "linear"), (1, 0)),
    "glow": kk((0, 0, "linear"), (.5, 0, "inQuad"), (.62, .95, "linear"), (1, .95)),
    "alpha": kk((0, 1, "linear"), (.64, 1, "linear"), (.68, 0))},
   particles=[P("star", 22, "burst", t=[.63, 1], life=.85, speed=.62, spin=260, size=[.035, .075], colors=["#FFD54A", "#FF7AB6", "#7FD3FF", "#FFFFFF"], seed=33),
              P("confetti", 26, "burst", t=[.63, 1], life=.9, speed=.5, gravity=.35, spin=500, size=[.014, .028], colors=["#FF5C8A", "#FFD54A", "#4FA3FF", "#7CE38B"], seed=35),
              P("sparkle", 14, "burst", t=[.63, .95], life=.7, speed=.3, size=[.04, .08], colors=["#FFFFFF", "#FFF2B0"], seed=36),
              P("dot", 18, "burst", t=[.63, .95], life=.6, speed=.75, size=[.015, .03], colors=["#FFFFFF", "#FFE680"], seed=34)],
   dur=1000, keywords=["poof", "magic trick", "disappear", "bubble pop"])
fx("paper_rip", "Paper Rip", "in", "mask", ["rip", "tear", "paper", "torn", "zigzag"],
   {"glow": k((0, .2), (.5, 0))}, split=dict(type="zag", teeth=9, amp=.06),
   piece=dict(tracks={"tx": kk((0, 1.1, "outCubic"), (.75, -.015, "outBack"), (1, 0)), "rot": k((0, 9), (1, 0), e="outCubic")}, alt=["tx", "rot"]),
   particles=[P("confetti", 18, "burst", t=[.6, 1], life=1, speed=.25, gravity=.25, size=[.015, .03], colors=["#FFFFFF", "#EDE6D6"], seed=5)], dur=1000,
   keywords=["shred", "split", "crack", "jagged"])
fx("blinds_open", "Blinds Open", "in", "mask", ["blinds", "slats", "window", "open", "3d"],
   {"alpha": FADE_IN(.1)}, split=dict(type="grid", cols=8, rows=1), stagger=dict(order="lr", spread=.5),
   piece=dict(tracks={"ry": k((0, 90), (1, 0), e="outCubic")}), dur=1100, keywords=["venetian", "shutters", "stripes", "louvre"])
fx("petal_bloom", "Petal Bloom", "in", "mask", ["bloom", "flower", "pie", "petals", "open"],
   {"rot": k((0, -40), (1, 0), e="outCubic")}, split=dict(type="pie", n=8), stagger=dict(order="angle", spread=.6),
   piece=dict(tracks={"s": k((0, 0), (1, 1), e="outBack"), "rot": k((0, -70), (1, 0), e="outCubic"), "alpha": FADE_IN(.2)}, pivot="frame"),
   dur=1200, keywords=["kaleidoscope", "fan", "radial", "spring"])

# ====================================== 3D ======================================
fx("card_flip", "Card Flip", "in", "3d", ["card", "flip", "3d", "turn", "coin"],
   {"s": kk((0, .3, "outCubic"), (.6, .85, "outBack"), (1, 1)), "alpha": FADE_IN(.1), "ty": kk((0, .25, "outCubic"), (.5, -.06, "inOutSine"), (1, 0)),
    "sweep": SWEEP(.55, .95)},
   piece=dict(tracks={"ry": kk((0, -360, "outCubic"), (.8, 6, "inOutSine"), (1, 0))}),
   dur=1100, trending=True, keywords=["playing card", "spin", "reveal", "tarot"])
fx("phone_tilt", "Phone Tilt", "in", "3d", ["phone", "tilt", "3d", "screen", "device"],
   {"s": kk((0, .5, "outCubic"), (.45, .62, "inOutCubic"), (1, 1)), "rx": kk((0, 38, "outCubic"), (.45, 26, "inOutCubic"), (1, 0)),
    "ry": kk((0, -34, "outCubic"), (.45, -22, "inOutCubic"), (1, 0)), "rot": kk((0, 10, "outCubic"), (.45, 6, "inOutCubic"), (1, 0)),
    "ty": kk((0, .35, "outCubic"), (.45, .04, "inOutCubic"), (1, 0)), "alpha": FADE_IN(.15), "sweep": SWEEP(.3, .8)},
   dur=1500, trending=True, keywords=["mockup", "screen", "tablet", "app", "hologram"])
fx("box_turn", "Box Turn", "in", "3d", ["cube", "box", "turn", "3d", "rotate"],
   {"ry": [[0.0, 90.0, 'linear'], [0.0625, 89.9121, 'linear'], [0.125, 89.2969, 'linear'], [0.1875, 87.627, 'linear'], [0.25, 84.375, 'linear'], [0.3125, 79.0137, 'linear'], [0.375, 71.0156, 'linear'], [0.4375, 59.8535, 'linear'], [0.5, 45.0, 'linear'], [0.5625, 30.1465, 'linear'], [0.625, 18.9844, 'linear'], [0.6875, 10.9863, 'linear'], [0.75, 5.625, 'linear'], [0.8125, 2.373, 'linear'], [0.875, 0.7031, 'linear'], [0.9375, 0.0879, 'linear'], [1.0, 0.0]],
    "tx": [[0.0, 0.383, 'linear'], [0.0625, 0.3771, 'linear'], [0.125, 0.3723, 'linear'], [0.1875, 0.3692, 'linear'], [0.25, 0.368, 'linear'], [0.3125, 0.3673, 'linear'], [0.375, 0.363, 'linear'], [0.4375, 0.3458, 'linear'], [0.5, 0.2986, 'linear'], [0.5625, 0.2222, 'linear'], [0.625, 0.1482, 'linear'], [0.6875, 0.0885, 'linear'], [0.75, 0.0462, 'linear'], [0.8125, 0.0198, 'linear'], [0.875, 0.0059, 'linear'], [0.9375, 0.0008, 'linear'], [1.0, 0.0]],
    "s": [[0.0, 0.766, 'linear'], [0.0625, 0.7543, 'linear'], [0.125, 0.7446, 'linear'], [0.1875, 0.7391, 'linear'], [0.25, 0.7396, 'linear'], [0.3125, 0.7484, 'linear'], [0.375, 0.7678, 'linear'], [0.4375, 0.7999, 'linear'], [0.5, 0.8444, 'linear'], [0.5625, 0.885, 'linear'], [0.625, 0.9109, 'linear'], [0.6875, 0.9283, 'linear'], [0.75, 0.942, 'linear'], [0.8125, 0.9553, 'linear'], [0.875, 0.9694, 'linear'], [0.9375, 0.9844, 'linear'], [1.0, 1.0]]},
   props=[Prop("cube", layer="behind", pad=[0, 0, 0, 0], colors=["#2B3548", "#E2B857", "#0D1118"], seed=4,
               tracks={"ry": [[0.0, 0.0, 'linear'], [0.0625, -0.0879, 'linear'], [0.125, -0.7031, 'linear'], [0.1875, -2.373, 'linear'], [0.25, -5.625, 'linear'], [0.3125, -10.9863, 'linear'], [0.375, -18.9844, 'linear'], [0.4375, -30.1465, 'linear'], [0.5, -45.0, 'linear'], [0.5625, -59.8535, 'linear'], [0.625, -71.0156, 'linear'], [0.6875, -79.0137, 'linear'], [0.75, -84.375, 'linear'], [0.8125, -87.627, 'linear'], [0.875, -89.2969, 'linear'], [0.9375, -89.9121, 'linear'], [1.0, -90.0]], "tx": [[0.0, 0.0, 'linear'], [0.0625, -0.0008, 'linear'], [0.125, -0.0059, 'linear'], [0.1875, -0.0198, 'linear'], [0.25, -0.0462, 'linear'], [0.3125, -0.0885, 'linear'], [0.375, -0.1482, 'linear'], [0.4375, -0.2222, 'linear'], [0.5, -0.2986, 'linear'], [0.5625, -0.3458, 'linear'], [0.625, -0.363, 'linear'], [0.6875, -0.3673, 'linear'], [0.75, -0.368, 'linear'], [0.8125, -0.3692, 'linear'], [0.875, -0.3723, 'linear'], [0.9375, -0.3771, 'linear'], [1.0, -0.383]], "s": [[0.0, 1.0, 'linear'], [0.0625, 0.9844, 'linear'], [0.125, 0.9694, 'linear'], [0.1875, 0.9553, 'linear'], [0.25, 0.942, 'linear'], [0.3125, 0.9283, 'linear'], [0.375, 0.9109, 'linear'], [0.4375, 0.885, 'linear'], [0.5, 0.8444, 'linear'], [0.5625, 0.7999, 'linear'], [0.625, 0.7678, 'linear'], [0.6875, 0.7484, 'linear'], [0.75, 0.7396, 'linear'], [0.8125, 0.7391, 'linear'], [0.875, 0.7446, 'linear'], [0.9375, 0.7543, 'linear'], [1.0, 0.766]], "p0": [[0.0, 1.1, 'linear'], [0.0625, 1.1, 'linear'], [0.125, 1.0999, 'linear'], [0.1875, 1.0993, 'linear'], [0.25, 1.0961, 'linear'], [0.3125, 1.0853, 'linear'], [0.375, 1.0565, 'linear'], [0.4375, 0.9918, 'linear'], [0.5, 0.8657, 'linear'], [0.5625, 0.7018, 'linear'], [0.625, 0.5602, 'linear'], [0.6875, 0.4525, 'linear'], [0.75, 0.3784, 'linear'], [0.8125, 0.3331, 'linear'], [0.875, 0.3098, 'linear'], [0.9375, 0.3012, 'linear'], [1.0, 0.3]], "p1": [[0.0, 0.0004, 'linear'], [0.0625, 0.0004, 'linear'], [0.125, 0.0005, 'linear'], [0.1875, 0.0008, 'linear'], [0.25, 0.0023, 'linear'], [0.3125, 0.0109, 'linear'], [0.375, 0.0711, 'linear'], [0.4375, 0.4224, 'linear'], [0.5, 1.0, 'linear'], [0.5625, 0.4224, 'linear'], [0.625, 0.0711, 'linear'], [0.6875, 0.0109, 'linear'], [0.75, 0.0023, 'linear'], [0.8125, 0.0008, 'linear'], [0.875, 0.0005, 'linear'], [0.9375, 0.0004, 'linear'], [1.0, 0.0004]], "p3": [[0, 1]], "sx": [[0, 1.06]],
                       "alpha": kk((0, 1, "linear"), (.9, 1, "linear"), (1, 0))}),
          Prop("cube", attach="picture", pad=[0, 0, 0, 0], tracks={"p1": [[0.0, 0.0004, 'linear'], [0.0625, 0.0004, 'linear'], [0.125, 0.0005, 'linear'], [0.1875, 0.0008, 'linear'], [0.25, 0.0023, 'linear'], [0.3125, 0.0109, 'linear'], [0.375, 0.0711, 'linear'], [0.4375, 0.4224, 'linear'], [0.5, 1.0, 'linear'], [0.5625, 0.4224, 'linear'], [0.625, 0.0711, 'linear'], [0.6875, 0.0109, 'linear'], [0.75, 0.0023, 'linear'], [0.8125, 0.0008, 'linear'], [0.875, 0.0005, 'linear'], [0.9375, 0.0004, 'linear'], [1.0, 0.0004]], "p2": [[0, 1]], "p3": [[0, -1]], "alpha": kk((0, 1, "linear"), (.85, 1, "inQuad"), (1, 0))})],
   dur=1100, keywords=["cube", "dice", "spin box", "side"])
fx("page_flip", "Page Flip", "in", "3d", ["page", "turn", "book", "curl", "paper"],
   {"curl": kk((0, .8, "outCubic"), (1, 0)), "s": kk((0, .94, "outCubic"), (1, 1))}, curl=dict(angle=200, radius=.18, paper=1), dur=1200, trending=True, keywords=["book", "story", "magazine", "flip page"])
fx("page_away", "Page Away", "out", "3d", ["page", "curl", "away", "book", "peel"],
   {"curl": kk((0, 0, "inCubic"), (1, 1))}, curl=dict(angle=-35, radius=.22), dur=1200, keywords=["peel", "sticker", "next page", "story"])
fx("fold_open", "Fold Open", "in", "3d", ["fold", "paper", "unfold", "letter", "open"],
   {"alpha": FADE_IN(.1), "s": k((0, .9), (1, 1), e="outCubic")}, split=dict(type="grid", cols=1, rows=2),
   piece=dict(tracks={"rx": k((0, 90), (1, 0), e="outBack")}, alt=["rx"], pivot="inner"), dur=1000, keywords=["origami", "card", "invitation", "map"])
fx("triple_doors", "Triple Doors", "in", "3d", ["doors", "panels", "swing", "3d", "open"],
   {"alpha": FADE_IN(.08)}, split=dict(type="grid", cols=3, rows=1), stagger=dict(order="lr", spread=.45),
   piece=dict(tracks={"ry": k((0, -100), (1, 0), e="outBack")}, pivot="left"), dur=1200, keywords=["triptych", "gate", "panel", "swing in"])
fx("poster_wall", "Poster Wall", "in", "3d", ["posters", "assemble", "pieces", "fly", "grid"],
   {"s": k((0, .92), (1, 1), e="outCubic")}, split=dict(type="grid", cols=3, rows=3), stagger=dict(order="random", spread=.55), seed=7,
   piece=dict(tracks={"burst": k((0, 2.2), (1, 0), e="outCubic"), "spin": k((0, 160), (1, 0), e="outCubic"), "rx": k((0, 70), (1, 0), e="outCubic"),
                      "s": k((0, .4), (1, 1), e="outBack"), "alpha": FADE_IN(.2)}), dur=1300, keywords=["collage", "puzzle", "tiles", "flying"])
fx("cards_fan", "Cards Fan", "in", "3d", ["fan", "cards", "spread", "hand", "deck"],
   {"clone": kk((0, 1.4, "outBack"), (.55, 1, "inOutCubic"), (1, 0)), "cloneA": kk((0, 1, "linear"), (.8, 1, "linear"), (1, 0)),
    "s": kk((0, .55, "outBack"), (.55, .68, "inOutCubic"), (1, 1)), "alpha": FADE_IN(.12)},
   clones=dict(n=4, mode="fan", angle=16, anchor=[0, .5]), dur=1300, keywords=["deck", "poker", "collection", "gallery"])
fx("card_trio", "Card Trio", "combo", "3d", ["three", "cards", "spread", "gallery", "fan"],
   {"clone": [[0, 1]], "cloneA": [[0, .95]], "s": [[0, .7]]},
   waves=[w("clone", .25, 2, "sin"), w("s", .03, 2, "cos01"), w("ry", 8, 1, "sin")], clones=dict(n=3, mode="fan", angle=14, anchor=[0, .6]),
   keywords=["triptych", "spread", "collection", "showcase"])
fx("photo_carousel", "Photo Carousel", "combo", "3d", ["wheel", "carousel", "gallery", "orbit", "spin"],
   {"clone": [[0, 1.15]], "cloneA": [[0, 1]], "s": [[0, .4]]}, waves=[w("rot", 4, 2, "sin")],
   clones=dict(n=5, mode="radial", scale=.62, spin=1), keywords=["ferris wheel", "ring", "circle", "slideshow"])
fx("floating_tiles", "Floating Tiles", "combo", "3d", ["tiles", "float", "3d", "mosaic", "hover"],
   {"s": [[0, .96]]}, split=dict(type="grid", cols=2, rows=2), stagger=dict(order="random"), seed=3,
   piece=dict(tracks={"s": [[0, .94]]}, waves=[w("rx", 14, 2, "sin"), w("ry", 14, 2, "sin", phase=.25), w("ty", .015, 2, "sin")], wavePhase=.5),
   keywords=["mosaic", "grid", "hover", "parallax"])

# ====================================== VIBRATION ======================================
fx("beat_drop", "Beat Drop", "combo", "vibration", ["beat", "music", "bass", "pulse", "dance"],
   {"s": [[0, 1.03]]}, waves=[w("s", .12, 8, "pulse"), w("rgb", .9, 8, "pulse"), w("glow", .25, 8, "pulse"), w("zoomblur", .5, 8, "pulse"), w("tx", .012, 30, "noise")],
   trending=True, keywords=["edm", "drop", "bass boost", "tiktok"])
fx("ground_shake", "Ground Shake", "in", "vibration", ["earthquake", "shake", "rumble", "heavy", "impact"],
   {"s": kk((0, 1.25, "outExpo"), (.25, 1.04, "outCubic"), (1, 1)), "alpha": FADE_IN(.08), "blur": k((0, .6), (.6, 0))},
   waves=[w("tx", .05, 26, "noise", "fadeOut", 1), w("ty", .05, 22, "noise", "fadeOut", 5), w("rot", 3, 18, "noise", "fadeOut", 8)],
   particles=[P("dot", 40, "rain", t=[.05, 1], life=.6, speed=1.3, size=[.008, .02], colors=["#8A6A4A", "#B89A78", "#5E4A36"], seed=6)], dur=1100,
   keywords=["quake", "tremor", "boom", "crash"])
fx("rubber_drop", "Rubber Drop", "in", "vibration", ["bounce", "drop", "rubber", "squash", "jelly"],
   {"ty": kk((0, -1.1, "inQuad"), (.32, 0, "outQuad"), (.5, -.12, "inQuad"), (.66, 0, "outQuad"), (.78, -.03, "inQuad"), (.88, 0)),
    "sy": kk((0, 1.15, "linear"), (.3, 1.1, "outQuad"), (.36, .78, "outBack"), (.52, 1.06, "outQuad"), (.68, .92, "outBack"), (1, 1)),
    "sx": kk((0, .9, "linear"), (.3, .92, "outQuad"), (.36, 1.18, "outBack"), (.52, .96, "outQuad"), (.68, 1.06, "outBack"), (1, 1))},
   anchor=[0, .5], dur=1300, keywords=["ball", "jump", "boing", "elastic"])
fx("love_thump", "Love Thump", "combo", "vibration", ["heartbeat", "pulse", "love", "heart", "throb"],
   {"tint": [[0, .12]], "vignette": [[0, .35]]},
   waves=[w("s", .07, 3, "pulse"), w("s", .05, 3, "pulse", phase=.12), w("tint", .3, 3, "pulse"), w("vignette", .5, 3, "pulse")],
   overlay=[O("vignette")], tintColor="#FF5C7A", keywords=["pulse", "alive", "romantic", "tension"])
fx("splash_in", "Splash In", "in", "vibration", ["water", "splash", "ripple", "drop", "wave"],
   {"ripple": k((0, 2), (1, 0), e="outCubic"), "s": k((0, 1.1), (1, 1), e="outCubic"), "alpha": FADE_IN(.15), "tint": k((0, .4), (1, 0))},
   particles=[P("drop", 24, "fountain", at=[.5, .62], t=[0, .8], life=.9, speed=.9, gravity=1.4, size=[.025, .05], colors=["#BFE9FF", "#7FD3FF", "#FFFFFF"], seed=2)],
   tintColor="#7FC8FF", dur=1200, trending=True, keywords=["pool", "lake", "rain drop", "liquid"])
fx("spirit_merge", "Spirit Merge", "in", "vibration", ["twin", "ghost", "merge", "echo", "double"],
   {"clone": k((0, 1.3), (1, 0), e="inOutCubic"), "cloneA": kk((0, .7, "linear"), (.85, .5, "outQuad"), (1, 0)), "alpha": kk((0, .0, "linear"), (.4, .6, "inOutSine"), (1, 1)),
    "glow": kk((0, 0, "linear"), (.8, .35, "outQuad"), (1, 0))},
   clones=dict(n=2, mode="twin", d=[.32, 0]), dur=1200, keywords=["soul", "twin spirits", "double exposure", "phantom"])
fx("echo_zoom", "Echo Zoom", "in", "vibration", ["echo", "zoom", "trail", "rings", "tunnel"],
   {"s": k((0, 3.2), (1, 1), e="outExpo"), "cloneA": kk((0, .55, "linear"), (.7, .4, "outQuad"), (1, 0)), "rgb": k((0, .8), (1, 0)), "alpha": FADE_IN(.1)},
   clones=dict(n=4, mode="trail", lag=.07, front=True), dur=1000, keywords=["radial echo", "tunnel", "hyperspace", "repeat"])
fx("clone_rush", "Clone Rush", "in", "vibration", ["clone", "rush", "race", "copies", "speed"],
   {"tx": k((0, -1.2), (1, 0), e="outExpo"), "clone": kk((0, 1, "linear"), (.35, 1, "inOutCubic"), (1, 0)), "cloneA": kk((0, .85, "linear"), (.75, .6, "outQuad"), (1, 0)),
    "zoomblur": k((0, .4), (.6, 0))},
   clones=dict(n=3, mode="line", d=[.34, 0]), dur=1000, keywords=["clone race", "train", "speed lines", "multiply"])

# ====================================== PARTICLES ======================================
fx("glitter_crash", "Glitter Crash", "in", "particles", ["glitter", "smash", "shards", "sparkle", "glass"],
   {"glow": kk((0, .8, "linear"), (.5, .3, "outQuad"), (1, 0)), "alpha": FADE_IN(.1)}, split=dict(type="shards", cols=4, rows=4, seed=11),
   stagger=dict(order="center", spread=.45), seed=11,
   piece=dict(tracks={"burst": k((0, 1.6), (1, 0), e="outCubic"), "spin": k((0, 240), (1, 0), e="outCubic"), "s": k((0, .5), (1, 1), e="outCubic")}),
   particles=[P("sparkle", 46, "burst", t=[.25, 1], life=.8, speed=.6, size=[.03, .08], colors=["#FFE680", "#FFFFFF", "#FFB6E6"], seed=12),
              P("dot", 60, "float", t=[0, 1], life=.6, speed=.5, size=[.006, .014], colors=["#FFF4C2", "#FFFFFF"], grow="twinkle", seed=13)],
   dur=1300, trending=True, keywords=["glitter smash", "crystal", "diamond dust", "shatter"])
fx("wizard_swirl", "Wizard Swirl", "in", "particles", ["magic", "swirl", "wizard", "spell", "sparkle"],
   {"swirl": k((0, 9), (1, 0), e="outCubic"), "s": k((0, .2), (1, 1), e="outBack"), "alpha": FADE_IN(.2), "glow": kk((0, .7, "linear"), (.6, .2, "outQuad"), (1, 0)),
    "rot": k((0, -200), (1, 0), e="outCubic")},
   particles=[P("sparkle", 40, "swirl", t=[0, .95], life=.6, radius=.55, turns=1.2, size=[.03, .07], colors=["#D9B3FF", "#FFFFFF", "#9FE7FF"], seed=21),
              P("dot", 50, "swirl", t=[0, .9], life=.5, radius=.7, turns=1.5, size=[.008, .02], colors=["#E6CCFF", "#FFFFFF"], seed=22)],
   dur=1300, trending=True, keywords=["spell", "fairy", "enchant", "portal", "magic swirl"])
fx("petal_storm", "Petal Storm", "in", "particles", ["petals", "flowers", "blossom", "spring", "burst"],
   {"s": kk((0, .3, "spring"), (1, 1)), "alpha": FADE_IN(.2), "rot": k((0, 25), (1, 0), e="outCubic")},
   particles=[P("petal", 34, "burst", t=[0, 1], life=1, speed=.75, gravity=.15, spin=300, size=[.035, .07], colors=["#FF9EC7", "#FFC3DC", "#FFFFFF"], seed=31),
              P("flower", 10, "burst", t=[0, 1], life=1, speed=.6, spin=180, size=[.05, .08], colors=["#FF6FA8", "#FFFFFF", "#FFD166"], seed=32)],
   dur=1300, keywords=["flower blast", "sakura", "cherry blossom", "garden"])
fx("starry_spiral", "Starry Spiral", "in", "particles", ["stars", "spiral", "spin", "galaxy", "magic"],
   {"rot": k((0, 360), (1, 0), e="outCubic"), "s": k((0, 0), (1, 1), e="outBack"), "glow": k((0, .5), (1, 0))},
   particles=[P("star", 28, "spiral", t=[0, 1], life=.75, radius=.75, turns=1.1, spin=200, size=[.03, .07], colors=["#FFD54A", "#FFFFFF", "#7FD3FF"], seed=41)],
   dur=1200, keywords=["star spiral", "galaxy", "cosmos", "twinkle"])
fx("space_vortex", "Space Vortex", "out", "particles", ["black hole", "vortex", "space", "suck", "swirl"],
   {"swirl": kk((0, 0, "inCubic"), (1, 14)), "pinch": k((0, 0), (1, 1.6), e="inQuad"), "s": kk((0, 1, "inCubic"), (1, 0)), "rot": k((0, 0), (1, 420), e="inCubic"),
    "hole": kk((0, 0, "outCubic"), (.6, 1, "inCubic"), (1, 0)), "vignette": k((0, 0), (1, .8))},
   overlay=[O("hole", color="#B98CFF", behind=True), O("vignette")],
   particles=[P("dot", 70, "swirl", t=[0, 1], life=.55, radius=.9, turns=1.4, size=[.006, .016], colors=["#E6D6FF", "#FFFFFF", "#9FD8FF"], seed=51)],
   dur=1400, trending=True, keywords=["wormhole", "galaxy", "disappear", "portal", "abyss"])
fx("smoke_reveal", "Smoke Reveal", "in", "particles", ["smoke", "mist", "fog", "reveal", "mystery"],
   {"smoke": kk((0, 1, "linear"), (.2, 1, "inOutSine"), (1, 0)), "dissolve": k((0, 1), (.85, 0), e="inOutSine"), "s": k((0, 1.08), (1, 1))},
   overlay=[O("smoke", color="#E8ECF2")], edgeColor="#C9D3E0",
   particles=[P("smoke", 14, "burst", t=[0, 1], life=1, speed=.35, size=[.35, .6], grow="expand", opacity=.55, colors=["#E8ECF2", "#CFD6E0"], seed=61)],
   seed=5, dur=1500, keywords=["smoke diffusion", "magician", "fog", "haze"])
fx("burn_away", "Burn Away", "out", "particles", ["burn", "fire", "ember", "dissolve", "ash"],
   {"dissolve": k((0, 0), (1, 1), e="inOutSine"), "tint": k((0, 0), (1, .35))},
   particles=[P("dot", 60, "rise", t=[0, 1], life=.5, speed=.6, sway=1, size=[.008, .02], colors=["#FFB347", "#FF7A2E", "#FFE08A"], seed=71)],
   edgeColor="#FF8A2B", tintColor="#FF9A4D", seed=3, dur=1400, keywords=["ember", "flame", "ashes", "paper burn"])
fx("confetti_pop", "Confetti Pop", "in", "particles", ["confetti", "party", "pop", "celebrate", "birthday"],
   {"s": kk((0, 0, "outBack"), (.45, 1.05, "inOutSine"), (1, 1)), "alpha": FADE_IN(.15)},
   particles=[P("confetti", 90, "fountain", at=[.5, .55], t=[0, 1], life=1, speed=1.1, gravity=1.2, spin=720, size=[.03, .055],
                colors=["#FF5C7A", "#FFD54A", "#4FC3F7", "#7CE37C", "#B388FF"], seed=81)],
   kids=True, dur=1300, trending=True, keywords=["birthday", "party popper", "celebration", "yay"])
fx("snow_globe", "Snow Globe", "combo", "particles", ["snow", "winter", "christmas", "globe", "cosy"],
   {"vignette": [[0, .35]], "tint": [[0, .12]]}, waves=[w("rot", 1.5, 1, "sin"), w("s", .02, 1, "cos01")], tintColor="#CFE8FF", overlay=[O("vignette")],
   particles=[P("dot", 70, "rain", period=3.2, speed=.9, sway=1.5, size=[.008, .022], colors=["#FFFFFF", "#EAF4FF"], seed=91)],
   keywords=["snowfall", "xmas", "cold", "december"])
fx("bubble_drift", "Bubble Drift", "combo", "particles", ["bubbles", "float", "underwater", "soap", "dreamy"],
   {"wave": [[0, .25]]}, waves=[w("ty", .01, 2, "sin")],
   particles=[P("bubble", 22, "rise", period=4, speed=1, sway=1.2, size=[.04, .1], opacity=.85, colors=["#DFF6FF", "#FFE3F6", "#FFFFFF"], seed=101)],
   keywords=["sea", "soap bubbles", "aquarium", "under the sea"])

# ====================================== KIDS ======================================
# balloon_lift: upgraded in place in batch 004 (foil balloon props, renderer 5); same id, so saved projects keep working
fx("rainbow_arrive", "Rainbow Arrive", "in", "kids", ["rainbow", "colours", "happy", "sky", "magic"],
   {"rainbow": kk((0, 0, "outCubic"), (.45, 1, "linear"), (.7, 1, "inQuad"), (1, 0)), "s": kk((0, .4, "spring"), (1, 1)), "alpha": FADE_IN(.2)},
   overlay=[O("rainbow")],
   particles=[P("sparkle", 22, "float", t=[.1, 1], life=.6, size=[.03, .06], colors=["#FFFFFF", "#FFF2B0"], grow="twinkle", seed=121)],
   kids=True, dur=1400, keywords=["promise", "noah", "colors", "bright"])
fx("star_magic", "Star Magic", "in", "kids", ["star", "magic", "wand", "sparkle", "wish"],
   {"mask": kk((0, 0, "outBack"), (.55, .55, "inOutCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.55, 1, "inQuad"), (1, 0)), "rot": k((0, -30), (.6, 0), e="outCubic"),
    "glow": kk((0, .6, "linear"), (.5, 0, "linear"), (1, 0))},
   mask=dict(shape="star", color=GOLD, width=.05),
   particles=[P("star", 24, "burst", t=[0, .9], life=1, speed=.6, spin=240, size=[.03, .06], colors=["#FFD54A", "#FFFFFF", "#FF9ECF"], seed=131),
              P("sparkle", 30, "edge", t=[.2, 1], life=.6, speed=.5, size=[.02, .05], colors=["#FFFFFF", "#FFE680"], seed=132)],
   kids=True, dur=1400, keywords=["wish", "fairy", "twinkle", "princess"])
fx("bubble_pop", "Bubble Pop", "in", "kids", ["bubble", "pop", "round", "fun", "bounce"],
   {"mask": kk((0, 0, "outElastic"), (.6, .65, "inOutCubic"), (1, 1)), "frame": kk((0, .9, "linear"), (.6, .9, "inQuad"), (1, 0))},
   mask=dict(shape="circle", color="#BFE9FF", width=.05),
   particles=[P("bubble", 16, "burst", t=[.45, 1], life=1, speed=.45, size=[.04, .09], colors=["#DFF6FF", "#FFE3F6"], seed=141)],
   kids=True, dur=1200, keywords=["soap", "pop", "circle", "boing"])
fx("heart_shower", "Heart Shower", "combo", "kids", ["hearts", "love", "rain", "cute", "valentine"],
   {"tint": [[0, .1]]}, waves=[w("s", .03, 2, "cos01"), w("tint", .08, 2, "sin")], tintColor="#FF8FB8",
   particles=[P("heart", 26, "rain", period=3, speed=.9, sway=1.4, spin=60, size=[.05, .1], colors=["#FF5C8A", "#FF9EC7", "#FFFFFF"], seed=151)],
   kids=True, keywords=["valentine", "love you", "mother's day", "romance"])
fx("magic_dust", "Magic Dust", "in", "kids", ["dust", "magic", "fairy", "form", "sparkle"],
   {"dissolve": k((0, 1), (.85, 0), e="outCubic"), "glow": kk((0, .4, "linear"), (.7, .15, "outQuad"), (1, 0))}, edgeColor="#FFE07A",
   particles=[P("dot", 90, "float", t=[0, 1], life=.55, speed=.6, size=[.006, .016], colors=["#FFF4C2", "#FFFFFF", "#FFD36E"], grow="twinkle", seed=161),
              P("sparkle", 20, "float", t=[0, .9], life=.5, size=[.025, .05], colors=["#FFFFFF", "#FFE680"], grow="twinkle", seed=162)],
   seed=9, kids=True, dur=1400, keywords=["fairy dust", "pixie", "appear", "tinkerbell"])
fx("blast_off", "Blast Off", "out", "kids", ["rocket", "launch", "blast off", "space", "up"],
   {"ty": kk((0, 0, "linear"), (.35, 0, "inExpo"), (1, -1.6)), "sy": kk((0, 1, "linear"), (.35, 1, "inQuad"), (1, 1.35)), "sx": kk((0, 1, "linear"), (.35, 1, "inQuad"), (1, .85)),
    "zoomblur": k((0, 0), (1, .6), e="inQuad")},
   waves=[w("tx", .015, 30, "noise", "fadeIn", 2)],
   particles=[P("smoke", 18, "fountain", at=[.5, 1.02], t=[.2, 1], life=.6, speed=.35, gravity=-.1, size=[.18, .3], grow="expand", opacity=.7, colors=["#F4F4F4", "#DADADA"], seed=171),
              P("dot", 40, "fountain", at=[.5, 1.0], t=[.25, 1], life=.4, speed=.5, gravity=.6, size=[.01, .025], colors=["#FFB347", "#FFE08A"], seed=172)],
   kids=True, dur=1500, keywords=["blast off", "space", "3 2 1", "zoom away"])
fx("glass_break", "Glass Break", "out", "glitch", ["shatter", "break", "glass", "smash", "pieces"],
   {"glow": kk((0, 0, "linear"), (.03, .55, "outQuad"), (.13, 0, "linear"), (.22, 0, "outQuad"), (.25, .3, "linear"), (.38, 0, "linear"), (1, 0)),
    "sweep": kk((0, -1, "hold"), (.22, -.35, "linear"), (.7, 1.35, "hold"), (1, -1)),
    "s": kk((0, 1, "outQuad"), (.03, 1.015, "outCubic"), (.15, 1, "linear"), (1, 1))},
   split=dict(type="shards", cols=6, rows=5, seed=23), stagger=dict(order="center", spread=.25), seed=23, sweepColor="#A9C4DE",
   piece=dict(tracks={"burst": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, .28)), "ty": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, 2.1)),
                      "spin": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, 240)), "rx": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, 170)),
                      "ry": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, 80)), "alpha": kk((0, 1, "linear"), (.8, 1, "inQuad"), (1, 0))}, alt=["ry", "spin"], rim=.05),
   props=[Prop("cracks", pad=[0, 0, 0, 0], seed=23,
               tracks={"p0": kk((0, 0, "linear"), (.03, .05, "outCubic"), (.2, 1)), "p1": kk((0, 0, "linear"), (.06, 0, "inOutSine"), (.36, 1)),
                       "alpha": kk((0, 0, "linear"), (.03, 1, "linear"), (.3, 1, "inQuad"), (.45, 0))})],
   particles=[P("dot", 24, "burst", t=[.02, .3], life=.6, speed=.18, size=[.006, .014], colors=["#FFFFFF", "#D8EEFF"], seed=26),
              P("confetti", 48, "burst", t=[.22, .95], life=.75, speed=.75, gravity=.9, spin=600, size=[.008, .022], colors=["#FFFFFF", "#D8EEFF", "#A8D4FF"], seed=25),
              P("sparkle", 18, "burst", t=[.2, .7], life=.8, speed=.55, size=[.03, .07], colors=["#FFFFFF", "#DDEEFF"], seed=24)],
   dur=1500, trending=True, keywords=["smash", "crack", "window", "explode", "3d cube break"])
fx("hologram", "Hologram", "combo", "glitch", ["hologram", "sci-fi", "future", "scan", "blue"],
   {"tint": [[0, .55]], "scan": [[0, .5]], "alpha": [[0, .88]], "bloom": [[0, .3]]},
   waves=[w("glitch", .5, 4, "pulse"), w("alpha", .12, 9, "noise"), w("ty", .015, 2, "sin"), w("rgb", .4, 4, "pulse")],
   particles=[P("dot", 30, "rise", period=3, speed=.5, size=[.005, .012], opacity=.7, colors=["#9FF3FF"], seed=181)], tintColor="#4FE3FF", seed=6,
   keywords=["star wars", "projection", "future", "ai"])
fx("disco_lights", "Disco Lights", "combo", "light", ["disco", "party", "lights", "dance", "colourful"],
   {"tint": [[0, .35]], "flare": [[0, .8]]}, waves=[w("tint", .25, 8, "square"), w("s", .04, 8, "pulse"), w("flare", .4, 8, "pulse")],
   overlay=[O("rays", path=[[.5, -.1], [.5, -.1]], color="#FF8AF0")], tintColor="#9B7BFF",
   particles=[P("dot", 24, "float", period=1.2, size=[.02, .05], opacity=.6, colors=["#FF5CD6", "#5CE1FF", "#FFE45C"], grow="twinkle", seed=191)],
   keywords=["club", "dance floor", "70s", "groove"])
fx("dream_float", "Dream Float", "combo", "light", ["dream", "float", "soft", "bloom", "heaven"],
   {"bloom": [[0, .25]], "s": k((0, 1.04), (1, 1.1), e="inOutSine"), "leak": [[0, .3]]},
   waves=[w("ty", .015, 1, "sin"), w("rot", 1.2, 1, "sin", phase=.25), w("leak", .2, 1, "sin")], overlay=[O("leak", path=[[.15, .1], [.3, .2]], color="#FFD9F0")],
   particles=[P("dot", 26, "float", period=4, speed=.4, size=[.01, .03], opacity=.75, colors=["#FFFFFF", "#FFE6F5"], grow="twinkle", seed=201)],
   keywords=["heaven", "memory", "soft focus", "angel"])
fx("water_world", "Water World", "combo", "vibration", ["water", "underwater", "wavy", "ripple", "sea"],
   {"wave": [[0, .55]], "ripple": [[0, .25]], "tint": [[0, .3]], "s": [[0, 1.07]]}, tintColor="#5CC8FF",
   particles=[P("bubble", 12, "rise", period=3.5, speed=1, sway=1, size=[.02, .05], opacity=.7, colors=["#E3F7FF"], seed=211)],
   keywords=["ocean", "pool", "dive", "aquarium", "liquid"])

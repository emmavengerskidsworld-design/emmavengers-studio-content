"""Batch 007 - 20 more effects (2026-12-14 afternoon, Emmanuel's request "20 more, don't repeat any").
Trend-inspired KINDS (spy scope intro, puzzle snap, origami, sticker peel, champagne pop, teleport, beat thump, darkroom develop,
katana slice, acid melt, tornado, record scratch, campfire, power surge, angel halo, night vision, sakura...) built only
from the app's own fx.glsl building blocks - our names, choreography and code, no downloaded assets. CORE = True: bundled in v0.7.8.
Performance budget: few full-picture draws (no clones, no blur/zoom-blur loops, no smoke overlay)."""
from dsl import *
CORE = True
ADDED = "2026-12-14"
FI = lambda t=.2, e="outQuad": k((0, 0), (t, 1), e=e)
SW = lambda a=0, b=.85: kk((0, -1, "hold"), (a, -.35, "linear"), (b, 1.35, "hold"), (1, -1))

# ================================ IN ================================
# Spy scope: a round scope lens (dark rim) pans across the scene in the dark, settles on the subject, then opens to full frame.
fx("spy_scope", "Spy Scope", "in", "mask", ["spy", "scope", "lens", "agent", "cinematic"],
   {"mask": kk((0, .3, "linear"), (.58, .3, "inOutCubic"), (.95, 1.02, "linear"), (1, 1.02)), "frame": kk((0, 1, "linear"), (.62, 1, "inQuad"), (.95, 0)),
    "tx": kk((0, -.28, "inOutSine"), (.3, .2, "inOutSine"), (.58, 0)), "s": kk((0, 1.35, "linear"), (.58, 1.35, "inOutCubic"), (1, 1)),
    "sweep": SW(.6, .98), "vignette": kk((0, 1, "linear"), (.6, .8, "inOutSine"), (1, 0)), "alpha": FI(.06)},
   mask=dict(shape="circle", color="#0D0F12", width=.06), sweepColor="#DDEBFF", overlay=[O("vignette")],
   seed=71, dur=1700, keywords=["binoculars", "secret agent", "007", "mission", "surveillance", "thriller", "movie intro"])

# Clock tick: the picture fills in like a clock face, twelve wedges ticking in one after another, each with a small kick, then a chime glint.
fx("clock_tick", "Clock Tick", "in", "mask", ["clock", "tick", "time", "countdown", "wedges"],
   {"sweep": SW(.84, 1), "glow": kk((0, 0, "linear"), (.84, 0, "outQuad"), (.9, .3, "outQuad"), (1, 0))},
   split=dict(type="pie", n=12), stagger=dict(order="angle", spread=.9), sweepColor="#FFF6D8",
   piece=dict(tracks={"alpha": kk((0, 0, "hold"), (.04, 1, "linear"), (1, 1)), "burst": k((0, .06), (1, 0), e="outBack")}, pivot="frame"),
   particles=[P("sparkle", 10, "burst", t=[.82, 1], life=1, speed=.35, size=[.03, .06], colors=["#FFFFFF", "#FFE9A8"], seed=711)],
   seed=72, dur=1600, keywords=["timer", "deadline", "hour", "watch", "new year countdown", "schedule"])

# Puzzle snap: sixteen jigsaw tiles fly in from scattered spots, spinning, and snap into place one by one with a click flash.
fx("puzzle_snap", "Puzzle Snap", "in", "3d", ["puzzle", "jigsaw", "pieces", "assemble", "game"],
   {"glow": kk((0, 0, "linear"), (.82, 0, "outQuad"), (.88, .28, "outQuad"), (1, 0))},
   split=dict(type="grid", cols=4, rows=4), stagger=dict(order="random", spread=.72), seed=73,
   piece=dict(tracks={"jitter": k((0, 3.2), (1, 0), e="outCubic"), "spin": k((0, 220), (1, 0), e="outCubic"), "s": k((0, .55), (1, 1), e="outBack"),
                      "alpha": FI(.12)}),
   particles=[P("sparkle", 12, "float", t=[.55, 1], life=.35, size=[.03, .05], colors=["#FFFFFF", "#FFF2B0"], grow="twinkle", seed=731)],
   dur=1600, keywords=["build", "fit together", "brain teaser", "solve", "pieces together"])

# Origami unfold: the picture starts as folded paper facets (cream paper tint) that unfold out of the centre into the photo.
fx("origami_unfold", "Origami Unfold", "in", "3d", ["origami", "paper", "unfold", "fold", "craft"],
   {"tint": kk((0, .7, "linear"), (.5, .45, "inOutSine"), (1, 0)), "gray": kk((0, .5, "linear"), (.6, .3, "inOutSine"), (1, 0)), "alpha": FI(.08)},
   split=dict(type="shards", cols=3, rows=3, seed=7), stagger=dict(order="center", spread=.55), seed=74, tintColor="#F3E6CB",
   piece=dict(tracks={"rx": k((0, 165), (1, 0), e="outCubic"), "ry": k((0, -60), (1, 0), e="outCubic")}, alt=["rx", "ry"], pivot="inner"),
   dur=1600, keywords=["japanese paper", "crane", "folding", "crafts", "unfold paper"])

# Sticker peel: the picture lands like a sticker - pops in tilted with its paper back curling from the corner, then smooths flat.
fx("sticker_peel", "Sticker Peel", "in", "scenes", ["sticker", "peel", "corner", "stick", "label"],
   {"curl": kk((0, .42, "linear"), (.22, .42, "outCubic"), (1, 0)), "s": kk((0, .5, "outBack"), (.28, 1.04, "inOutSine"), (1, 1)),
    "rot": kk((0, -12, "outBack"), (.3, -4, "inOutCubic"), (1, 0)), "alpha": FI(.08)},
   curl=dict(angle=225, radius=.12, paper=1),
   particles=[P("star", 8, "burst", t=[.82, 1], life=1, speed=.4, spin=200, size=[.03, .05], colors=["#FFD54A", "#FFFFFF"], seed=751)],
   dur=1400, keywords=["sticker", "stick on", "decal", "scrapbook", "label maker"])

# Champagne pop: a cork-pop flash, the picture tips in with a bounce while golden bubbles and fizz spray up from the bottom.
fx("champagne_pop", "Champagne Pop", "in", "particles", ["champagne", "pop", "celebrate", "toast", "gold"],
   {"s": kk((0, .82, "outBack"), (.4, 1, "linear"), (1, 1)), "rot": kk((0, 9, "outBack"), (.5, 0)), "glow": kk((0, .7, "linear"), (.22, 0)),
    "tint": k((0, .45), (1, 0)), "alpha": FI(.08)},
   tintColor="#F5D27A",
   particles=[P("bubble", 34, "fountain", at=[.5, 1.02], t=[0, .7], life=.75, speed=1.25, gravity=.35, size=[.02, .045], opacity=.85, colors=["#FFE9A8", "#FFF7DC"], seed=761),
              P("dot", 60, "fountain", at=[.5, 1.02], t=[0, .6], life=.7, speed=1.4, gravity=.5, size=[.006, .014], colors=["#F2C14E", "#FFFFFF"], seed=762)],
   dur=1400, keywords=["cheers", "party", "new year", "wedding", "anniversary", "winner", "bubbly"])

# Heat haze: a desert mirage - the scene shimmers in rising heat with a burning orange sun glow and drifting sand, then clears.
fx("heat_haze", "Heat Haze", "in", "light", ["heat", "mirage", "desert", "summer", "shimmer"],
   {"wave": k((0, 1.7), (1, 0), e="outCubic"), "tint": k((0, .55), (1, 0), e="inOutSine"), "leak": k((0, 1), (1, 0), e="inOutSine"), "bloom": k((0, .5), (.9, 0)),
    "sy": k((0, 1.05), (1, 1), e="outCubic"), "alpha": FI(.3, "inOutSine")},
   tintColor="#F2A65A", overlay=[O("leak", path=[[.85, .08], [.72, .18]], color="#FFB25C")],
   particles=[P("dot", 40, "sweep", t=[0, 1], life=.7, size=[.005, .012], opacity=.7, colors=["#E8C48A", "#C99A5B"], seed=771)],
   seed=77, dur=1600, keywords=["hot", "sahara", "dubai summer", "sun", "western", "road trip"])

# Teleport beam: the picture beams in as scattered horizontal energy slices that flicker and lock together, cyan sparks rising.
fx("teleport_beam", "Teleport Beam", "in", "glitch", ["teleport", "beam", "sci-fi", "transport", "energy"],
   {"tint": kk((0, .75, "linear"), (.6, .4, "inOutSine"), (1, 0)), "glow": kk((0, .45, "linear"), (.7, 0)), "scan": k((0, .6), (1, 0))},
   split=dict(type="grid", cols=1, rows=14), stagger=dict(order="random", spread=.6), seed=78, tintColor="#5FF2FF",
   piece=dict(tracks={"tx": k((0, .45), (1, 0), e="outExpo"), "sx": k((0, .25), (1, 1), e="outExpo"),
                      "alpha": kk((0, 0, "hold"), (.12, .7, "hold"), (.22, .15, "hold"), (.32, 1, "linear"), (1, 1))}, alt=["tx"]),
   particles=[P("sparkle", 26, "rise", t=[0, .85], life=.5, speed=1, size=[.02, .04], colors=["#BFFBFF", "#FFFFFF"], seed=781),
              P("dot", 40, "rise", t=[0, .85], life=.4, speed=1.2, size=[.005, .011], colors=["#7FF6FF"], seed=782)],
   dur=1400, keywords=["beam me up", "star trek", "transporter", "spaceship", "future", "materialize"])

# Speaker thump: four bass hits - the picture punches with each kick, a colour split and a speaker ring shoot out, then it settles.
fx("speaker_thump", "Speaker Thump", "in", "vibration", ["bass", "speaker", "beat", "music", "kick"],
   {"s": kk((0, .7, "outBack"), (.14, 1.07, "inOutSine"), (.28, .98, "outBack"), (.42, 1.05, "inOutSine"), (.56, .99, "outBack"), (.7, 1.03, "inOutSine"), (1, 1)),
    "alpha": FI(.05), "tint": k((0, .35), (1, 0))},
   waves=[w("rgb", .7, 4, "pulse", "fadeOut"), w("glow", .25, 4, "pulse", "fadeOut")], tintColor="#FF4FD8",
   particles=[P("ring", 4, "burst", at=[.5, .5], t=[0, .9], life=.3, speed=0, size=[.9, 1.5], grow="expand", opacity=.35, colors=["#FFFFFF", "#FF7AE0"], seed=791),
              P("dot", 40, "burst", at=[.5, .5], t=[0, .8], life=.5, speed=.6, size=[.006, .014], colors=["#FF7AE0", "#7AD7FF", "#FFFFFF"], seed=792)],
   seed=79, dur=1500, trending=True, keywords=["bass boost", "drop", "edm", "hip hop", "dance", "subwoofer", "phonk"])

# Darkroom develop: the print rises out of a red safelight darkroom - dark, rippling in the tray, slowly gaining tone, then full colour.
fx("darkroom_develop", "Darkroom Develop", "in", "scenes", ["darkroom", "develop", "film", "photo", "retro"],
   {"tint": kk((0, 1, "linear"), (.4, .85, "inOutSine"), (.9, 0)),
    "alpha": kk((0, 0, "outQuad"), (.12, .45, "inOutSine"), (.6, 1, "linear"), (1, 1)), "wave": k((0, .45), (.75, 0), e="outCubic"),
    "vignette": kk((0, .7, "linear"), (.5, .5, "inOutSine"), (1, 0))},
   waves=[w("rot", 1.8, 1.5, "sin", "fadeOut"), w("ty", .01, 1.5, "sin", "fadeOut", .25)], tintColor="#D11F1F", overlay=[O("vignette")],
   seed=80, dur=1800, keywords=["photography", "analog", "developing", "safelight", "film camera", "vintage", "polaroid"])

# ================================ OUT ================================
# Katana slice: a blade flash cuts across, then the picture falls apart in five horizontal slices sliding opposite ways with sparks.
fx("katana_slice", "Katana Slice", "out", "vibration", ["katana", "slice", "sword", "cut", "action"],
   {"sweep": kk((0, -1, "hold"), (.04, -.35, "linear"), (.26, 1.35, "hold"), (1, -1)), "glow": kk((0, 0, "linear"), (.24, 0, "outQuad"), (.3, .5, "outQuad"), (.5, 0)),
    "rgb": kk((0, 0, "linear"), (.28, 0, "outQuad"), (.34, .6, "inQuad"), (.7, 0))},
   split=dict(type="grid", cols=1, rows=5), stagger=dict(order="index", spread=.25), sweepColor="#FFFFFF",
   piece=dict(tracks={"tx": kk((0, 0, "linear"), (.3, 0, "inCubic"), (1, 1.4)), "rot": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, 7)),
                      "alpha": kk((0, 1, "linear"), (.8, 1, "inQuad"), (1, 0))}, alt=["tx", "rot"]),
   particles=[P("sparkle", 16, "burst", at=[.5, .5], t=[.26, .5], life=.9, speed=.7, size=[.03, .06], colors=["#FFFFFF", "#CFE6FF"], seed=811)],
   seed=81, dur=1200, keywords=["samurai", "ninja", "blade", "slash", "anime", "fight", "game"])

# Acid melt: neon-green toxic edges eat through the picture as it sags and drips, with green droplets and bubbles.
fx("acid_melt", "Acid Melt", "out", "particles", ["acid", "melt", "toxic", "slime", "horror"],
   {"dissolve": k((0, 0), (1, 1), e="inQuad"), "wave": k((0, 0), (1, 1.1), e="inQuad"), "tint": k((0, 0), (1, .5)),
    "sy": kk((0, 1, "linear"), (.35, 1, "inQuad"), (1, .82)), "alpha": kk((0, 1, "linear"), (.85, 1, "linear"), (1, 0))},
   anchor=[0, .5], edgeColor="#7CFF4F", tintColor="#3BBF2E",
   particles=[P("drop", 26, "rain", t=[.15, 1], life=.5, speed=.9, size=[.03, .05], upright=True, opacity=.85, colors=["#7CFF4F", "#3BBF2E"], seed=821),
              P("bubble", 14, "rise", t=[.1, 1], life=.6, speed=.5, size=[.02, .05], opacity=.7, colors=["#A8FF8A"], seed=822)],
   seed=82, dur=1600, keywords=["slime", "radioactive", "zombie", "goo", "corrode", "halloween", "sci-fi"])

# Tornado twist: a twister grabs the picture - it twists, spins up and shrinks into the funnel while dust and leaves whirl around.
fx("tornado_twist", "Tornado Twist", "out", "particles", ["tornado", "twister", "spin", "storm", "wind"],
   {"swirl": k((0, 0), (1, 5), e="inQuad"), "rot": k((0, 0), (1, 540), e="inCubic"), "s": kk((0, 1, "linear"), (.3, 1, "inCubic"), (1, 0)),
    "ty": k((0, 0), (1, -.25), e="inQuad"), "gray": k((0, 0), (.6, .45)), "alpha": kk((0, 1, "linear"), (.85, 1, "linear"), (1, 0))},
   particles=[P("dot", 70, "swirl", at=[.5, .5], t=[0, 1], life=.6, radius=.75, turns=2, size=[.006, .016], colors=["#8C7D68", "#BFAF95", "#5E5446"], seed=831),
              P("petal", 14, "swirl", at=[.5, .5], t=[.1, 1], life=.7, radius=.85, turns=1.5, spin=400, size=[.03, .05], colors=["#6E8B3D", "#A0782E"], seed=832)],
   seed=83, dur=1500, keywords=["hurricane", "whirlwind", "cyclone", "wizard of oz", "weather", "disaster"])

# Record scratch: the picture becomes a spinning vinyl disc (dark rim), wobbles with a scratch and spins down into the middle.
fx("record_scratch", "Record Scratch", "out", "mask", ["record", "vinyl", "scratch", "dj", "music"],
   {"mask": kk((0, 9, "hold"), (.02, 1.02, "inOutCubic"), (.4, .55, "linear"), (1, .55)), "frame": kk((0, 0, "linear"), (.3, 1, "linear"), (.85, 1, "linear"), (1, 0)),
    "rot": kk((0, 0, "inQuad"), (.45, 260, "outQuad"), (.55, 220, "inCubic"), (1, 900)), "s": kk((0, 1, "linear"), (.55, 1, "inBack"), (1, 0)),
    "gray": k((0, 0), (.5, .35)), "alpha": kk((0, 1, "linear"), (.9, 1, "linear"), (1, 0))},
   waves=[w("rgb", .5, 5, "noise", "bell", 3)], mask=dict(shape="circle", color="#16161A", width=.1),
   seed=84, dur=1500, keywords=["vinyl", "turntable", "dj scratch", "disc", "lp", "spin down"])

# Pixie vanish: the picture dissolves away in golden light as fairy sparkles spiral out of it.
fx("pixie_vanish", "Pixie Vanish", "out", "particles", ["fairy", "pixie", "vanish", "sparkle", "magic"],
   {"dissolve": k((0, 0), (1, 1), e="inOutSine"), "glow": kk((0, 0, "linear"), (.6, .3, "inOutSine"), (1, 0)), "bloom": k((0, 0), (.7, .8)),
    "ty": k((0, 0), (1, -.03)), "alpha": kk((0, 1, "linear"), (.9, 1, "linear"), (1, 0))},
   edgeColor="#FFC94A", seed=85,
   particles=[P("sparkle", 55, "spiral", at=[.5, .5], t=[.05, 1], life=.6, radius=.6, turns=1.5, size=[.04, .08], colors=["#FFE9A8", "#FFFFFF", "#FFC6F0"], seed=851),
              P("dot", 50, "rise", t=[.1, 1], life=.5, speed=.6, sway=1, size=[.005, .012], colors=["#FFE9A8"], seed=852)],
   dur=1500, keywords=["fairy dust", "disappear", "enchanted", "princess", "tinker", "poof"])

# ================================ COMBO ================================
# Campfire glow: cosy fireside - warm flickering firelight from below, a soft orange glow breathing on the picture, embers drifting up.
#   (Replaces "Cracked Screen", whose full-screen glass shader measured 22 ms preview / 45 ms 1080p on the Galaxy A06 - too slow.)
fx("campfire_glow", "Campfire Glow", "combo", "light", ["campfire", "fire", "cosy", "embers", "warm"],
   {"tint": [[0, .32]], "leak": [[0, .55]], "vignette": [[0, .55]], "bloom": [[0, .15]]},
   waves=[w("tint", .12, 7, "noise", phase=1), w("leak", .3, 5, "noise", phase=3), w("glow", .12, 6, "noise", phase=5)],
   tintColor="#FF8A3D", overlay=[O("leak", path=[[.5, 1.05], [.5, 1.05]], color="#FF7A2E"), O("vignette")],
   particles=[P("dot", 45, "rise", period=2.2, speed=.9, sway=2, size=[.006, .014], colors=["#FFB347", "#FF7A2E", "#FFE08A"], seed=861),
              P("sparkle", 8, "rise", period=2.8, speed=.7, sway=1.5, size=[.02, .035], opacity=.8, colors=["#FFD27A"], grow="twinkle", seed=862)],
   seed=86, keywords=["bonfire", "camping", "fireplace", "winter night", "story time", "marshmallow", "cozy"])

# Power surge: electric sparks crawl around the edges, the picture pulses with cyan power and twitches on each surge.
fx("power_surge", "Power Surge", "combo", "glitch", ["electric", "power", "surge", "sparks", "energy"],
   {"tint": [[0, .35]], "vignette": [[0, .6]]},
   waves=[w("tint", .3, 4, "pulse"), w("glow", .22, 4, "pulse"), w("glitch", .35, 4, "pulse"), w("tx", .006, 12, "noise", phase=4)],
   tintColor="#4FE3FF", overlay=[O("vignette")],
   particles=[P("sparkle", 44, "edge", period=.6, speed=-.5, size=[.05, .09], colors=["#BFFBFF", "#FFFFFF"], seed=871),
              P("dot", 60, "edge", period=.4, speed=-.9, size=[.008, .016], colors=["#7FF6FF"], seed=872)],
   seed=87, keywords=["electricity", "lightning", "charged", "superpower", "sci-fi", "voltage", "gaming"])

# Angel halo: soft heavenly light - a ring of glints circles above like a halo, warm rays fall from the top, the picture floats.
fx("angel_halo", "Angel Halo", "combo", "light", ["angel", "halo", "heaven", "holy", "glow"],
   {"flare": [[0, .2]], "bloom": [[0, .2]], "tint": [[0, .2]]}, waves=[w("flare", .06, 1, "sin"), w("ty", .01, 1, "sin"), w("bloom", .1, 2, "sin")],
   tintColor="#FFE6B0", overlay=[O("rays", path=[[.5, -.1], [.5, -.1]], color="#FFF1CC")],
   particles=[P("sparkle", 34, "orbit", at=[.5, .2], period=2, radius=.15, turns=1, size=[.05, .085], colors=["#FFC94A", "#FFE08A"], grow="twinkle", seed=881),
              P("dot", 24, "float", period=4, speed=.4, size=[.008, .018], opacity=.7, colors=["#FFF1CC"], grow="twinkle", seed=882)],
   seed=88, keywords=["heavenly", "blessed", "divine", "church", "bible", "peaceful", "dreamy"])

# Night vision: military night-vision goggles - green phosphor, scan lines, sensor grain, dark scope edges and a handheld drift.
fx("night_vision", "Night Vision", "combo", "light", ["night vision", "green", "military", "spy", "goggles"],
   {"tint": [[0, 1]], "scan": [[0, .35]], "vignette": [[0, 1]], "bloom": [[0, .3]]},
   waves=[w("glitch", .15, 2, "pulse"), w("tx", .005, 3, "noise", phase=2), w("ty", .004, 3, "noise", phase=6)], tintColor="#2BFF55", overlay=[O("vignette")],
   particles=[P("dot", 60, "float", period=.15, speed=0, size=[.003, .007], opacity=.6, colors=["#D8FFE0"], grow="none", seed=891)],
   seed=89, keywords=["nvg", "surveillance", "ghost hunt", "camera", "dark", "tactical", "found footage"])

# Sakura breeze: cherry blossom petals drift across on a spring breeze, soft pink glow, the picture sways gently.
fx("sakura_breeze", "Sakura Breeze", "combo", "particles", ["sakura", "cherry blossom", "spring", "petals", "pink"],
   {"tint": [[0, .2]], "bloom": [[0, .2]], "leak": [[0, .25]]}, waves=[w("rot", 1.2, 1, "sin"), w("tx", .008, 1, "sin", phase=.25)],
   tintColor="#FFC0D9", overlay=[O("leak", path=[[.1, .1], [.1, .1]], color="#FFB3CF")],
   particles=[P("petal", 30, "sweep", period=3, spin=220, size=[.03, .05], opacity=.9, colors=["#FFC6DA", "#FF9EC2", "#FFFFFF"], seed=901)],
   seed=90, keywords=["japan", "hanami", "blossom", "romantic", "garden", "spring time", "anime"])

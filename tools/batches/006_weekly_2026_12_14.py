"""Batch 006 - Weekly pack 2026-12-14 (Monday routine): 11 new effect animations for everyone (cinematic, action, horror, romance,
weather, retro film, 3D). Same KINDS of moves that trend in top editors this season (velocity whip, lightning strike, paparazzi flash,
impact shockwave, disintegrate, film reel, rainy window...) but our own names, choreography and code: every look is drawn by the app's
own fx.glsl building blocks (no downloaded assets). Engine features only (renderers 4-6). CORE = True: bundled offline in v0.7.7."""
from dsl import *
CORE = True
ADDED = "2026-12-14"
FI = lambda t=.2, e="outQuad": k((0, 0), (t, 1), e=e)
SW = lambda a=0, b=.85: kk((0, -1, "hold"), (a, -.35, "linear"), (b, 1.35, "hold"), (1, -1))

# ---------------- IN ----------------
# 1. Lightning: two strobing white flashes in a dark blue storm, light rays from the sky, sparks and rain; colour floods back after the strike.
fx("thunder_strike", "Thunder Strike", "in", "light", ["lightning", "thunder", "storm", "strike", "epic"],
   {"alpha": kk((0, 0, "hold"), (.07, 1, "hold"), (.13, .05, "hold"), (.2, 1, "hold"), (.26, .2, "hold"), (.33, 1, "linear"), (1, 1)),
    "glow": kk((0, 0, "linear"), (.07, .55, "outQuad"), (.18, .05, "linear"), (.2, .5, "outQuad"), (.42, 0)),
    "gray": kk((0, 1, "linear"), (.38, .9, "inOutSine"), (.85, 0)), "tint": kk((0, .65, "linear"), (.35, .5, "inOutSine"), (.9, 0)),
    "bloom": kk((0, .7, "linear"), (.3, .5, "outQuad"), (.8, 0)), "flare": kk((0, 0, "linear"), (.07, .75, "outQuad"), (.3, .45, "inOutSine"), (.7, 0)),
    "rgb": kk((0, .7, "linear"), (.3, .4, "outQuad"), (.6, 0)), "s": kk((0, 1.14, "linear"), (.2, 1.08, "outCubic"), (1, 1))},
   waves=[w("tx", .025, 22, "noise", "fadeOut", 3), w("ty", .02, 19, "noise", "fadeOut", 7)],
   overlay=[O("rays", path=[[.42, -.05], [.5, .05]], color="#C9DBFF")], tintColor="#3B5BA8",
   props=[Prop("cracks", pad=[0, 0, 0, 0], seed=17,       # forked electric discharge from the sky, lit only while the flashes fire
               tracks={"p0": kk((0, 0, "linear"), (.06, .2, "outCubic"), (.22, 1)), "p1": kk((0, 0, "linear"), (.06, 0, "inOutSine"), (.3, 1)), "p2": [[0, .12]], "p3": [[0, 1.12]],
                       "alpha": kk((0, 0, "hold"), (.06, 1, "linear"), (.12, .15, "hold"), (.19, 1, "linear"), (.27, .3, "inQuad"), (.4, 0))})],
   particles=[P("dot", 60, "rain", t=[0, .95], life=.3, speed=1.8, size=[.006, .011], stretch=10, upright=True, opacity=.5, colors=["#CFE0FF", "#9FB8E8"], seed=601),
              P("sparkle", 22, "burst", at=[.5, .08], t=[.18, .55], life=.8, speed=.9, gravity=.8, size=[.03, .07], colors=["#FFFFFF", "#BFD7FF"], seed=602)],
   seed=61, dur=1400, trending=True, keywords=["bolt", "zeus", "power", "action", "dramatic", "weather", "cinematic"])

# 2. Velocity whip: the trend-favourite whip pan - the picture slams in from off-frame with zoom blur, RGB split and a ghost trail,
#    overshoots, settles with a flash and a gleam sweeping across.
fx("velocity_whip", "Velocity Whip", "in", "vibration", ["velocity", "whip", "speed", "pan", "beat"],
   {"tx": kk((0, -1.25, "outExpo"), (.5, .025, "inOutSine"), (.75, 0)), "rot": kk((0, -14, "outExpo"), (.5, 1.6, "inOutSine"), (.8, 0)),
    "s": kk((0, 1.4, "outExpo"), (.5, 1.03, "outBack"), (1, 1)), "zoomblur": k((0, 1), (.5, 0), e="outCubic"), "rgb": k((0, 1), (.55, 0), e="outCubic"),
    "clone": [[0, 1]], "cloneA": kk((0, .85, "linear"), (.45, .5, "outQuad"), (.7, 0)),
    "glow": kk((0, 0, "linear"), (.42, 0, "outQuad"), (.5, .35, "outQuad"), (.72, 0)), "sweep": SW(.48, .95), "alpha": FI(.05)},
   clones=dict(n=4, mode="trail", lag=.05), sweepColor="#FFFFFF",
   particles=[P("dot", 50, "sweep", t=[0, .6], life=.35, size=[.006, .014], opacity=.8, colors=["#FFFFFF", "#DDE8FF"], seed=611)],
   seed=62, dur=1000, trending=True, keywords=["whip pan", "speed ramp", "fast", "transition", "dance", "sports", "edit"])

# 3. Paparazzi: black-and-white frame, camera flashes pop at different spots (glints + lens flares), glitter falls, colour arrives.
fx("red_carpet", "Red Carpet Flash", "in", "light", ["paparazzi", "red carpet", "camera", "flash", "glam"],
   {"gray": kk((0, 1, "linear"), (.55, .85, "inOutSine"), (.92, 0)),
    "glow": kk((0, 0, "linear"), (.08, .8, "outQuad"), (.16, .05, "linear"), (.3, .7, "outQuad"), (.38, .05, "linear"), (.52, .6, "outQuad"), (.62, 0, "linear"), (1, 0)),
    "flare": kk((0, 0, "linear"), (.08, .55, "outQuad"), (.2, .15, "linear"), (.3, .5, "outQuad"), (.5, .25, "linear"), (.55, .45, "outQuad"), (.85, 0)),
    "vignette": kk((0, .9, "linear"), (.5, .6, "inOutSine"), (.95, 0)), "s": k((0, 1.1), (1, 1), e="outCubic"), "alpha": FI(.08)},
   overlay=[O("flare", path=[[.12, .1], [.88, .14]], color="#FFF6E0"), O("vignette")],
   particles=[P("sparkle", 14, "float", t=[0, .78], life=.16, size=[.18, .32], colors=["#FFFFFF", "#FFF4D6"], grow="twinkle", seed=621),
              P("dot", 14, "float", t=[0, .78], life=.16, size=[.16, .26], opacity=.35, colors=["#FFFFFF"], grow="twinkle", seed=621),
              P("dot", 40, "rain", t=[.1, 1], life=.6, speed=.5, sway=1, size=[.006, .014], colors=["#F2C14E", "#FFE9A8", "#FFFFFF"], grow="twinkle", seed=622)],
   seed=63, dur=1500, keywords=["celebrity", "premiere", "fashion", "photoshoot", "star", "vip", "award"])

# 4. Horror: a dead-light flicker in blood-red murk, a shaking double image (ghost twin) and creeping mist that fades as the picture steadies.
fx("haunted_flicker", "Haunted Flicker", "in", "glitch", ["horror", "haunted", "ghost", "creepy", "flicker"],
   {"alpha": kk((0, 0, "hold"), (.06, .8, "hold"), (.11, .05, "hold"), (.2, 1, "hold"), (.25, .15, "hold"), (.32, .9, "hold"), (.36, .35, "hold"), (.42, 1, "linear"), (1, 1)),
    "gray": kk((0, .9, "linear"), (.55, .7, "inOutSine"), (1, 0)), "tint": kk((0, .55, "linear"), (.55, .45, "inOutSine"), (1, 0)), "rgb": kk((0, .5, "linear"), (.5, .3, "inOutSine"), (.9, 0)),
    "glitch": kk((0, .45, "linear"), (.45, .25, "outQuad"), (.85, 0)), "vignette": kk((0, .75, "linear"), (.5, .6, "inOutSine"), (1, 0)),
    "clone": kk((0, 1, "linear"), (.6, .6, "inOutSine"), (1, 0)), "cloneA": kk((0, .7, "linear"), (.55, .45, "inOutSine"), (1, 0)),
    "s": k((0, 1.06), (1, 1), e="inOutSine")},
   waves=[w("tx", .018, 14, "noise", "fadeOut", 5), w("rot", 1.5, 9, "noise", "fadeOut", 2)],
   clones=dict(n=2, mode="twin", d=[.045, .01], front=True), tintColor="#C4182E", overlay=[O("vignette")],
   particles=[P("smoke", 9, "rise", t=[0, 1], life=.9, speed=.45, sway=1.2, size=[.35, .6], opacity=.35, colors=["#4A3A40", "#2E2228"], seed=631)],
   seed=64, dur=1600, keywords=["scary", "halloween", "spooky", "nightmare", "thriller", "paranormal", "dark"])

# 5. Impact: the picture falls from above the camera, slams down, a shockwave ripples out with expanding rings, dust and a heavy shake.
fx("shockwave_slam", "Shockwave Slam", "in", "vibration", ["shockwave", "slam", "impact", "hit", "landing"],
   {"s": kk((0, 2, "inCubic"), (.2, .93, "outBack"), (.45, 1)), "alpha": k((0, 0), (.06, 1), e="linear"),
    "zoomblur": kk((0, .9, "linear"), (.19, .4, "linear"), (.21, 0)),
    "ripple": kk((0, 0, "hold"), (.2, 1.1, "outCubic"), (.8, 0)), "glow": kk((0, 0, "hold"), (.2, .65, "outQuad"), (.42, 0))},
   waves=[w("tx", .03, 24, "noise", "fadeOut", 8), w("ty", .035, 21, "noise", "fadeOut", 9)],
   particles=[P("ring", 2, "burst", at=[.5, .5], t=[.19, .75], life=1, speed=0, size=[.9, 1.7], grow="expand", opacity=.4, colors=["#FFFFFF"], seed=641),
              P("dot", 46, "burst", at=[.5, .95], t=[.19, .55], life=.9, speed=.6, gravity=.7, size=[.01, .028], colors=["#CDBB9E", "#8F7F6A", "#E8DCC4"], seed=642)],
   seed=65, dur=1300, trending=True, keywords=["superhero landing", "boom", "earthquake", "punch", "action", "drop", "bass"])

# 6. Romance: soft-focus candlelight - warm bokeh lights and little hearts drift up, a glowing light leak, the picture comes into focus.
fx("candle_bokeh", "Candlelight Bokeh", "in", "light", ["romance", "candle", "bokeh", "love", "warm"],
   {"blur": k((0, 1), (.75, 0), e="outCubic"), "tint": k((0, .5), (1, 0), e="inOutSine"), "bloom": kk((0, .55, "linear"), (.6, .2, "outQuad"), (1, 0)),
    "leak": kk((0, .9, "linear"), (.55, .45, "inOutSine"), (1, 0)), "alpha": FI(.35, "inOutSine"), "s": k((0, 1.07), (1, 1), e="outCubic")},
   overlay=[O("leak", path=[[.12, .88], [.3, .72]], color="#FF8A5C")], tintColor="#FF9A6B",
   particles=[P("dot", 26, "rise", t=[0, 1], life=.8, speed=.45, sway=.8, size=[.05, .11], opacity=.45, colors=["#FFC38A", "#FF9FB0", "#FFE6B5"], seed=651),
              P("heart", 9, "rise", t=[.15, 1], life=.7, speed=.6, sway=1.4, spin=40, size=[.03, .055], opacity=.85, colors=["#FF5C8A", "#FF9EBB"], seed=652)],
   seed=66, dur=1600, keywords=["valentine", "wedding", "date night", "couple", "anniversary", "romantic", "cozy"])

# ---------------- OUT ----------------
# 7. Domino topple: the picture is cut into six standing tiles that tip over backwards one after another, left to right, raising dust.
fx("domino_topple", "Domino Topple", "out", "3d", ["domino", "topple", "fall", "tiles", "chain"],
   {"glow": k((0, 0), (1, 0))}, split=dict(type="grid", cols=6, rows=1), stagger=dict(order="lr", spread=.6),
   piece=dict(tracks={"rx": k((0, 0), (1, -96), e="inQuad"), "ty": kk((0, 0, "linear"), (.5, 0, "inQuad"), (1, .06)),
                      "alpha": kk((0, 1, "linear"), (.75, 1, "inQuad"), (1, 0))}, pivot="bottom"),
   particles=[P("dot", 36, "burst", at=[.5, .97], t=[.3, 1], life=.6, speed=.35, gravity=.4, size=[.01, .022], colors=["#BFAF95", "#8C7D68"], seed=661)],
   seed=67, dur=1500, keywords=["chain reaction", "knock over", "dominoes", "fall down", "blocks"])

# 8. Dust drift: the picture greys and disintegrates into drifting ash that the wind carries off to the right.
fx("dust_drift", "Dust Drift", "out", "particles", ["dust", "disintegrate", "ash", "vanish", "snap"],
   {"gray": k((0, 0), (.5, .6), e="inOutSine"), "tint": k((0, 0), (1, .35)), "dissolve": kk((0, 0, "linear"), (.3, 0, "inQuad"), (1, .55))},
   split=dict(type="grid", cols=8, rows=8), stagger=dict(order="random", spread=.75), seed=68, edgeColor="#C98B4E", tintColor="#5A4A3E",
   piece=dict(tracks={"tx": k((0, 0), (1, .55), e="inQuad"), "ty": k((0, 0), (1, -.22), e="inQuad"), "s": k((0, 1), (1, .35), e="inQuad"),
                      "jitter": k((0, 0), (1, .5), e="inQuad"), "spin": k((0, 0), (1, 140), e="inQuad"), "rx": k((0, 0), (1, 60), e="inQuad"),
                      "alpha": kk((0, 1, "linear"), (.5, 1, "inQuad"), (1, 0))}, alt=["rx"]),
   particles=[P("dot", 150, "sweep", t=[.05, 1], life=.55, size=[.006, .016], opacity=.85, colors=["#6B5B4E", "#A08C78", "#3E352F", "#C98B4E"], seed=671),
              P("smoke", 6, "sweep", t=[.25, 1], life=.7, size=[.25, .4], opacity=.2, colors=["#7A6A5C"], seed=672)],
   dur=1700, keywords=["thanos", "disappear", "fade to dust", "sand", "wind", "dramatic", "cinematic"])

# 9. Blast radius: an explosion flash, then the picture bursts into 64 tiles that fly at the camera, spinning, with embers.
fx("blast_radius", "Blast Radius", "out", "3d", ["explosion", "blast", "burst", "tiles", "action"],
   {"glow": kk((0, 0, "linear"), (.08, .55, "outQuad"), (.3, 0)), "tint": kk((0, 0, "linear"), (.1, .5, "outQuad"), (.6, .25)),
    "bloom": kk((0, 0, "linear"), (.1, 1.2, "outQuad"), (.7, 0)), "flare": kk((0, 0, "linear"), (.06, 1, "outQuad"), (.55, .7, "inOutSine"), (1, 0))},
   overlay=[O("flare", behind=True, path=[[.5, .5], [.5, .5]], color="#FF9A3C"), O("rays", behind=True, path=[[.5, .5], [.5, .5]], color="#FFC46B")],
   split=dict(type="grid", cols=8, rows=8), stagger=dict(order="center", spread=.35), tintColor="#FF8A3D",
   piece=dict(tracks={"burst": k((0, 0), (1, 2.2), e="outQuad"), "s": k((0, 1), (1, 1.8), e="inQuad"), "spin": k((0, 0), (1, 220), e="outQuad"),
                      "rx": k((0, 0), (1, 80), e="inQuad"), "alpha": kk((0, 1, "linear"), (.7, 1, "inQuad"), (1, 0))}, alt=["rx"]),
   particles=[P("dot", 70, "burst", at=[.5, .5], t=[.04, .6], life=.8, speed=.9, gravity=.3, size=[.01, .024], colors=["#FFD27A", "#FF8A3D", "#FF5A2B"], seed=681),
              P("smoke", 7, "burst", at=[.5, .5], t=[.05, .9], life=.9, speed=.35, size=[.3, .55], opacity=.22, colors=["#6A5A54"], seed=682)],
   seed=69, dur=1300, keywords=["boom", "explode", "kaboom", "detonate", "game", "epic", "movie"])

# ---------------- COMBO ----------------
# 10. Old film reel: sepia silver-screen look with gate weave, projector flicker, dust specks, scan grain and a breathing warm leak.
fx("old_film_reel", "Old Film Reel", "combo", "scenes", ["film", "reel", "vintage", "sepia", "projector"],
   {"gray": [[0, .85]], "tint": [[0, .45]], "scan": [[0, .12]], "vignette": [[0, .85]], "leak": [[0, .25]], "s": [[0, 1.03]]},
   waves=[w("ty", .006, 7, "noise", phase=3), w("tx", .003, 5, "noise", phase=8), w("alpha", .07, 11, "noise", phase=2), w("leak", .2, 2, "sin")],
   overlay=[O("leak", path=[[.92, .08], [.92, .08]], color="#FFB060"), O("vignette")], tintColor="#B8925A",
   particles=[P("dot", 16, "float", period=.25, speed=0, size=[.004, .012], opacity=.75, colors=["#2A2118", "#F5E9D0"], grow="none", seed=691),
              P("drop", 3, "float", period=.5, speed=0, size=[.015, .03], opacity=.35, colors=["#2A2118"], grow="none", seed=692)],
   seed=70, keywords=["silent movie", "1920s", "cinema", "old movie", "retro", "nostalgia", "black and white"])

# 11. Rainy window: moody blue rain night - streaking rain, droplets on the glass, a gentle watery wobble and a faint lightning breath.
fx("rainy_window", "Rainy Window", "combo", "particles", ["rain", "window", "moody", "night", "blue"],
   {"tint": [[0, .38]], "gray": [[0, .2]], "wave": [[0, .06]], "vignette": [[0, .65]], "bloom": [[0, .12]]},
   waves=[w("glow", .18, 1, "pulse", phase=.35), w("s", .01, 1, "sin")], tintColor="#4E6E9E", overlay=[O("vignette")],
   particles=[P("dot", 80, "rain", period=.55, speed=1.7, size=[.006, .011], stretch=9, upright=True, opacity=.45, colors=["#E6F0FF", "#BCD3F2"], grow="none", seed=6101),
              P("drop", 10, "float", period=4, speed=-.6, size=[.03, .05], upright=True, opacity=.4, colors=["#DCEBFF"], seed=6103),
              P("bubble", 18, "float", period=3.5, speed=.25, size=[.04, .08], opacity=.5, colors=["#E8F2FF"], grow="twinkle", seed=6102)],
   seed=71, keywords=["rainy day", "sad", "lofi", "storm", "cozy", "melancholy", "cinematic", "weather"])

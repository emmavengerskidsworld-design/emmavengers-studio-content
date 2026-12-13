"""Batch 005 - New Pack (2026-12-13): 30+ brand-new effect animations, each a different silhouette, choreography and look.
Engine features only (renderers 4-6), so the app's shader and Kotlin port draw them as-is. CORE = True: bundled offline and in the catalog."""
from dsl import *
CORE = True
ADDED = "2026-12-13"
FI = lambda t=.2, e="outQuad": k((0, 0), (t, 1), e=e)
SW = lambda a=0, b=.85: kk((0, -1, "hold"), (a, -.35, "linear"), (b, 1.35, "hold"), (1, -1))
RB = ["#FF5C7A", "#FFD54A", "#4FC3F7", "#7CE37C", "#B388FF"]

# ---------------- IN ----------------
fx("tile_rain", "Tile Rain", "in", "3d", ["tiles", "rain", "drop", "mosaic", "bounce"],
   {"alpha": FI(.05)}, split=dict(type="grid", cols=5, rows=5), stagger=dict(order="tb", spread=.6),
   piece=dict(tracks={"ty": k((0, -1.6), (1, 0), e="outBounce"), "rot": k((0, 25), (1, 0), e="outCubic")}, alt=["rot"]), dur=1400, kids=True,
   keywords=["falling tiles", "blocks", "tetris", "build"])
fx("crystal_rebuild", "Crystal Rebuild", "in", "particles", ["crystal", "rebuild", "shards", "glass", "reverse"],
   {"glow": kk((0, .5, "linear"), (.7, .15, "outQuad"), (1, 0))}, split=dict(type="shards", cols=3, rows=4, seed=21), stagger=dict(order="edges", spread=.5), seed=21,
   piece=dict(tracks={"rx": k((0, 160), (1, 0), e="outCubic"), "ry": k((0, -120), (1, 0), e="outCubic"), "ty": k((0, .9), (1, 0), e="outCubic"), "alpha": FI(.25)}, rim=.08),
   particles=[P("sparkle", 24, "float", t=[.3, 1], life=.5, size=[.03, .06], colors=["#E8F6FF", "#FFFFFF"], grow="twinkle", seed=22)], dur=1400,
   keywords=["ice", "diamond", "reassemble", "frozen"])
fx("pizza_party", "Pizza Party", "in", "kids", ["pizza", "slices", "party", "pie", "fly"],
   {"s": k((0, .9), (1, 1), e="outCubic")}, split=dict(type="pie", n=6), stagger=dict(order="index", spread=.55),
   piece=dict(tracks={"burst": k((0, 2.6), (1, 0), e="outBack"), "spin": k((0, -90), (1, 0), e="outCubic"), "alpha": FI(.15)}),
   kids=True, dur=1300, keywords=["slices", "food", "wheel", "fun"])
fx("zip_up", "Zip Up", "in", "mask", ["zip", "zipper", "teeth", "close", "jacket"],
   {"glow": k((0, .25), (.6, 0))}, split=dict(type="zag", teeth=16, amp=.03), stagger=dict(order="index", spread=.25),
   piece=dict(tracks={"ty": k((0, 1.15), (1, 0), e="outExpo")}, alt=["ty"]), dur=1000, keywords=["zipper", "seam", "join", "clothes"])
fx("hologram_boot", "Hologram Boot", "in", "glitch", ["hologram", "boot", "scan", "sci-fi", "cyan"],
   {"scan": k((0, 1), (1, 0), e="inQuad"), "tint": k((0, .8), (1, 0), e="inQuad"), "sweep": SW(.05, .8), "sy": kk((0, .02, "outExpo"), (.3, 1, "linear"), (1, 1)),
    "glitch": kk((0, .6, "linear"), (.45, .2, "outQuad"), (1, 0)), "alpha": kk((0, 0, "hold"), (.1, .7, "hold"), (.16, .3, "hold"), (.22, 1, "linear"), (1, 1))},
   tintColor="#3DE8FF", sweepColor="#BFFBFF", seed=6, dur=1300, keywords=["star wars", "projection", "future", "tech"])
fx("bubble_bath", "Bubble Bath", "in", "kids", ["bubbles", "bath", "soap", "foam", "rise"],
   {"wave": k((0, .9), (1, 0), e="outCubic"), "tint": k((0, .35), (1, 0)), "alpha": FI(.35, "inOutSine"), "ty": k((0, .12), (1, 0), e="outCubic")},
   particles=[P("bubble", 34, "rise", t=[0, .95], life=.7, speed=1, sway=1.2, size=[.05, .12], opacity=.9, colors=["#DFF6FF", "#FFE3F6", "#FFFFFF"], seed=201)],
   tintColor="#BDE7FF", kids=True, dur=1400, keywords=["foam", "bath time", "soap bubbles", "clean"])
fx("comic_pow", "Comic Pow", "in", "kids", ["comic", "pow", "superhero", "panel", "punch"],
   {"mask": kk((0, 0, "outBack"), (.35, .7, "linear"), (.55, .7, "inCubic"), (1, 1)), "frame": kk((0, 1, "linear"), (.55, 1, "inQuad"), (1, 0)),
    "rot": kk((0, -14, "outBack"), (.35, -4, "inOutCubic"), (1, 0)), "tint": kk((0, .55, "linear"), (.3, .3, "outQuad"), (1, 0))},
   mask=dict(shape="rounded", color="#111111", width=.06), tintColor="#FFE14A",
   particles=[P("star", 16, "burst", t=[.05, .7], life=1, speed=.7, spin=300, size=[.05, .09], colors=["#FF3B3B", "#FFE14A", "#2F80FF"], seed=211)],
   kids=True, dur=1200, keywords=["superhero", "cartoon", "bam", "action"])
fx("neon_sign", "Neon Sign", "in", "light", ["neon", "sign", "flicker", "glow", "night"],
   {"alpha": kk((0, 0, "hold"), (.12, 1, "hold"), (.18, 0, "hold"), (.3, 1, "hold"), (.36, .2, "hold"), (.46, 1, "linear"), (1, 1)),
    "bloom": kk((0, 1.4, "linear"), (.5, 1, "inOutSine"), (1, 0)), "frame": kk((0, 1, "linear"), (.7, 1, "inQuad"), (1, 0)), "mask": [[0, 1]],
    "tint": kk((0, .4, "linear"), (.6, .3, "inQuad"), (1, 0))},
   mask=dict(shape="rounded", color="#FF4FD8", width=.03), tintColor="#FF4FD8", dur=1300, keywords=["bar sign", "electric", "pink glow", "vegas"])
fx("ink_splash", "Ink Splash", "in", "scenes", ["ink", "splash", "paint", "bleed", "artsy"],
   {"dissolve": k((0, 1), (.9, 0), e="outCubic"), "gray": k((0, 1), (.9, 0), e="inOutSine"), "tint": k((0, .5), (1, 0))},
   edgeColor="#142850", tintColor="#2A3F7A", seed=14, dur=1400, keywords=["watercolour", "painting", "art", "brush"])
fx("frozen_thaw", "Frozen Thaw", "in", "light", ["ice", "frozen", "thaw", "winter", "melt"],
   {"dissolve": k((0, 1), (.8, 0), e="inOutSine"), "tint": k((0, .7), (1, 0), e="inQuad"), "bloom": kk((0, 1, "linear"), (.6, .4, "outQuad"), (1, 0)), "s": k((0, 1.05), (1, 1))},
   edgeColor="#BFF4FF", tintColor="#A8E6FF", seed=31,
   particles=[P("sparkle", 30, "float", t=[0, .9], life=.5, size=[.02, .05], colors=["#FFFFFF", "#CFF6FF"], grow="twinkle", seed=32)],
   kids=True, dur=1500, keywords=["snow queen", "ice magic", "frost", "cold"])
fx("hanging_sign", "Hanging Sign", "in", "3d", ["sign", "hang", "swing", "pendulum", "shop"],
   {"ty": kk((0, -1.1, "outBounce"), (.4, 0, "linear"), (1, 0))},
   piece=dict(tracks={"rot": kk((0, 0, "linear"), (.35, 0, "outQuad"), (.5, 14, "inOutSine"), (.65, -8, "inOutSine"), (.8, 4, "inOutSine"), (1, 0)),
                      "rx": kk((0, 30, "outCubic"), (.45, 0, "inOutSine"), (.6, 10, "inOutSine"), (1, 0))}, pivot="top"),
   dur=1500, keywords=["shop sign", "swing", "dangle", "board"])
fx("accordion_fold", "Accordion Fold", "in", "3d", ["accordion", "fold", "zigzag", "paper", "unfold"],
   {"sx": k((0, .2), (1, 1), e="outCubic"), "alpha": FI(.1)}, split=dict(type="grid", cols=6, rows=1),
   piece=dict(tracks={"ry": k((0, 75), (1, 0), e="outCubic")}, alt=["ry"]), dur=1200, keywords=["fan fold", "brochure", "folding", "map"])
fx("flip_strips", "Flip Strips", "in", "3d", ["strips", "flip", "rows", "board", "split-flap"],
   {"alpha": FI(.05)}, split=dict(type="grid", cols=1, rows=6), stagger=dict(order="tb", spread=.6),
   piece=dict(tracks={"rx": k((0, -180), (1, 0), e="outCubic")}), dur=1300, keywords=["split flap", "departure board", "airport", "flip board"])
fx("autumn_leaves", "Autumn Leaves", "in", "particles", ["autumn", "leaves", "fall", "breeze", "orange"],
   {"tx": k((0, -.15), (1, 0), e="outCubic"), "rot": k((0, -8), (1, 0), e="outCubic"), "alpha": FI(.4, "inOutSine"), "tint": k((0, .4), (1, 0))},
   particles=[P("petal", 36, "sweep", t=[0, .9], life=.8, speed=.8, spin=360, size=[.04, .08], colors=["#E8742A", "#F2B134", "#B8471E", "#8C5A2B"], seed=241)],
   tintColor="#F2A541", dur=1400, keywords=["fall", "leaf", "wind", "season"])
fx("winter_wonder", "Winter Wonder", "in", "particles", ["snow", "winter", "wonderland", "christmas", "frost"],
   {"tint": k((0, .6), (1, 0), e="inOutSine"), "bloom": k((0, .8), (1, 0)), "blur": k((0, .7), (.8, 0)), "s": k((0, 1.1), (1, 1), e="outCubic")},
   particles=[P("dot", 90, "rain", t=[0, .85], life=.6, speed=.7, sway=1.4, size=[.008, .022], colors=["#FFFFFF", "#EAF4FF"], seed=251),
              P("flower", 8, "rain", t=[0, .7], life=.6, speed=.6, spin=120, size=[.04, .06], colors=["#FFFFFF", "#DDEEFF"], seed=252)],
   tintColor="#CFE8FF", dur=1500, keywords=["snowflakes", "xmas", "december", "holiday"])
fx("fireworks", "Fireworks", "in", "particles", ["fireworks", "party", "new year", "celebrate", "night"],
   {"alpha": kk((0, 0, "linear"), (.35, 0, "inOutSine"), (.8, 1, "linear"), (1, 1)), "glow": kk((0, 0, "linear"), (.4, .3, "outQuad"), (1, 0))},
   particles=[P("ring", 3, "burst", at=[.3, .3], t=[0, .5], life=.8, speed=.0, size=[.25, .4], grow="expand", colors=["#FFD54A"], seed=261),
              P("sparkle", 30, "burst", at=[.3, .3], t=[0, .2], life=.9, speed=.5, gravity=.3, size=[.03, .06], colors=["#FFD54A", "#FFFFFF"], seed=262),
              P("sparkle", 30, "burst", at=[.72, .25], t=[.2, .4], life=.9, speed=.5, gravity=.3, size=[.03, .06], colors=["#FF5CA8", "#FFFFFF"], seed=263),
              P("sparkle", 30, "burst", at=[.5, .55], t=[.4, .6], life=.8, speed=.55, gravity=.3, size=[.03, .06], colors=["#4FC3F7", "#FFFFFF"], seed=264),
              P("dot", 60, "burst", at=[.5, .55], t=[.4, .6], life=.7, speed=.7, gravity=.4, size=[.008, .016], colors=["#B388FF", "#7CE37C"], seed=265)],
   dur=1600, trending=True, keywords=["new year", "4th of july", "diwali", "eid", "sky"])
fx("hyperspace", "Hyperspace", "in", "glitch", ["hyperspace", "warp", "stars", "speed", "space"],
   {"zoomblur": k((0, 1), (.7, 0), e="outCubic"), "s": k((0, 2.6), (1, 1), e="outExpo"), "glow": kk((0, 1, "linear"), (.25, .5, "outQuad"), (1, 0)), "tint": k((0, .5), (1, 0)), "alpha": FI(.12)},
   tintColor="#9FB8FF",
   particles=[P("dot", 70, "burst", t=[0, .6], life=.5, speed=1.4, size=[.006, .014], colors=["#FFFFFF", "#CFE0FF"], seed=271)],
   dur=1100, keywords=["light speed", "jump", "galaxy", "rocket"])
fx("dice_tumble", "Dice Tumble", "in", "kids", ["dice", "tumble", "roll", "game", "bounce"],
   {"ty": kk((0, -.9, "inQuad"), (.4, 0, "outQuad"), (.55, -.15, "inQuad"), (.7, 0, "outQuad"), (.8, -.04, "inQuad"), (.9, 0)), "s": k((0, .55), (.7, 1), e="outCubic")},
   piece=dict(tracks={"rx": k((0, 270), (.75, 0), e="outCubic"), "ry": k((0, -180), (.75, 0), e="outCubic"), "rot": k((0, 40), (.75, 0), e="outCubic")}),
   kids=True, dur=1400, keywords=["board game", "luck", "roll", "cube"])
fx("bubble_gum", "Bubble Gum", "in", "kids", ["bubble gum", "inflate", "pinch", "stretchy", "pop"],
   {"pinch": kk((0, -1.6, "outElastic"), (1, 0)), "s": kk((0, .3, "outElastic"), (1, 1)), "tint": k((0, .5), (.7, 0)), "alpha": FI(.12)},
   tintColor="#FF9ECF", kids=True, dur=1300, keywords=["inflate", "balloon", "squishy", "chewing gum"])
fx("flag_wave", "Flag Wave", "in", "scenes", ["flag", "wave", "wind", "cloth", "ripple"],
   {"wave": k((0, 2), (1, 0), e="outCubic"), "ry": k((0, -40), (1, 0), e="outCubic"), "tx": k((0, -.3), (1, 0), e="outCubic"), "alpha": FI(.2)},
   anchor=[-.5, 0], dur=1400, keywords=["banner", "cloth", "silk", "national day"])
fx("kaleidoscope", "Kaleidoscope", "in", "mask", ["kaleidoscope", "mirror", "radial", "magic", "trippy"],
   {"clone": kk((0, 1.3, "outCubic"), (1, 0)), "cloneA": kk((0, .9, "linear"), (.75, .6, "outQuad"), (1, 0)), "rot": k((0, 120), (1, 0), e="outCubic"),
    "s": k((0, .4), (1, 1), e="outCubic"), "alpha": FI(.15)},
   clones=dict(n=6, mode="radial", scale=.5, spin=1), dur=1300, keywords=["mandala", "psychedelic", "pattern", "symmetry"])
fx("scratch_card", "Scratch Card", "in", "scenes", ["scratch", "card", "lottery", "reveal", "silver"],
   {"dissolve": k((0, 1), (.9, 0), e="linear"), "sweep": SW(.6, 1)}, edgeColor="#C8CCD4", sweepColor="#FFFFFF", seed=77,
   particles=[P("dot", 40, "float", t=[0, .9], life=.4, speed=.4, size=[.006, .014], colors=["#C8CCD4", "#9AA0AA"], seed=281)],
   dur=1500, keywords=["lottery", "prize", "win", "surprise"])

# ---------------- OUT ----------------
fx("ice_cream_melt", "Ice Cream Melt", "out", "kids", ["melt", "ice cream", "drip", "summer", "goo"],
   {"wave": k((0, 0), (1, 1.4), e="inQuad"), "sy": kk((0, 1, "linear"), (.3, 1, "inCubic"), (1, .15)), "ty": kk((0, 0, "linear"), (.3, 0, "inCubic"), (1, .42)),
    "tint": k((0, 0), (1, .5)), "alpha": kk((0, 1, "linear"), (.8, 1, "linear"), (1, 0))},
   tintColor="#FFB3D1", anchor=[0, .5], kids=True, dur=1400, keywords=["melting", "hot", "drippy", "puddle"])
fx("crumble", "Crumble", "out", "3d", ["crumble", "collapse", "fall", "tiles", "break"],
   {"glow": k((0, 0), (1, 0))}, split=dict(type="grid", cols=6, rows=6), stagger=dict(order="random", spread=.6), seed=12,
   piece=dict(tracks={"ty": k((0, 0), (1, 1.8), e="inQuad"), "rot": k((0, 0), (1, 70), e="inQuad"), "rx": k((0, 0), (1, 60), e="inQuad")}, alt=["rot"]),
   particles=[P("dot", 40, "rain", t=[.1, 1], life=.5, speed=1, size=[.008, .018], colors=["#B89A78", "#8A6A4A"], seed=291)], dur=1400,
   keywords=["demolish", "rubble", "earthquake", "break apart"])
fx("paper_shredder", "Paper Shredder", "out", "scenes", ["shred", "paper", "strips", "office", "delete"],
   {"glow": k((0, 0), (1, 0))}, split=dict(type="grid", cols=12, rows=1), stagger=dict(order="random", spread=.3), seed=5,
   piece=dict(tracks={"ty": k((0, 0), (1, 1.4), e="inCubic"), "sx": k((0, 1), (1, .7)), "rot": k((0, 0), (1, 6))}, alt=["rot"]), dur=1200,
   keywords=["shredder", "delete", "trash", "confidential"])
fx("pixel_melt", "Pixel Melt", "out", "glitch", ["pixel", "melt", "8-bit", "retro", "game over"],
   {"pixel": k((0, 0), (1, 1), e="inQuad"), "ty": kk((0, 0, "linear"), (.5, 0, "inCubic"), (1, .5)), "alpha": kk((0, 1, "linear"), (.6, 1, "inQuad"), (1, 0)), "gray": k((0, 0), (1, .6))},
   dur=1200, keywords=["game over", "arcade", "pixelate", "8 bit"])
fx("unzip", "Unzip", "out", "mask", ["unzip", "zipper", "open", "split", "teeth"],
   {"glow": k((0, 0), (1, 0))}, split=dict(type="zag", teeth=12, amp=.05), stagger=dict(order="index", spread=.2),
   piece=dict(tracks={"tx": k((0, 0), (1, 1.2), e="inCubic"), "rot": k((0, 0), (1, 12), e="inCubic")}, alt=["tx", "rot"]), dur=1100,
   keywords=["open up", "split apart", "rip open", "zipper"])
fx("ghost_away", "Ghost Away", "out", "vibration", ["ghost", "spooky", "float", "fade", "halloween"],
   {"ty": k((0, 0), (1, -.45), e="inCubic"), "gray": k((0, 0), (.6, 1)), "alpha": k((0, 1), (1, 0), e="inQuad"), "cloneA": k((0, 0), (1, .6)), "s": k((0, 1), (1, 1.15)), "wave": k((0, 0), (1, .8))},
   clones=dict(n=3, mode="trail", lag=.08), dur=1300, keywords=["boo", "haunted", "spirit", "vanish"])
fx("comet_dash", "Comet Dash", "out", "light", ["comet", "dash", "streak", "speed", "sparkle"],
   {"tx": kk((0, 0, "inBack"), (1, 1.5)), "s": k((0, 1), (1, .5), e="inQuad"), "zoomblur": k((0, 0), (1, .7), e="inQuad"), "cloneA": k((0, 0), (.6, .7)), "glow": k((0, 0), (1, .6))},
   clones=dict(n=5, mode="trail", lag=.05),
   particles=[P("sparkle", 30, "sweep", t=[.2, 1], life=.5, speed=.6, size=[.02, .05], colors=["#FFFFFF", "#FFE680", "#9FE7FF"], seed=301)], dur=1100,
   keywords=["shooting star", "fast", "zoom off", "meteor"])

# ---------------- COMBO ----------------
fx("rainbow_day", "Rainbow Day", "combo", "kids", ["rainbow", "happy", "sky", "colours", "bright"],
   {"rainbow": [[0, .7]], "bloom": [[0, .15]]}, waves=[w("rainbow", .2, 1, "sin"), w("ty", .012, 1, "sin"), w("rot", 1.2, 1, "sin", phase=.25)],
   overlay=[O("rainbow")], particles=[P("sparkle", 16, "float", period=3, size=[.025, .05], colors=["#FFFFFF", "#FFF2B0"], grow="twinkle", seed=311)],
   kids=True, keywords=["sunny", "cheerful", "colourful", "joy"])
fx("firefly_night", "Firefly Night", "combo", "particles", ["fireflies", "night", "glow", "forest", "magic"],
   {"tint": [[0, .45]], "vignette": [[0, .7]], "bloom": [[0, .3]]}, waves=[w("bloom", .15, 1, "sin")], tintColor="#1B2A5A", overlay=[O("vignette")],
   particles=[P("dot", 40, "float", period=4, speed=.5, size=[.012, .026], colors=["#FFF27A", "#D4FF6E"], grow="twinkle", seed=321)],
   keywords=["bedtime", "summer night", "glow bugs", "dreamy"])
fx("confetti_rain", "Confetti Rain", "combo", "particles", ["confetti", "rain", "party", "celebrate", "birthday"],
   {"s": [[0, 1.08]], "bloom": [[0, .2]], "tint": [[0, .18]]}, waves=[w("s", .07, 2, "pulse"), w("rot", 3.5, 1, "sin"), w("tx", .03, 1, "sin", phase=.25), w("bloom", .4, 2, "pulse")],
   tintColor="#FFD9F0",
   particles=[P("confetti", 90, "rain", period=2.2, speed=1.1, sway=1.8, spin=700, size=[.03, .055], colors=RB, seed=331)],
   kids=True, trending=True, keywords=["party", "birthday", "yay", "winner"])
fx("retro_tv", "Retro TV", "combo", "glitch", ["retro", "tv", "crt", "old", "scanlines"],
   {"scan": [[0, .6]], "gray": [[0, .35]], "vignette": [[0, .8]], "rgb": [[0, .3]], "sx": [[0, .96]], "sy": [[0, .96]]},
   waves=[w("ty", .006, 8, "noise"), w("glitch", .25, 1, "pulse"), w("rgb", .3, 2, "noise")], overlay=[O("vignette")], seed=4,
   keywords=["crt", "80s", "vintage", "television"])
fx("glitter_shine", "Glitter Shine", "combo", "light", ["glitter", "shine", "sparkle", "glam", "gold"],
   {"sweep": kk((0, -.35, "inOutSine"), (.5, 1.35, "hold"), (.5, -.35, "inOutSine"), (1, 1.35)), "bloom": [[0, .25]], "tint": [[0, .3]], "vignette": [[0, .55]], "s": [[0, 1.05]]},
   waves=[w("s", .04, 1, "sin"), w("ry", 7, 1, "sin", phase=.25)], sweepColor="#FFF1C2", tintColor="#FFC84A", overlay=[O("vignette")],
   particles=[P("sparkle", 30, "float", period=2, size=[.025, .06], colors=["#FFE680", "#FFFFFF", "#FFC7E8"], grow="twinkle", seed=341)],
   keywords=["glam", "bling", "shimmer", "luxury"])
fx("dizzy", "Dizzy", "combo", "vibration", ["dizzy", "swirl", "spin", "cartoon", "woozy"],
   {"s": [[0, 1.06]]}, waves=[w("swirl", 4, 1, "sin"), w("rot", 4, 1, "sin", phase=.25), w("s", .03, 2, "sin")],
   particles=[P("star", 5, "orbit", period=1.5, radius=.35, size=[.05, .07], colors=["#FFD54A", "#FFFFFF"], seed=351)],
   kids=True, keywords=["woozy", "confused", "spinning stars", "bonk"])
fx("mosaic_pulse", "Mosaic Pulse", "combo", "3d", ["mosaic", "pulse", "tiles", "beat", "grid"],
   {"s": [[0, .97]]}, split=dict(type="grid", cols=3, rows=3), stagger=dict(order="center"),
   piece=dict(tracks={"s": [[0, .92]]}, waves=[w("s", .08, 2, "pulse")], wavePhase=.5), keywords=["grid beat", "tiles", "music", "rhythm"])

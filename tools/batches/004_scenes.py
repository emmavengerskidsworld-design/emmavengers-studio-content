"""Batch 004 - SCENE animations (renderer 5): the picture goes INTO an object or a little scene - a storybook page, a stage,
balloons, a newspaper, an instant print, a phone, an envelope, a rocket trail, a cat paw, a retro game screen, a magic doorway.
Every prop is original procedural artwork drawn by the app's own shader (fx.glsl PROP_FS): nothing downloaded, works offline.
Older apps (renderer 4) skip these entries. CORE = True: bundled in the app AND published in the catalog."""
from dsl import *
CORE = True
ADDED = "2026-12-07"
FADE_IN = lambda t=.15, e="outQuad": k((0, 0), (t, 1), e=e)
GOLD = "#F2C14E"

# ---------------------------------------------------------------- Storybook Page
PAGE = kk((0, .9, "linear"), (.06, .9, "inOutSine"), (.62, 0))
fx("storybook_page", "Storybook Page", "in", "scenes", ["book", "page", "story", "turn", "read"],
   {"s": kk((0, .34, "outBack"), (.14, .44, "linear"), (.64, .44, "inOutCubic"), (1, 1)),
    "tx": kk((0, .22, "linear"), (.64, .22, "inOutCubic"), (1, 0)), "curl": PAGE, "alpha": FADE_IN(.1)},
   curl=dict(angle=0, radius=.15, paper=1),
   props=[Prop("table", layer="behind", pad=[0, 0, 0, 0], colors=["#9C6B43"], seed=5, tracks={"alpha": FADE_IN(.1)}),
          Prop("book", layer="behind", attach="picture", pad=[.16, .17, .16, .14], padw=[1, 0], colors=["#2E5AA8", "#FBF3E2", GOLD], seed=3,
               tracks={"alpha": FADE_IN(.1)}),
          Prop("shadow", layer="behind", attach="picture", pad=[.1, .1, .1, .1], tracks={"p0": PAGE, "p1": [[0, .15]], "p2": [[0, .05]], "p3": [[0, .45]], "tx": [[0, .012]], "ty": [[0, .014]]})],
   kids=True, dur=1500, trending=True, keywords=["storybook", "fairy tale", "once upon a time", "bible story", "chapter"])

# ---------------------------------------------------------------- Stage Curtains
fx("stage_curtains", "Stage Curtains", "in", "scenes", ["stage", "curtain", "spotlight", "show", "theatre"],
   {"s": kk((0, 1.1, "linear"), (.25, 1.1, "outCubic"), (1, 1)), "vignette": kk((0, .7, "linear"), (.3, .7, "inOutSine"), (.9, 0))},
   overlay=[O("vignette")],
   props=[Prop("stage", pad=[0, 0, 0, 0], colors=["#C0163A", "#FFE6A8", GOLD], seed=5,
               tracks={"p0": kk((0, 1, "hold"), (.24, 1, "inOutCubic"), (.72, 0)), "p1": kk((0, 0, "outQuad"), (.1, 1, "linear"), (.3, 1, "inOutSine"), (.75, 0)),
                       "p2": kk((0, 0, "linear"), (.66, 0, "inCubic"), (.97, 1.3)), "p3": kk((0, 1, "linear"), (.68, 1, "inCubic"), (.97, 0)),
                       "alpha": kk((0, 1, "linear"), (.95, 1, "linear"), (1, 0))})],
   particles=[P("sparkle", 18, "float", t=[.05, .55], life=.6, size=[.02, .045], colors=["#FFF2B0", "#FFFFFF"], grow="twinkle", at=[.5, .45], seed=41)],
   kids=True, dur=1500, trending=True, keywords=["curtain", "premiere", "show time", "concert", "play", "recital"])

# ---------------------------------------------------------------- Party Balloons (In) + Balloon Lift (Out, upgraded in place)
def balloons(rise_away=True, out=False):
    spec = [  # cx (frame half-widths), extra height, half-width, shape, colours, seed
        (-.6, .10, .26, 0, ["#FF5C8A", "#FFD1E0", "#FFFFFF"], 1), (-.2, .42, .27, 2, ["#F2C14E", "#FFF1B8", "#FFFFFF"], 2),
        (.22, .04, .26, 1, ["#FF4D6D", "#FFC2CF", "#FFFFFF"], 3), (.62, .3, .26, 0, ["#4FA3FF", "#CDE6FF", "#FFFFFF"], 4),
        (0, .7, .25, 0, ["#A77BFF", "#E3D6FF", "#FFFFFF"], 5)]
    out_ = []
    for cx, up, hw, shape, cols, sd in spec:
        hh = .5 + up / 2
        if out: tr = {"p0": [[0, shape]]}
        elif rise_away: tr = {"p0": [[0, shape]], "ty": kk((0, 0, "linear"), (.6, 0, "inQuad"), (.95, -1.4 - up * .3)), "alpha": kk((0, 1, "linear"), (.86, 1, "linear"), (.95, 0))}
        else: tr = {"p0": [[0, shape]]}
        out_.append(Prop("balloon", attach="picture", box=[cx, 1 + hh - .03, hw, hh], colors=cols, seed=sd, tracks=tr,
                         waves=[w("rot", 2.5, 1.2 + sd * .17, "sin", "none", sd * .2)]))
    return out_
fx("party_balloons", "Party Balloons", "in", "scenes", ["balloons", "party", "birthday", "float", "rise"],
   {"ty": kk((0, 1.05, "outCubic"), (.5, .2, "inOutSine"), (.6, .2, "inOutCubic"), (1, 0)), "s": kk((0, .62, "linear"), (.6, .62, "inOutCubic"), (1, 1)),
    "rot": kk((0, -6, "inOutSine"), (.3, 4, "inOutSine"), (.55, -2, "inOutSine"), (.85, 0))},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#5FA8E8", "#BFE3FF", "#FFFFFF"], seed=6)] + balloons(),
   particles=[P("confetti", 26, "rain", t=[.45, 1], life=.6, speed=.7, sway=1.2, spin=200, size=[.02, .04], colors=["#FF5C8A", "#F2C14E", "#4FA3FF", "#A77BFF"], seed=61)],
   kids=True, dur=1500, trending=True, keywords=["birthday party", "celebration", "happy birthday", "foil balloons", "up"])
fx("balloon_lift", "Balloon Lift", "out", "kids", ["balloons", "fly", "up", "party", "float"],
   {"s": kk((0, 1, "outCubic"), (.3, .56, "linear"), (1, .56)), "ty": kk((0, 0, "outCubic"), (.3, .16, "inCubic"), (1, -1.3)),
    "rot": kk((0, 0, "inOutSine"), (.5, -4, "inOutSine"), (1, 3))},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#5FA8E8", "#BFE3FF", "#FFFFFF"], seed=6,
               tracks={"alpha": kk((0, 1, "linear"), (.75, 1, "inQuad"), (1, 0))})] + balloons(out=True),
   kids=True, dur=1600, trending=True, keywords=["up up and away", "birthday", "fly away", "goodbye"])

# ---------------------------------------------------------------- Daily News
fx("daily_news", "Daily News", "in", "scenes", ["newspaper", "news", "spin", "headline", "press"],
   {"rot": kk((0, -1080, "outCubic"), (.55, -4, "inOutSine"), (.66, 0)), "s": kk((0, .04, "outCubic"), (.55, .5, "linear"), (.68, .5, "inOutCubic"), (1, 1)),
    "ty": kk((0, .07, "linear"), (.68, .07, "inOutCubic"), (1, 0)), "alpha": FADE_IN(.08), "zoomblur": kk((0, .5, "outCubic"), (.5, 0))},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#1A1F2E", "#3A4A6B", "#FFE9A8"], seed=7),
          Prop("news", layer="behind", attach="picture", pad=[.2, .34, .2, .62], colors=["#F3EFE4", "#1E1E26"], seed=7)],
   dur=1400, trending=True, keywords=["extra", "breaking news", "front page", "headline", "times"])

# ---------------------------------------------------------------- Instant Photo
fx("instant_photo", "Instant Photo", "in", "scenes", ["instant", "print", "photo", "develop", "retro"],
   {"ty": kk((0, -1.0, "outBack"), (.3, 0, "linear"), (1, 0)), "s": kk((0, .62, "outCubic"), (.3, .5, "linear"), (.72, .5, "inOutCubic"), (1, 1)),
    "rot": kk((0, -16, "outBack"), (.32, -4, "linear"), (.72, -4, "inOutCubic"), (1, 0)),
    "tint": kk((0, 1, "linear"), (.3, 1, "inOutSine"), (.75, 0)), "gray": kk((0, .9, "linear"), (.3, .9, "inOutSine"), (.7, 0))},
   tintColor="#2A2438",
   props=[Prop("table", layer="behind", pad=[0, 0, 0, 0], colors=["#B07A4A"], seed=2),
          Prop("shadow", layer="behind", attach="picture", pad=[.2, .47, .2, .2], tracks={"tx": kk((0, .05, "outBack"), (.3, .012)), "ty": kk((0, .07, "outBack"), (.3, .016)),
               "p2": [[0, .05]], "p3": kk((0, .25, "outBack"), (.3, .5))}),
          Prop("print", layer="behind", attach="picture", pad=[.09, .37, .09, .09], colors=["#FBFAF4"], seed=4)],
   dur=1500, trending=True, keywords=["polaroid style", "snapshot", "film", "memory", "camera"])

# ---------------------------------------------------------------- Phone Screen
fx("phone_screen", "Phone Screen", "in", "scenes", ["phone", "screen", "mobile", "turn", "zoom"],
   {"ry": kk((0, -85, "outCubic"), (.5, 0)), "rot": kk((0, -12, "outCubic"), (.5, 0)), "tx": kk((0, .2, "outCubic"), (.5, 0)),
    "s": kk((0, .3, "outCubic"), (.45, .52, "linear"), (.6, .52, "inOutCubic"), (1, 1)), "alpha": FADE_IN(.1)},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#0E1A33", "#2C4E7E", "#9FD3FF"], seed=2),
          Prop("phone", layer="behind", attach="picture", pad=[.07, .2, .07, .2], colors=["#232A3D", "#9AA6C2"], seed=1),
          Prop("glass", attach="picture", pad=[0, 0, 0, 0], colors=["#050608"],
               tracks={"p0": [[0, 1]], "p1": kk((0, 0, "linear"), (.3, 0, "inOutSine"), (.75, 1)), "alpha": kk((0, 1, "linear"), (.78, 1, "inQuad"), (1, 0))})],
   dur=1400, trending=True, keywords=["smartphone", "mobile", "selfie", "app", "social"])

# ---------------------------------------------------------------- Envelope Surprise
ENV = dict(box=[0, -.3, .4, .3], fit=[1.15, .6])
ENV_TY = lambda: kk((0, .8, "outBack"), (.18, 0, "linear"), (.62, 0, "inCubic"), (.92, 1.3))
ENV_A = kk((0, 1, "linear"), (.8, 1, "linear"), (.92, 0))
fx("envelope_surprise", "Envelope Surprise", "in", "scenes", ["envelope", "letter", "surprise", "hearts", "open"],
   {"ty": kk((0, .95, "outBack"), (.18, .15, "linear"), (.38, .15, "outBack"), (.6, -.12, "inOutCubic"), (1, 0)),
    "s": kk((0, .28, "linear"), (.6, .28, "inOutCubic"), (1, 1)), "rot": kk((0, 0, "linear"), (.5, 0, "inOutSine"), (.62, -3, "inOutSine"), (.85, 0))},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#3B1D4A", "#8E4C7A", "#FFB3D1"], seed=4),
          Prop("envback", layer="behind", colors=["#FFFFFF", "#E85A82", "#FFD6E2"], tracks={"ty": ENV_TY(), "alpha": ENV_A}, **ENV),
          Prop("flap", layer="behind", pivot=[0, 1], colors=["#FFD3DF", "#E85A82", "#FFD6E2"],
               tracks={"rx": kk((0, 0, "linear"), (.18, 0, "inOutCubic"), (.42, 180)), "p1": [[0, 1]], "alpha": kk((0, 0, "hold"), (.3, 1, "linear"), (.8, 1, "linear"), (.92, 0)), "ty": ENV_TY()}, **ENV),
          Prop("envfront", colors=["#FFD3DF"], tracks={"ty": ENV_TY(), "alpha": ENV_A}, **ENV),
          Prop("flap", pivot=[0, 1], colors=["#FFC7D6", "#FFF4E8", "#C8213F"],
               tracks={"rx": kk((0, 0, "linear"), (.18, 0, "inOutCubic"), (.42, 180)), "alpha": kk((0, 1, "hold"), (.3, 0)), "ty": ENV_TY()}, **ENV)],
   particles=[P("heart", 16, "burst", t=[.42, .95], life=.75, speed=.5, spin=90, size=[.04, .08], colors=["#FF5C8A", "#FF9EC7", "#E8456B"], at=[.5, .5], seed=71),
              P("star", 12, "burst", t=[.45, .95], life=.7, speed=.6, spin=200, size=[.03, .06], colors=["#F2C14E", "#FFFFFF"], at=[.5, .5], seed=72)],
   kids=True, dur=1500, trending=True, keywords=["love letter", "mail", "card", "valentine", "invitation", "you've got mail"])

# ---------------------------------------------------------------- Rocket Trail
fx("rocket_trail", "Rocket Trail", "in", "scenes", ["rocket", "space", "trail", "blast", "stars"],
   {"s": kk((0, 1.08, "linear"), (.4, 1.08, "outCubic"), (1, 1)), "bloom": kk((0, .4, "linear"), (.5, .4, "inOutSine"), (1, 0))},
   props=[Prop("rocket", pad=[0, 0, 0, 0], colors=["#191C5A", "#4A2B80", "#FF4D6D"], seed=3,
               tracks={"p0": kk((0, 0, "inOutSine"), (.62, 1.25)), "p1": kk((0, 0, "linear"), (.42, 0, "inCubic"), (.95, 1)), "alpha": kk((0, 1, "linear"), (.93, 1, "linear"), (1, 0))})],
   particles=[P("sparkle", 20, "sweep", t=[0, .7], life=.5, size=[.02, .05], colors=["#FFFFFF", "#FFE680"], seed=81)],
   kids=True, dur=1400, trending=True, keywords=["space", "astronaut", "blast off", "launch", "galaxy"])

# ---------------------------------------------------------------- Kitty Paw
fx("kitty_paw", "Kitty Paw", "in", "scenes", ["cat", "paw", "kitty", "swipe", "cute"],
   {"tx": kk((0, 1.25, "linear"), (.08, 1.25, "outBack"), (.5, 0)), "s": kk((0, .62, "linear"), (.55, .62, "inOutCubic"), (.88, 1)),
    "rot": kk((0, 7, "outBack"), (.5, -3, "inOutSine"), (.72, 0))},
   props=[Prop("backdrop", layer="behind", pad=[0, 0, 0, 0], colors=["#F7B9A1", "#FFE8D6", "#FFFFFF"], seed=9),
          Prop("paw", attach="picture", box=[1.9, 0.04, 1, .5], fit=[3.2, 1.35], colors=["#FFB45E", "#D9772B", "#FF9DB5"], seed=9,
               tracks={"tx": kk((0, 0, "linear"), (.55, 0, "inBack"), (.84, .8)), "rot": kk((0, 0, "linear"), (.5, 0, "outBack"), (.58, -8, "inOutSine"), (.7, 0)),
                       "alpha": kk((0, 1, "linear"), (.8, 1, "linear"), (.86, 0))})],
   particles=[P("sparkle", 12, "burst", t=[.45, .85], life=.6, speed=.35, size=[.03, .06], colors=["#FFFFFF", "#FFE3A0"], at=[.5, .5], seed=91)],
   kids=True, dur=1300, trending=True, keywords=["kitten", "meow", "pet", "cat swipe", "funny"])

# ---------------------------------------------------------------- Press Start
fx("press_start", "Press Start", "in", "scenes", ["game", "retro", "pixel", "arcade", "start"],
   {"pixel": kk((0, 1, "linear"), (.6, 1, "inOutSine"), (1, 0)), "scan": kk((0, .6, "linear"), (.6, .6, "inQuad"), (1, 0))},
   props=[Prop("arcade", pad=[0, 0, 0, 0], colors=["#140B34", "#FFD54A", "#FF4FD8"], seed=6,
               tracks={"p0": kk((0, 0, "hold"), (.42, 1, "hold"), (1, 1)),
                       "p1": kk((0, 1, "hold"), (.13, 0, "hold"), (.18, 1, "hold"), (.3, 0, "hold"), (.35, 1, "hold"), (1, 1)),
                       "p2": kk((0, 0, "linear"), (.6, 0, "linear"), (.92, 1.1)), "p3": kk((0, 0, "linear"), (.4, 0, "linear"), (.43, .8, "outQuad"), (.53, 0)),
                       "alpha": kk((0, 1, "linear"), (.95, 1, "linear"), (1, 0))})],
   kids=True, dur=1500, trending=True, keywords=["video game", "8 bit", "level up", "player one", "gamer"])

# ---------------------------------------------------------------- Magic Door
fx("magic_door", "Magic Door", "in", "scenes", ["door", "magic", "portal", "light", "fantasy"],
   {"s": kk((0, .86, "linear"), (.5, .86, "inCubic"), (1, 1)), "glow": kk((0, .2, "linear"), (.55, .12, "inOutSine"), (.9, 0)), "bloom": kk((0, .45, "linear"), (.6, .35, "inOutSine"), (1, 0))},
   props=[Prop("door", pad=[0, 0, 0, 0], pivot=[0, -.25], colors=["#2B2357", "#9A5B2E", "#FFE6A0"], seed=8,
               tracks={"p0": kk((0, 0, "hold"), (.14, 0, "inOutCubic"), (.55, 1)), "p1": kk((0, .35, "linear"), (.14, .5, "inOutSine"), (.5, 1.1, "inOutSine"), (.85, .25, "linear"), (1, 0)),
                       "s": kk((0, 1, "linear"), (.52, 1, "inCubic"), (.88, 8)), "alpha": kk((0, 1, "linear"), (.74, 1, "linear"), (.88, 0))})],
   particles=[P("sparkle", 24, "burst", t=[.3, 1], life=.7, speed=.5, size=[.025, .055], colors=["#FFF2B0", "#FFFFFF", "#FFD1F0"], at=[.5, .62], seed=101)],
   kids=True, dur=1500, trending=True, keywords=["portal", "wonder", "adventure", "fairy door", "imagination"])

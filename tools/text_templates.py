#!/usr/bin/env python3
"""Text templates for Emmavengers Studio (online library, like motions).

Writes:
  text-templates/catalog.json        - the online catalog (templates inline; they are tiny)
  app-bundle/text-templates.json     - the offline starter set the APK ships (copy to
                                       app/src/main/resources/text-templates/builtin.json)

Every template is an original Emmavengers design. Run:  python3 tools/text_templates.py
The validator checks ids, categories, colours, fonts (when the app project is next to this repo),
animation ids, numeric limits, and that no two templates look alike (look distance >= 4).

Add a template: append a T(...) entry (new id, never reuse a retired one), bump nothing by hand -
the catalog version goes up by itself when the content changes. Set core=False to publish it
online only (no APK update needed).
"""
import json, os, re, sys, hashlib, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_CAT = os.path.join(ROOT, "text-templates", "catalog.json")
OUT_APP = os.path.join(ROOT, "app-bundle", "text-templates.json")
APP = os.environ.get("STUDIO_APP", os.path.join(os.path.dirname(ROOT), "emmavengers-android"))

SCHEMA = 1
UPDATED = "2026-12-12"
CATEGORIES = ["titles", "kids", "social", "news", "neon", "minimal", "callouts"]
BUBBLES = ["box", "pill", "round", "speech", "thought", "cloud", "banner", "tag", "burst", "label", "sticker", "chat", "chatR", "oval",
           "callout", "ribbon2", "scroll", "ticket", "torn", "tape", "brush", "frame2", "corners"]
DECOS = ["lines", "letterbox", "lower", "ticker", "pin", "subbtn", "play", "dot", "handle", "goldframe", "butterfly", "marker", "rays",
         "crossline", "glass", "leak", "mist", "ribbon", "badge", "burst", "frame", "swipe", "stars", "sparkles", "bar", "pill", "hearts", "cross"]
TEX = ["fire", "gold", "chrome", "silver", "ice", "candy", "mint", "rainbow", "galaxy", "wood", "metal", "lava", "marble",
       "camo", "denim", "sunset", "ocean", "toxic", "pumpkin", "confetti", "holo", "leopard", "stars"]
FX = ["stk", "off", "glitch", "neon", "ext3d", "inline", "hl", "emboss", "spark", "drip", "scan"]

TEMPLATES = []
def T(**k):
    k.setdefault("minSchema", 1); k.setdefault("added", UPDATED); k.setdefault("trending", False)
    TEMPLATES.append(k)

# ---------------- titles ----------------
T(id="tt_epic_gold", name="Epic Gold", category="titles", tags=["movie", "epic", "gold", "trailer", "intro", "cinematic", "luxury"], trending=True,
  sampleText="THE GREAT QUEST", font="cinzel", size=0.105, track=0.12, tex="gold",
  extrude={"color": "#3b2405", "depth": 0.06, "angle": 90}, shadow={"color": "#000000b3", "dx": 0, "dy": 0.05, "blur": 0.18},
  deco={"kind": "letterbox", "color": "#000000d9"}, anim={"in": "cineFade", "inMs": 1400, "loop": "goldShimmer", "loopMs": 2600}, cardBg="#1a1408")
T(id="tt_chrome_impact", name="Chrome Impact", category="titles", tags=["gaming", "action", "metal", "bold", "level", "power"],
  sampleText="LEVEL UP", font="blackopsone", size=0.13, tex="chrome",
  outline={"color": "#0b1a33", "width": 0.1}, stroke2={"color": "#5ab4ff", "width": 0.05}, shadow={"color": "#000000cc", "dx": 0.03, "dy": 0.06, "blur": 0.04},
  anim={"in": "blastDown", "inMs": 700, "loop": "pulse", "loopMs": 1400}, cardBg="#0c1424")
T(id="tt_sunset_script", name="Sunset Script", category="titles", tags=["travel", "summer", "vlog", "script", "handwritten", "beach", "warm"], trending=True,
  sampleText="Summer Days", font="pacifico", size=0.11, fill={"colors": ["#ffd23f", "#ff7a59", "#e0457b"], "dir": "h"},
  shadow={"color": "#5a1a3a99", "dx": 0, "dy": 0.04, "blur": 0.16}, anim={"in": "letterFade", "inMs": 1200, "loop": "floatSoft", "loopMs": 3000}, cardBg="#2a1630")
T(id="tt_retro_stack", name="Retro Stack", category="titles", tags=["retro", "80s", "vintage", "3d", "block", "throwback"],
  sampleText="RETRO VIBES", font="bungee", size=0.1, color="#ffde59",
  extrude={"color": "#e4572e", "depth": 0.14, "angle": 45}, outline={"color": "#2a1200", "width": 0.06},
  anim={"in": "stomp", "inMs": 650, "loop": "tilt", "loopMs": 2200}, cardBg="#1d3557")

# ---------------- kids ----------------
T(id="tt_kids_bubblegum", name="Bubblegum Pop", category="kids", tags=["kids", "cute", "pink", "hello", "playful", "children", "fun"], trending=True,
  sampleText="Hello Friends!", font="fredoka", size=0.11, color="#ff6fb5",
  outline={"color": "#ffffff", "width": 0.16}, stroke2={"color": "#7a2cff", "width": 0.08},
  anim={"in": "jellyPop", "inMs": 800, "loop": "jellyLoop", "loopMs": 1800}, cardBg="#2b1d4a")
T(id="tt_kids_storybook", name="Storybook Start", category="kids", tags=["kids", "story", "fairy tale", "bedtime", "book", "once upon a time"],
  sampleText="Once Upon a Time", font="chewy", size=0.1, color="#fff3c4",
  outline={"color": "#6b3e00", "width": 0.12}, shadow={"color": "#00000080", "dx": 0, "dy": 0.05, "blur": 0.1},
  deco={"kind": "stars", "color": "#ffd23f"}, anim={"in": "waveIn", "inMs": 900, "loop": "floaty", "loopMs": 2600}, cardBg="#162447")
T(id="tt_kids_rainbow", name="Rainbow Letters", category="kids", tags=["kids", "abc", "alphabet", "numbers", "rainbow", "learning", "school", "colorful"], trending=True,
  sampleText="ABC 123", font="luckiestguy", size=0.13,
  fill={"colors": ["#ff4d4d", "#ff9f1c", "#ffd23f", "#3ddc84", "#1fb6ff", "#b14dff"], "dir": "letters"},
  outline={"color": "#222222", "width": 0.12}, shadow={"color": "#00000099", "dx": 0.02, "dy": 0.05, "blur": 0.02},
  anim={"in": "bounceIn", "inMs": 900, "loop": "wave", "loopMs": 1600}, cardBg="#0e3b43")
T(id="tt_kids_jungle", name="Jungle Explorer", category="kids", tags=["kids", "animals", "jungle", "safari", "adventure", "explore", "nature", "green"],
  sampleText="Let's Explore!", font="galindo", size=0.1, fill={"colors": ["#d9ff6b", "#4cc94c"], "dir": "v"},
  outline={"color": "#0b3d1a", "width": 0.14}, extrude={"color": "#0b3d1a", "depth": 0.07, "angle": 90},
  anim={"in": "springLetters", "inMs": 900, "loop": "sway", "loopMs": 2400}, cardBg="#3a2a14")

# ---------------- social ----------------
T(id="tt_social_hook", name="Hook Blast", category="social", tags=["hook", "tiktok", "shorts", "reels", "viral", "attention", "caption", "bold"], trending=True,
  sampleText="WAIT FOR IT", font="anton", size=0.12, color="#ffffff", track=0.02,
  outline={"color": "#000000", "width": 0.2}, shadow={"color": "#000000ff", "dx": 0.04, "dy": 0.06, "blur": 0.0},
  anim={"in": "g_slam", "inMs": 600, "loop": "beatZoom", "loopMs": 1000}, cardBg="#3b3b46")
T(id="tt_social_caption", name="Pop Caption", category="social", tags=["caption", "subtitle", "yellow", "highlight", "youtube", "tiktok", "words"], trending=True,
  sampleText="Watch till the end", font="poppins", size=0.065, color="#111111",
  bubble={"shape": "box", "color": "#ffe600"}, anim={"in": "popWords", "inMs": 700}, yPos=0.72, cardBg="#26323a")
T(id="tt_social_story", name="Story Sticker", category="social", tags=["story", "instagram", "post", "new", "sticker", "clean", "white"],
  sampleText="New post today", font="outfit", size=0.07, color="#111111",
  bubble={"shape": "pill", "color": "#ffffffee", "border": {"color": "#ff4fa3", "width": 0.05}},
  anim={"in": "riseWords", "inMs": 700, "loop": "breathe", "loopMs": 2400}, cardBg="#5b3f8c")
T(id="tt_social_glitch", name="Glitch Drop", category="social", tags=["glitch", "music", "drop", "edit", "techno", "beat", "rgb"],
  sampleText="DROP IT", font="spacegrotesk", size=0.12, color="#ffffff", track=0.06,
  fx=[{"k": "glitch", "a": "#00f0ff", "b": "#ff2d75", "d": 0.045}], anim={"in": "glitchIn", "inMs": 600, "loop": "glitchLoop", "loopMs": 1200}, cardBg="#101018")

# ---------------- news ----------------
T(id="tt_news_breaking", name="Breaking Bar", category="news", tags=["news", "breaking", "headline", "ticker", "report", "lower third", "red"], trending=True,
  sampleText="BREAKING NEWS", font="oswald", size=0.07, color="#ffffff", track=0.08,
  deco={"kind": "ticker", "color": "#e01e37", "color2": "#0a0a0ee6"}, anim={"in": "wipeIn", "inMs": 700}, yPos=0.82, cardBg="#33404f")
T(id="tt_news_nameplate", name="Name Plate", category="news", tags=["name", "lower third", "interview", "speaker", "title", "podcast", "gold"],
  sampleText="Your Name Here", font="raleway", size=0.065, color="#fff4d6", align="left",
  shadow={"color": "#00000080", "dx": 0, "dy": 0.02, "blur": 0.1},
  deco={"kind": "lower", "color": "#ffcc33", "color2": "#101018d9"}, anim={"in": "smoothSlide", "inMs": 800}, yPos=0.8, cardBg="#4a5568")
T(id="tt_news_live", name="Live Report", category="news", tags=["live", "report", "update", "today", "news", "broadcast", "dot"],
  sampleText="LIVE  Today's update", font="leaguespartan", size=0.06, color="#ffffff", track=0.04,
  bubble={"shape": "label", "color": "#1b1b22d9"}, deco={"kind": "dot", "color": "#ff3b30"},
  anim={"in": "trackIn", "inMs": 900, "loop": "blinkWords", "loopMs": 2400}, yPos=0.12, cardBg="#2d3b2f")

# ---------------- neon ----------------
T(id="tt_neon_cyber", name="Cyber Tube", category="neon", tags=["neon", "gaming", "cyber", "blue", "glow", "game", "night"], trending=True,
  sampleText="GAME ON", font="righteous", size=0.12, color="#e0fbff",
  fx=[{"k": "neon", "color": "#00e5ff", "blur": 0.8}], anim={"in": "neonIn", "inMs": 900, "loop": "neonFlicker", "loopMs": 2400}, cardBg="#05070f")
T(id="tt_neon_diner", name="Diner Sign", category="neon", tags=["neon", "sign", "pink", "retro", "night", "party", "glow"],
  sampleText="OPEN LATE", font="monoton", size=0.1, color="#ffe0f0",
  fx=[{"k": "neon", "color": "#ff2d95", "blur": 0.7}], deco={"kind": "frame", "color": "#ff2d95"},
  anim={"in": "flickerIn", "inMs": 1000, "loop": "neonBuzz", "loopMs": 2000}, cardBg="#12060e")
T(id="tt_neon_arcade", name="Player One", category="neon", tags=["arcade", "pixel", "8bit", "retro", "gaming", "green", "neon", "player"],
  sampleText="PLAYER ONE", font="pressstart2p", size=0.06, color="#fbffe0",
  fx=[{"k": "neon", "color": "#9dff3d", "blur": 0.6}, {"k": "scan", "color": "#00000059"}],
  anim={"in": "typewriter", "inMs": 1000, "loop": "glowPulse", "loopMs": 1600}, cardBg="#061006")

# ---------------- minimal ----------------
T(id="tt_min_subtitle", name="Clean Subtitle", category="minimal", tags=["subtitle", "caption", "clean", "simple", "white", "dialogue", "minimal"],
  sampleText="A quiet moment worth sharing", font="inter", size=0.05, color="#ffffff",
  shadow={"color": "#000000a6", "dx": 0, "dy": 0.03, "blur": 0.16}, anim={"in": "fadeWords", "inMs": 600}, yPos=0.86, cardBg="#5d6b78")
T(id="tt_min_editorial", name="Editorial Serif", category="minimal", tags=["serif", "elegant", "editorial", "chapter", "classy", "wedding", "lines"],
  sampleText="Chapter One", font="dmserifdisplay", size=0.09, color="#f5efe6", track=0.02,
  deco={"kind": "lines", "color": "#f5efe6", "len": 0.6}, anim={"in": "riseSoft", "inMs": 1100}, cardBg="#3a3330")
T(id="tt_min_wide", name="Wide Spaced", category="minimal", tags=["minimal", "spaced", "fashion", "aesthetic", "brand", "modern"],
  sampleText="ESSENTIALS", font="josefinsans", size=0.06, color="#ffffff", track=0.5,
  anim={"in": "trackOut", "inMs": 1200, "loop": "breathe", "loopMs": 3200}, cardBg="#8a7f72")

# ---------------- callouts ----------------
T(id="tt_call_speech", name="Speech Pop", category="callouts", tags=["speech", "bubble", "talk", "comic", "dialogue", "say", "callout"], trending=True,
  sampleText="Hi there!", font="patrickhand", size=0.08, color="#1a1a1a",
  bubble={"shape": "speech", "color": "#ffffff", "border": {"color": "#111111", "width": 0.06}},
  anim={"in": "pop", "inMs": 600, "loop": "swing", "loopMs": 2200}, cardBg="#3c6e71")
T(id="tt_call_thought", name="Big Idea", category="callouts", tags=["thought", "idea", "think", "bubble", "cloud", "wonder", "callout"],
  sampleText="I have an idea...", font="gochihand", size=0.075, color="#3d2a00",
  bubble={"shape": "thought", "color": "#fff7d6", "border": {"color": "#f0a500", "width": 0.05}},
  anim={"in": "g_bubbleUp", "inMs": 800, "loop": "float", "loopMs": 2600}, cardBg="#284b63")
T(id="tt_call_burst", name="Wow Burst", category="callouts", tags=["wow", "burst", "exclaim", "comic", "cool", "amazing", "pink", "callout"],
  sampleText="SO COOL!", font="bowlbyone", size=0.085, color="#ffffff",
  bubble={"shape": "burst", "color": "#ff3b8b", "border": {"color": "#ffffff", "width": 0.06}},
  anim={"in": "jellyPop", "inMs": 700, "loop": "shake", "loopMs": 900}, cardBg="#1f2b4d")

# ---------------------------------------------------------------- validation
COLOR = re.compile(r"^#([0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
ID = re.compile(r"^[a-z0-9_\-]{1,48}$")

def anim_ids():
    p = os.path.join(APP, "app/src/main/java/com/emmavengers/studio/text/GenAnims.kt")
    if not os.path.exists(p): return None, None
    t = open(p).read()
    i = t.index("val IN: List"); o = t.index("val OUT_NAMES"); l = t.index("val LOOP: List"); e = t.index("val PRO_IN")
    rx = re.compile(r'TextAnim\("([A-Za-z0-9_]+)"')
    return set(rx.findall(t[i:o])), set(rx.findall(t[l:e]))

def fonts():
    d = os.path.join(APP, "app/src/main/assets/fonts")
    return {f[:-4] for f in os.listdir(d) if f.endswith(".ttf")} if os.path.isdir(d) else None

def look(t):
    """Attributes that make a template look like itself (mirrors TextTemplateStoreTest.look)."""
    return {
        "font": t["font"], "color": t.get("color"), "fill": tuple(t["fill"]["colors"]) if "fill" in t else None, "tex": t.get("tex"),
        "outline": t.get("outline", {}).get("color"), "stroke2": t.get("stroke2", {}).get("color"),
        "shadow": bool(t.get("shadow")), "glow": t.get("glow", {}).get("color"), "extrude": t.get("extrude", {}).get("color"),
        "bubble": (t.get("bubble") or {}).get("shape"), "box": (t.get("bubble") or {}).get("color"),
        "deco": (t.get("deco") or {}).get("kind"), "fx": tuple(f["k"] + f.get("color", f.get("a", "")) for f in t.get("fx", [])),
        "in": t.get("anim", {}).get("in"), "loop": t.get("anim", {}).get("loop"),
    }

def validate(ts):
    errs = []
    ins, loops = anim_ids(); fs = fonts()
    seen = set()
    for t in ts:
        i = t.get("id", "?")
        def bad(m): errs.append(f"{i}: {m}")
        if not ID.match(i): bad("id")
        if i in seen: bad("duplicate id")
        seen.add(i)
        for k in ("name", "category", "sampleText", "font"):
            if not isinstance(t.get(k), str) or not t[k].strip(): bad(f"missing {k}")
        if t.get("category") not in CATEGORIES: bad("category")
        if not (0.03 <= t.get("size", 0.09) <= 0.25): bad("size")
        if len(t.get("name", "")) > 40 or len(t.get("sampleText", "")) > 80: bad("too long")
        if fs is not None and t.get("font") not in fs: bad(f"font {t.get('font')}")
        cols = [t.get("color"), t.get("cardBg")] + t.get("fill", {}).get("colors", [])
        for k in ("outline", "stroke2", "shadow", "glow", "extrude", "deco"):
            if k in t: cols += [t[k].get("color"), t[k].get("color2")]
        if "bubble" in t: cols += [t["bubble"].get("color"), t["bubble"].get("border", {}).get("color")]
        for f in t.get("fx", []): cols += [f.get("color"), f.get("a"), f.get("b")]
        for c in cols:
            if c is not None and not COLOR.match(c): bad(f"colour {c}")
        if "tex" in t and t["tex"] not in TEX: bad("tex")
        if "bubble" in t and t["bubble"]["shape"] not in BUBBLES: bad("bubble")
        if "deco" in t and t["deco"]["kind"] not in DECOS: bad("deco")
        for f in t.get("fx", []):
            if f["k"] not in FX: bad("fx")
        a = t.get("anim", {})
        if ins is not None:
            for k in ("in", "out"):
                if a.get(k) and a[k] not in ins: bad(f"anim {k} {a[k]}")
            if a.get("loop") and a["loop"] not in loops: bad(f"anim loop {a['loop']}")
        for k in ("inMs", "outMs", "loopMs"):
            if k in a and not (100 <= a[k] <= 5000): bad(k)
        if not (0.05 <= t.get("yPos", 0.5) <= 0.95): bad("yPos")
        if t.get("align", "center") not in ("left", "center", "right"): bad("align")
    for a, b in itertools.combinations(ts, 2):
        la, lb = look(a), look(b)
        d = sum(1 for k in la if la[k] != lb[k])
        if d < 4: errs.append(f"{a['id']} looks like {b['id']} (distance {d})")
    return errs

def main():
    errs = validate(TEMPLATES)
    if errs:
        print("\n".join(errs)); sys.exit(1)
    body = {"schema": SCHEMA, "updated": UPDATED, "categories": CATEGORIES, "templates": TEMPLATES}
    digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    old = json.load(open(OUT_CAT)) if os.path.exists(OUT_CAT) else {}
    version = old.get("version", 0) + (0 if old.get("digest") == digest else 1)
    cat = {"schema": SCHEMA, "version": version, "updated": UPDATED, "digest": digest, "categories": CATEGORIES, "templates": TEMPLATES}
    os.makedirs(os.path.dirname(OUT_CAT), exist_ok=True); os.makedirs(os.path.dirname(OUT_APP), exist_ok=True)
    for p, d in ((OUT_CAT, cat), (OUT_APP, {**cat, "templates": [t for t in TEMPLATES if t.get("core", True)]})):
        with open(p + ".tmp", "w") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")
        os.replace(p + ".tmp", p)
    by = {}
    for t in TEMPLATES: by[t["category"]] = by.get(t["category"], 0) + 1
    print(f"{len(TEMPLATES)} templates, catalog version {version}: {by}")

if __name__ == "__main__":
    main()

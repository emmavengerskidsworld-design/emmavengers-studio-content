"""Video effects (the Effects track) in the content repo: library, safety rules and publishing.

Sources: vfx/head/r<N>.glsl (the shared GLSL library each effects renderer ships inside the app), vfx/effects/<id>.glsl (one effect body,
defining  vec4 fx(vec2 u)), vfx/library.json (name, category, tags, flags, rev, fxRenderer, params).
generate.py publishes motions/vfx/<id>.json (+ sha256 in catalog.json "videoEffects") and app-bundle/vfx.json (the APK's built-in set,
copied by sync_app.py to app/src/main/assets/fx/effects.json). validate.py runs vfx_lint.py.

Shader code reaches phones through the catalog, so every body must pass the static rules below (the app re-checks the same rules before
it compiles a downloaded effect, see the app's VfxGuard.kt), compile headless as GLSL ES 1.00, render deterministically and look
different from every other effect (new effects only; the 79 originals are "legacy" and grandfathered)."""
import json, os, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
VFX = os.path.join(ROOT, "vfx")
CONTRACT = os.path.join(HERE, "shader", "vfx_contract.json")   # renderer-2 additions (EXT + MAIN), copied from the app by generate.py

# ---- limits (the app's VfxGuard.kt uses the same numbers) ----
THUMB = {"frames": 24, "cols": 6, "fps": 12, "size": 96}   # moving thumbnails (vfx_thumbs.py): 2 s loop of the effect
MAX_BODY = 8192             # characters (largest original: 746)
MAX_LOOP = 64               # iterations of one for loop
MAX_NEST = 256              # product of nested loop iterations (largest original: fireworks 4 x 18 = 72)
MAX_READS = 160             # estimated texture reads per pixel (blurD = 32, blurDir = 24; largest original: zoomblur 24)
FORBIDDEN = {"uniform", "attribute", "varying", "precision", "main", "discard", "while", "do", "struct", "invariant",
             "texture2D", "texture2DProj", "texture2DLod", "texture2DProjLod", "textureCube", "textureCubeLod", "sampler2D", "samplerCube",
             "T", "uMask", "uDepth", "uAux", "uMaskXf", "uP", "uCol"}   # R, v, t, A, D, S, ASP are read-only inputs (writing them does not compile)
READS = {"src": 1, "blurD": 32, "blurDir": 24, "fxMask": 1, "fxDepth": 1}
ID = re.compile(r"[a-z0-9_\-]{1,48}")
KINDS = ("video", "body", "photo")
NEEDS = {"video": set(), "body": {"mask", "pose"}, "photo": {"depth", "mask"}}
LOOP = re.compile(r"for\s*\(\s*int\s+([A-Za-z_]\w*)\s*=\s*(-?\d+)\s*;\s*\1\s*(<=|<)\s*(-?\d+)\s*;\s*\1\s*\+\+\s*\)")

def strip_comments(s): return re.sub(r"/\*.*?\*/", " ", re.sub(r"//[^\n]*", " ", s), flags=re.S)

def static_check(body):
    """Returns (problems, stats). stats: reads (estimated texture reads per pixel), loops, nest (worst nested iteration product)."""
    bad = []
    if len(body) > MAX_BODY: bad.append(f"body is {len(body)} characters (max {MAX_BODY})")
    if any(ord(ch) > 126 or (ord(ch) < 32 and ch not in "\n\t\r") for ch in body): bad.append("non-ASCII character")
    s = strip_comments(body)
    if "#" in s: bad.append("preprocessor lines (#) are not allowed")
    if "\\" in s: bad.append("backslash")
    words = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", s)
    for w in sorted(set(words)):
        if w in FORBIDDEN: bad.append(f"'{w}' is not allowed in an effect body (use src() / fxMask() / fxDepth() / the head library)")
        elif w.startswith("gl_"): bad.append(f"'{w}' is not allowed")
    if not re.search(r"\bvec4\s+fx\s*\(\s*vec2\s+\w+\s*\)", s): bad.append("missing  vec4 fx(vec2 u)")
    # loops: only  for (int i = A; i < B; i++)  with constant bounds; nested products are capped
    heads = [m.start() for m in re.finditer(r"\bfor\b", s)]
    loops = []
    for h in heads:
        m = LOOP.match(s, h)
        if not m: bad.append("loop must look like  for (int i = 0; i < N; i++)  with number bounds: " + s[h:h + 40].split("{")[0].strip()); continue
        a, op, b = int(m.group(2)), m.group(3), int(m.group(4)); n = b - a + (1 if op == "<=" else 0)
        if n < 0 or n > MAX_LOOP: bad.append(f"loop runs {n} times (max {MAX_LOOP})")
        loops.append((m.end(), max(n, 0)))
    # weights per character position: product of enclosing loop counts (a loop body is its {...} block or the single statement)
    mult = [1] * (len(s) + 1); nest = 1
    for end, n in loops:
        j = end
        while j < len(s) and s[j].isspace(): j += 1
        if j < len(s) and s[j] == "{":
            d = 0; k = j
            while k < len(s):
                d += (s[k] == "{") - (s[k] == "}")
                if d == 0: break
                k += 1
        else: k = s.find(";", j)
        for x in range(j, (k if k > 0 else len(s)) + 1): mult[x] *= n
    nest = max(mult) if loops else 1
    if nest > MAX_NEST: bad.append(f"nested loops run {nest} times per pixel (max {MAX_NEST})")
    reads = 0
    for m in re.finditer(r"\b(src|blurD|blurDir|fxMask|fxDepth)\s*\(", s): reads += READS[m.group(1)] * mult[m.start()]
    if reads > MAX_READS: bad.append(f"about {reads} texture reads per pixel (max {MAX_READS})")
    # ALU weight: tokens times their loop multiplier (rough; only used for the L / M / H guess)
    alu = sum(mult[m.start()] for m in re.finditer(r"[A-Za-z_]\w*\s*\(", s))
    return bad, {"reads": reads, "loops": len(loops), "nest": nest, "alu": alu}

def cost_guess(st):
    """L / M / H before a phone measured it (the Test Lab bench replaces it: library.json "cost")."""
    score = st["reads"] * 2 + st["alu"] * .25        # calibrated on the 2026-12-14 virtual bench (the 10 slowest = M/H)
    return "L" if score <= 30 else "M" if score <= 45 else "H"

def head(renderer): return open(os.path.join(VFX, "head", f"r{renderer}.glsl"), newline="").read()
def body(i): return open(os.path.join(VFX, "effects", i + ".glsl"), newline="").read()

def library():
    lib = json.load(open(os.path.join(VFX, "library.json")))
    return lib

def contract():
    return json.load(open(CONTRACT))

def sources(e_body, renderer_head):
    """(legacy, renderer2) fragment sources exactly as the app's FxShader builds them."""
    c = contract()
    return renderer_head + "\n" + e_body + "\n" + c["main_legacy"], renderer_head + "\n" + c["ext"] + e_body + "\n" + c["main"]

def check_meta(lib, bad):
    cats = [c[0] for c in lib["categories"]]; seen = set()
    if len(cats) != len(set(cats)): bad("vfx: duplicate category")
    if not os.path.exists(os.path.join(VFX, "head", f"r{lib['headRenderer']}.glsl")) or not 1 <= lib["headRenderer"] <= lib["fxRenderer"]: bad("vfx: head library vfx/head/r<headRenderer>.glsl missing")
    for e in lib["effects"]:
        i = e.get("id", "?"); w = "vfx " + i
        if not ID.fullmatch(str(i)) or i in seen: bad(w + ": bad or duplicate id")
        seen.add(i)
        if not isinstance(e.get("name"), str) or not 1 <= len(e["name"]) <= 40: bad(w + ": name")
        if e.get("cat") not in cats: bad(w + f": category {e.get('cat')} not in vfx categories")
        if e.get("kind", "video") not in KINDS: bad(w + ": kind")
        if not set(e.get("needs", [])) <= NEEDS[e.get("kind", "video")]: bad(w + ": needs")
        if not isinstance(e.get("rev"), int) or e["rev"] < 1: bad(w + ": rev")
        if not isinstance(e.get("fxRenderer"), int) or not 1 <= e["fxRenderer"] <= lib["fxRenderer"]: bad(w + f": fxRenderer (1..{lib['fxRenderer']})")
        if e.get("kind", "video") != "video" and e["fxRenderer"] < 2: bad(w + ": body / photo effects need fxRenderer 2")
        if len(e.get("tags", [])) > 16 or any(not isinstance(t, str) or len(t) > 24 for t in e.get("tags", [])): bad(w + ": tags (max 16, 24 chars)")
        if e.get("cost") not in (None, "L", "M", "H"): bad(w + ": cost")
        if e.get("trending") is not None and not (isinstance(e["trending"], int) and e["trending"] >= 1): bad(w + ": trending rank")
        ps = e.get("params", [])
        if len(ps) > 4: bad(w + ": at most 4 params (p0..p3)")
        for p in ps:
            if p.get("key") not in ("p0", "p1", "p2", "p3") or not (p["min"] <= p["default"] <= p["max"]) or not isinstance(p.get("label"), str): bad(w + f": param {p}")
        if not os.path.exists(os.path.join(VFX, "effects", i + ".glsl")): bad(w + ": no vfx/effects/" + i + ".glsl")

def head_for(lib, e):
    """Effects are compiled against the head of the newest renderer the library targets (heads only ever add functions)."""
    return head(lib["headRenderer"])

def published(lib, e):
    """(file bytes, catalog entry fields without file/sha) of one effect."""
    b = body(e["id"])
    doc = {"format": 1, "id": e["id"], "name": e["name"], "kind": e.get("kind", "video"), "fxRenderer": e["fxRenderer"], "rev": e["rev"],
           "body": b, "params": e.get("params", [])}
    return json.dumps(doc, separators=(",", ":"), sort_keys=True).encode(), b

def publish(out_dir, bundle_path, lock_path, today):
    """Writes motions/vfx/<id>.json and app-bundle/vfx.json; returns (catalog entries, categories). Refuses a changed body without a rev bump."""
    lib = library(); errs = []
    check_meta(lib, errs.append)
    if errs: raise SystemExit("vfx/library.json:\n  " + "\n  ".join(errs))
    lock = json.load(open(lock_path)) if os.path.exists(lock_path) else {}
    os.makedirs(out_dir, exist_ok=True)
    entries = []; keep = set(); items = []
    for e in lib["effects"]:
        fb, b = published(lib, e)
        bad, st = static_check(b)
        if bad: raise SystemExit(f"vfx {e['id']}: " + "; ".join(bad))
        bh = hashlib.sha256(b.encode()).hexdigest()
        old = lock.get(e["id"])
        if old and old["body"] != bh and old["rev"] >= e["rev"]: raise SystemExit(f"vfx {e['id']}: the shader changed, so raise its rev in vfx/library.json (now {e['rev']})")
        lock[e["id"]] = {"rev": e["rev"], "body": bh}
        fn = e["id"] + ".json"; open(os.path.join(out_dir, fn), "wb").write(fb); keep.add(fn)
        cost = e.get("cost") or cost_guess(st)
        ce = {"id": e["id"], "name": e["name"], "kind": e.get("kind", "video"), "category": e["cat"], "tags": e.get("tags", []), "kids": e.get("kids", False),
              "fxRenderer": e["fxRenderer"], "rev": e["rev"], "needs": e.get("needs", []), "cost": cost, "params": e.get("params", []),
              "file": "vfx/" + fn, "bytes": len(fb), "sha256": hashlib.sha256(fb).hexdigest(), "added": e.get("added", today), "core": bool(e.get("core"))}
        if e.get("trending"): ce["trending"] = e["trending"]
        entries.append(ce)
        if e.get("core"):
            it = {"id": e["id"], "name": e["name"], "cat": e["cat"], "body": b, "tags": e.get("tags", []), "kids": e.get("kids", False), "rev": e["rev"],
                  "fxRenderer": e["fxRenderer"], "kind": e.get("kind", "video"), "cost": cost, "params": e.get("params", [])}
            if e.get("trending"): it["trending"] = e["trending"]
            items.append(it)
    for f in os.listdir(out_dir):
        if f.endswith(".json") and f not in keep: os.remove(os.path.join(out_dir, f))
    lock = {k: v for k, v in lock.items() if k in {e["id"] for e in lib["effects"]}} | {k: v for k, v in lock.items() if k not in {e["id"] for e in lib["effects"]}}
    json.dump(dict(sorted(lock.items())), open(lock_path, "w"), indent=1)
    bundle = {"cats": lib["categories"], "head": head(lib["headRenderer"]), "items": items}
    json.dump(bundle, open(bundle_path, "w"), separators=(",", ":"), sort_keys=True)
    return entries, lib["categories"]

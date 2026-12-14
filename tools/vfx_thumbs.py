#!/usr/bin/env python3
"""Moving thumbnails for the Effects track's video effects (Effects 2.0, step E4).

One sprite sheet per effect (WebP, vfx.THUMB: 24 frames, 6 per row, square tiles, played at 12 fps = a 2 s loop of the effect at
amount 0.8 on a 2 s layer), drawn with the app's own renderer-2 program (tools/vfx_render.py) on the bright kid-friendly sample picture
(tools/assets/sample.png, the same one the effect-animation thumbnails use). generate.py writes motions/vfx-thumbs/<id>.webp (listed as
"thumb" with sha256 in the catalog) and copies the core ones to app-bundle/vfx-thumbs/ for the APK.
Standalone: python3 tools/vfx_thumbs.py [--sheet out.png] [ids...]   (--sheet: one contact sheet with frame 0, 6, 12, 18 of each effect)"""
import os, sys, io, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vfx
QUALITY = 58
MAX_BYTES = 40 * 1024
AMOUNT = .8

def times():
    t = vfx.THUMB; return [i / t["fps"] for i in range(t["frames"])]

def frames(e_id, src, size=None):
    import vfx_render as vr
    from PIL import Image
    s = size or vfx.THUMB["size"]
    img = vr.sample_image(s, s)
    loop = vfx.THUMB["frames"] / vfx.THUMB["fps"]
    return [vr.ctx().draw(src, s, s, t, amount=AMOUNT, dur=loop, seed=e_id, img=img) for t in times()]

def sprite(e_id, src):
    from PIL import Image
    t = vfx.THUMB; s = t["size"]; rows = (t["frames"] + t["cols"] - 1) // t["cols"]
    sheet = Image.new("RGB", (t["cols"] * s, rows * s))
    for i, f in enumerate(frames(e_id, src)):
        sheet.paste(Image.fromarray(f), ((i % t["cols"]) * s, (i // t["cols"]) * s))
    for q in (QUALITY, 50, 42, 34):      # busy patterns (halftone, TV static) step down in quality to stay under MAX_BYTES
        b = io.BytesIO(); sheet.save(b, "WEBP", quality=q, method=6)
        if b.tell() <= MAX_BYTES: break
    return b.getvalue()

def build(lib, out_dir, bundle_dir):
    """Writes every effect's sprite; returns {id: bytes}. Stale files (not "_"-prefixed) are removed."""
    os.makedirs(out_dir, exist_ok=True); os.makedirs(bundle_dir, exist_ok=True)
    hd = vfx.head(lib["headRenderer"]); keep = set(); bkeep = set(); out = {}
    for e in lib["effects"]:
        _, v2 = vfx.sources(vfx.body(e["id"]), hd)
        b = sprite(e["id"], v2); fn = e["id"] + ".webp"
        open(os.path.join(out_dir, fn), "wb").write(b); keep.add(fn); out[e["id"]] = b
        if e.get("core"): open(os.path.join(bundle_dir, fn), "wb").write(b); bkeep.add(fn)
    for d, k in ((out_dir, keep), (bundle_dir, bkeep)):
        for f in os.listdir(d):
            if f.endswith(".webp") and f not in k and not f.startswith("_"): os.remove(os.path.join(d, f))
    return out

def contact(lib, path, ids=None):
    """Contact sheet: name + 4 moments of each effect, 6 effects per row."""
    from PIL import Image, ImageDraw
    hd = vfx.head(lib["headRenderer"]); s = vfx.THUMB["size"]
    es = [e for e in lib["effects"] if not ids or e["id"] in ids]
    per = 6; cw = 4 * s + 12; chh = s + 22
    sheet = Image.new("RGB", (per * cw, ((len(es) + per - 1) // per) * chh), (24, 24, 30)); d = ImageDraw.Draw(sheet)
    for n, e in enumerate(es):
        _, v2 = vfx.sources(vfx.body(e["id"]), hd)
        fr = frames(e["id"], v2)
        x0 = (n % per) * cw; y0 = (n // per) * chh
        d.text((x0 + 2, y0 + 4), e["name"], fill=(255, 210, 80))
        for k, i in enumerate((0, 6, 12, 18)): sheet.paste(Image.fromarray(fr[i]), (x0 + k * s, y0 + 20))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); sheet.save(path)

if __name__ == "__main__":
    a = sys.argv[1:]; lib = vfx.library()
    if a[:1] == ["--sheet"]: contact(lib, a[1], set(a[2:])); print("sheet:", a[1])
    else:
        r = build(lib, os.path.join(HERE, "..", "motions", "vfx-thumbs"), os.path.join(HERE, "..", "app-bundle", "vfx-thumbs"))
        print(len(r), "sprites,", sum(map(len, r.values())) // 1024, "KB")

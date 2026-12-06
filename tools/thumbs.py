"""Animated thumbnails for effect animations: one sprite sheet per effect (WebP, FRAMES frames in a COLS-wide grid, played at FPS),
rendered with the app's own shader on the sample picture. Sprite sheets decode once into a single small bitmap, so a big grid of
looping tiles costs no video decoders and no per-frame decoding (robust on every Android version the app supports)."""
import os, sys, io, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SIZE = 112; FRAMES = 24; COLS = 6; FPS = 15; QUALITY = 65
IN_FRAMES = 17          # In: the effect plays over 17 frames, then rests; Out: rests, then leaves; Combo: whole loop
COMBO_SEC = 3.2

def phases(p):
    k = p["kind"]
    if k == "combo": return [(i / FRAMES, i / FRAMES * COMBO_SEC) for i in range(FRAMES)]
    dur = p.get("dur", 1000) / 1000
    act = [i / (IN_FRAMES - 1) for i in range(IN_FRAMES)]; rest = FRAMES - IN_FRAMES
    if k == "in": us = act + [1.0] * rest
    else: us = [0.0] * rest + act
    return [(u, u * dur) for u in us]

def sprite(p, img=None):
    import fx_render as fr
    from PIL import Image
    if img is None:
        img = np.asarray(Image.open(os.path.join(HERE, "assets", "sample.png")).convert("RGB").resize((SIZE, SIZE), Image.LANCZOS))
    rows = (FRAMES + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * SIZE, rows * SIZE))
    for i, (u, sec) in enumerate(phases(p)):
        f = fr.frame(p, u, img, SIZE, SIZE, sec)
        sheet.paste(Image.fromarray(f), ((i % COLS) * SIZE, (i // COLS) * SIZE))
    b = io.BytesIO(); sheet.save(b, "WEBP", quality=QUALITY, method=6)
    return b.getvalue()

def meta(body, file):
    return {"file": file, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "frames": FRAMES, "cols": COLS, "fps": FPS, "size": SIZE}

if __name__ == "__main__":
    import generate
    out = os.path.join(HERE, "..", "motions", "thumbs"); os.makedirs(out, exist_ok=True)
    for p, core, added in generate.load_library():
        if p.get("renderer", 1) >= 4 and (len(sys.argv) < 2 or p["id"] in sys.argv[1:]):
            open(os.path.join(out, p["id"] + ".webp"), "wb").write(sprite(p)); print(p["id"])

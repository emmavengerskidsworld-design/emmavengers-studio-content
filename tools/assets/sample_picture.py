"""Original sample picture for thumbnails / showreels (drawn procedurally; no outside assets)."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math, sys
def scene(W, H):
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    sky = np.stack([0.30 + 0.5 * y + 0 * x, 0.55 + 0.35 * y + 0 * x, 0.95 - 0.1 * y + 0 * x], -1)
    img = Image.fromarray((np.clip(sky, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    s = min(W, H)
    # sun with halo
    cx, cy, r = W * .74, H * .24, s * .11
    for k in range(10, 0, -1): d.ellipse([cx - r * (1 + k * .12), cy - r * (1 + k * .12), cx + r * (1 + k * .12), cy + r * (1 + k * .12)], fill=(255, 236, 140, 14))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 64, 255))
    # clouds
    for (ax, ay, k) in [(.2, .17, 1), (.45, .3, .8), (.88, .42, .7)]:
        for dx, dy, rr in [(-.06, 0, .05), (0, -.02, .065), (.06, 0, .05), (0, .015, .05)]:
            X, Y, R = W * ax + dx * s * k * 1.4, H * ay + dy * s * k, rr * s * k
            d.ellipse([X - R * 1.3, Y - R, X + R * 1.3, Y + R], fill=(255, 255, 255, 235))
    # hills
    for i, (base, amp, col) in enumerate([(.62, .05, (86, 190, 96)), (.72, .06, (52, 160, 80)), (.84, .04, (30, 125, 62))]):
        pts = [(0, H)] + [(X, H * (base + amp * math.sin(X / W * 6.3 * (1 + i * .4) + i))) for X in np.linspace(0, W, 60)] + [(W, H)]
        d.polygon(pts, fill=col + (255,))
    # flowers
    rng = np.random.default_rng(3)
    for _ in range(int(60 * W * H / 1e6) + 25):
        X, Y = rng.uniform(0, W), rng.uniform(H * .8, H)
        R = s * rng.uniform(.006, .012); c = [(255, 90, 120), (255, 220, 70), (255, 255, 255), (190, 120, 255)][rng.integers(4)]
        d.ellipse([X - R, Y - R, X + R, Y + R], fill=c + (255,))
    # hot-air balloon
    bx, by, br = W * .32, H * .46, s * .13
    stripes = [(232, 64, 64), (255, 196, 48), (64, 150, 232), (120, 200, 90)]
    d.ellipse([bx - br, by - br * 1.15, bx + br, by + br * 1.05], fill=stripes[0] + (255,))
    for i in range(1, 6, 2):
        w_ = br * (1 - i / 6)
        d.ellipse([bx - w_, by - br * 1.15, bx + w_, by + br * 1.05], fill=stripes[(i // 2 + 1) % 4] + (255,))
    d.polygon([(bx - br * .55, by + br * .85), (bx + br * .55, by + br * .85), (bx + br * .22, by + br * 1.3), (bx - br * .22, by + br * 1.3)], fill=(200, 60, 60, 255))
    d.line([(bx - br * .2, by + br * 1.3), (bx - br * .16, by + br * 1.55)], fill=(80, 50, 30, 255), width=max(1, int(s * .004)))
    d.line([(bx + br * .2, by + br * 1.3), (bx + br * .16, by + br * 1.55)], fill=(80, 50, 30, 255), width=max(1, int(s * .004)))
    d.rectangle([bx - br * .2, by + br * 1.55, bx + br * .2, by + br * 1.8], fill=(150, 95, 45, 255))
    # highlight
    d.ellipse([bx - br * .7, by - br * .9, bx - br * .25, by - br * .2], fill=(255, 255, 255, 60))
    return img
if __name__ == "__main__":
    scene(720, 720).save("sample_sq.png"); scene(1080, 1920).save("sample_916.png"); scene(1920, 1080).save("sample_169.png")

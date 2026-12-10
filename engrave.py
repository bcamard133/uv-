"""Turn the reference photos into round brass line-engraving cameos (RGBA PNG)."""
import numpy as np
from PIL import Image, ImageOps, ImageFilter

SRC = "refs_src"
OUT = "cameos"
N = 640          # cameo size in px
PERIOD = 7       # engraving line spacing in px
BRASS = (176, 141, 87)

# (file, x0, y0, square size) framing each player and their Tele
CROPS = [
    ("4788d80e", 0, 110, 385),
    ("e940d0f3", 0, 30, 403),
    ("cb3978b0", 70, 10, 480),
    ("280b9a41", 100, 40, 636),
    ("1671f0f8", 0, 70, 450),
    ("6102f874", 95, 0, 365),
    ("a747530d", 5, 125, 470),
    ("4a5d9539", 0, 0, 476),
]

yy, xx = np.mgrid[0:N, 0:N]
r = np.hypot(xx - N / 2, yy - N / 2) / (N / 2)
# soft circular vignette: full detail in the middle, fades to paper at the rim
vign = np.clip((1.0 - r) / 0.22, 0, 1)

for i, (name, x0, y0, s) in enumerate(CROPS, 1):
    im = Image.open(f"{SRC}/{name}-image.jpg").convert("L")
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((N, N), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1).filter(ImageFilter.GaussianBlur(1.2))
    d = 1.0 - np.asarray(im, dtype=float) / 255.0      # darkness 0..1
    d = np.clip((d - 0.12) / 0.8, 0, 1) ** 1.6 * 0.95 * vign
    # engraving: diagonal lines whose width follows darkness
    phase = ((xx * 0.42 + yy) % PERIOD) / PERIOD       # 0..1 across each line
    dist = np.abs(phase - 0.5) * 2                      # 0 at line centre
    ink = np.clip((d - dist) * 4 + 0.5, 0, 1)           # anti-aliased threshold
    ink[r > 1] = 0
    rgba = np.zeros((N, N, 4), dtype=np.uint8)
    rgba[..., :3] = BRASS
    rgba[..., 3] = (ink * 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(f"{OUT}/cameo_{i}.png")
    print("cameo", i)

"""Blend the 8 reference photos into one engraved montage for the Tele back.

Output: montage.png (RGBA, transparent where no ink), sized to the body
artboard at 3 px per unit (1000 x 1260 units -> 3000 x 3780 px).
"""
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw

SRC = "refs_src"
S = 3                                   # px per artboard unit
W, H = 1000 * S, 1260 * S
PERIOD = 7.0                            # engraving line spacing (px)
BRASS = np.array([176, 141, 87], float)
CHAR = np.array([43, 43, 43], float)

BODY = ("M 430 118 C 405 245 335 300 225 300 C 125 300 82 380 95 470 "
        "C 108 560 150 600 140 680 C 125 800 62 900 80 1030 "
        "C 100 1172 250 1232 500 1232 C 750 1232 900 1172 920 1030 "
        "C 938 900 875 800 860 680 C 850 600 892 560 905 470 "
        "C 922 300 875 140 765 78 C 680 38 598 58 572 118 Z")

# file, crop (x0, y0, size), placement centre (units), placed size (units)
PHOTOS = [
    ("cb3978b0", (70, 10, 480),  (500, 665), 560),   # hero, centre
    ("e940d0f3", (0, 30, 403),   (285, 470), 360),
    ("4a5d9539", (0, 0, 476),    (715, 470), 360),
    ("280b9a41", (100, 40, 636), (250, 865), 400),
    ("6102f874", (95, 0, 365),   (760, 855), 380),
    ("4788d80e", (0, 110, 385),  (330, 1080), 340),
    ("a747530d", (5, 125, 470),  (670, 1080), 340),
    ("1671f0f8", (0, 70, 450),   (775, 235), 300),   # in the horn
]


def body_mask():
    """Rasterise the body outline by sampling the cubic path."""
    tok = BODY.replace("Z", "").split()
    pts, i, cur = [], 0, None
    while i < len(tok):
        if tok[i] == "M":
            cur = (float(tok[i+1]), float(tok[i+2])); pts.append(cur); i += 3
        elif tok[i] == "C":
            p1 = (float(tok[i+1]), float(tok[i+2])); p2 = (float(tok[i+3]), float(tok[i+4]))
            p3 = (float(tok[i+5]), float(tok[i+6]))
            for t in np.linspace(0, 1, 40)[1:]:
                x = (1-t)**3*cur[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t**2*p2[0] + t**3*p3[0]
                y = (1-t)**3*cur[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t**2*p2[1] + t**3*p3[1]
                pts.append((x, y))
            cur = p3; i += 7
        else:
            i += 1
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(x*S, y*S) for x, y in pts], fill=255)
    # pull the art in from the edge so it fades before the border lines
    m = m.filter(ImageFilter.MinFilter(1)).resize((W//4, H//4)).filter(ImageFilter.GaussianBlur(14)).resize((W, H))
    a = np.asarray(m, float) / 255
    return np.clip((a - 0.55) / 0.45, 0, 1)


def photo_layer(name, crop, centre, size):
    x0, y0, s = crop
    n = int(size * S)
    im = Image.open(f"{SRC}/{name}-image.jpg").convert("L").crop((x0, y0, x0+s, y0+s))
    im = ImageOps.autocontrast(im.resize((n, n), Image.LANCZOS), cutoff=1).filter(ImageFilter.GaussianBlur(1.5))
    d = 1 - np.asarray(im, float) / 255
    # local contrast: flatten big dark stage backgrounds, keep the players
    blur = np.asarray(Image.fromarray((d*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(n/14)), float) / 255
    d = np.clip((d - 0.6 * blur) / 0.55, 0, 1) ** 1.2
    yy, xx = np.mgrid[0:n, 0:n]
    r = np.hypot(xx - n/2, yy - n/2) / (n/2)
    feather = np.clip((1 - r) / 0.55, 0, 1) ** 1.4      # soft edge, no hard frame
    layer = np.zeros((H, W))
    cx, cy = int(centre[0]*S - n/2), int(centre[1]*S - n/2)
    ys, xs = max(0, cy), max(0, cx)
    ye, xe = min(H, cy+n), min(W, cx+n)
    layer[ys:ye, xs:xe] = (d*feather)[ys-cy:ye-cy, xs-cx:xe-cx]
    return layer


def main():
    D = np.zeros((H, W))
    for p in PHOTOS:
        D = 1 - (1 - D) * (1 - 0.9 * photo_layer(*p))   # multiply blend

    yy, xx = np.mgrid[0:H, 0:W] / S
    # keep the neck plate and ferrule zones clean, soft light from the plate
    plate = np.clip((np.hypot((xx-500)/1.0, (yy-210)/1.3) - 95) / 70, 0, 1)
    ferr = np.clip((np.hypot((xx-500)/2.2, (yy-1005)) - 22) / 30, 0, 1)
    beam = 1 - 0.3 * np.clip(1 - np.abs(xx-500) / (40 + (yy-290).clip(0)*0.45), 0, 1) * (yy > 290)
    D = D * plate * ferr * beam * body_mask()

    # unify everything as a single engraving: diagonal lines, width = tone
    phase = ((xx*S*0.36 + yy*S) % PERIOD) / PERIOD
    dist = np.abs(phase - 0.5) * 2
    ink = np.clip((np.clip(D * 1.25, 0, 1) - dist) * 5, 0, 1)

    t = 0.45 * np.clip((D - 0.75) / 0.25, 0, 1)[..., None]        # deepest shadows go charcoal
    rgb = BRASS * (1 - t) + CHAR * t
    out = np.dstack([rgb, ink * 255]).astype(np.uint8)
    Image.fromarray(out, "RGBA").save("montage.png", optimize=True)
    print("montage.png", out.shape)


if __name__ == "__main__":
    main()

"""Matte white Telecaster back: art deco / banknote engraving UV print design.

Run: python3 make.py  ->  tele_back_mockup.svg (preview, with hardware)
                          tele_back_print.svg  (print layer only, transparent)
"""
import math

W, H = 1000, 1260
BRASS = "#B08D57"
BRASS_D = "#7E6135"
CHAR = "#2B2B2B"
WHITE = "#F5F2EB"

BODY = ("M 430 118 C 405 245 335 300 225 300 C 125 300 82 380 95 470 "
        "C 108 560 150 600 140 680 C 125 800 62 900 80 1030 "
        "C 100 1172 250 1232 500 1232 C 750 1232 900 1172 920 1030 "
        "C 938 900 875 800 860 680 C 850 600 892 560 905 470 "
        "C 922 300 875 140 765 78 C 680 38 598 58 572 118 Z")

CX, CY = 500, 655  # medallion centre
PLATE_Y = 290      # bottom of neck plate, sunburst origin


def poly(pts, **a):
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" {attrs}/>'


def rosette(R, A, n, copies, sw, op, color=BRASS, squash=1.0, B=0.0, m=0):
    out = []
    for j in range(copies):
        ph = j * 2 * math.pi / copies
        pts = []
        for i in range(1441):
            t = i / 1440 * 2 * math.pi
            r = R + A * math.sin(n * t + ph) + (B * math.sin(m * t - ph * 2) if m else 0)
            pts.append((CX + r * math.cos(t), CY + r * math.sin(t) * squash))
        out.append(poly(pts, stroke=color, stroke_width=sw, opacity=op))
    return "\n".join(out)


def ring(r, sw, op=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{BRASS}" stroke-width="{sw}" opacity="{op}"{d}/>'


def beads(r, n, size):
    return "".join(f'<circle cx="{CX + r*math.cos(2*math.pi*i/n):.1f}" cy="{CY + r*math.sin(2*math.pi*i/n):.1f}" r="{size}" fill="{BRASS}"/>' for i in range(n))


def sunburst():
    out = []
    n = 181
    for i in range(n):
        ang = math.radians(8 + i * 164 / (n - 1))
        L = (1100, 760, 900, 760)[i % 4]
        sw = 0.9 if i % 4 == 0 else 0.4
        x, y = 500 + L * math.cos(ang), PLATE_Y + L * math.sin(ang)
        out.append(f'<line x1="500" y1="{PLATE_Y}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BRASS}" stroke-width="{sw}"/>')
    return "\n".join(out)


def deco_fan(cx, cy, r, flip=1):
    out = []
    for k in range(4):
        rr = r - k * r * 0.2
        out.append(f'<path d="M {cx-rr} {cy} A {rr} {rr} 0 0 {1 if flip>0 else 0} {cx+rr} {cy}" fill="none" stroke="{BRASS}" stroke-width="{1.4 if k==0 else .7}"/>')
    for i in range(13):
        a = math.radians(180 + i * 15) * flip
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a)*flip:.1f}" stroke="{BRASS}" stroke-width=".6"/>')
    out.append(f'<path d="M {cx} {cy-9*flip} L {cx+9} {cy} L {cx} {cy+9*flip} L {cx-9} {cy} Z" fill="{BRASS}"/>')
    return "\n".join(out)


def chevrons(cx, cy, count, w, gap, flip=1):
    out = []
    for i in range(count):
        y = cy + i * gap * flip
        ww = w - i * 14
        out.append(f'<polyline points="{cx-ww},{y} {cx},{y+ww*0.32*flip:.1f} {cx+ww},{y}" fill="none" stroke="{BRASS}" stroke-width="{1.2 if i==0 else .6}"/>')
    return "\n".join(out)


def engraved_tele():
    """Vertical Tele silhouette, line-engraved, centred in the medallion."""
    s = 0.2
    bx, by = 500, 713  # body centre
    T = f"translate({bx} {by}) scale({s}) translate(-500 -680)"
    lines = "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="{BRASS}" stroke-width="{0.55/s:.2f}"/>'
                    for y in range(0, 1300, 13))
    neck_top = by + (118 - 680) * s  # neck pocket in page coords
    neck_len = 150
    nx0, nx1 = 500 - 21, 500 + 21
    head = (f"M {nx0} {neck_top - neck_len} L {nx0-4} {neck_top-neck_len-78} "
            f"C {nx0-6} {neck_top-neck_len-96} {nx0+10} {neck_top-neck_len-104} {nx0+24} {neck_top-neck_len-98} "
            f"L {nx1+16} {neck_top-neck_len-40} C {nx1+22} {neck_top-neck_len-30} {nx1+6} {neck_top-neck_len-18} {nx1} {neck_top-neck_len-12} Z")
    frets = "".join(f'<line x1="{nx0}" y1="{neck_top - neck_len + d:.1f}" x2="{nx1}" y2="{neck_top - neck_len + d:.1f}" stroke="{BRASS}" stroke-width=".7"/>'
                    for d in [neck_len * (1 - 2 ** (-k / 12)) * 1.75 for k in range(1, 22)] if d < neck_len)
    tuners = "".join(f'<circle cx="{nx0+7}" cy="{neck_top-neck_len-18-k*12:.1f}" r="4" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width=".6"/>' for k in range(6))
    strings = "".join(f'<line x1="{500-12+k*4.8:.1f}" y1="{neck_top-neck_len-4}" x2="{500-12+k*4.8:.1f}" y2="{by+92}" stroke="{BRASS_D}" stroke-width=".35"/>' for k in range(6))
    return f'''
<g>
  <!-- knock-out so the rosette does not run through the guitar -->
  <g transform="{T}"><path d="{BODY}" fill="{WHITE}" stroke="{WHITE}" stroke-width="{18/s:.0f}"/></g>
  <rect x="{nx0-14}" y="{neck_top-neck_len-108}" width="{nx1-nx0+46}" height="{neck_len+112}" rx="8" fill="{WHITE}"/>
  <!-- engraved body -->
  <g transform="{T}">
    <clipPath id="tb"><path d="{BODY}"/></clipPath>
    <g clip-path="url(#tb)">{lines}</g>
    <path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width="{2.2/s:.1f}"/>
    <path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width="{0.6/s:.1f}" transform="translate(500 680) scale(.93) translate(-500 -680)"/>
    <path d="M 330 380 L 600 380 L 640 470 L 640 760 L 520 880 L 300 860 L 300 420 Z" fill="{WHITE}" stroke="{BRASS}" stroke-width="{1.4/s:.1f}"/>
    <rect x="455" y="430" width="90" height="170" rx="18" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="{.8/s:.1f}"/>
    <path d="M 405 820 L 595 820 L 595 1090 L 405 1090 Z" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="{.8/s:.1f}"/>
    <rect x="450" y="870" width="100" height="120" rx="10" fill="{WHITE}" stroke="{BRASS_D}" stroke-width="{.8/s:.1f}"/>
    <rect x="660" y="820" width="70" height="300" rx="35" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="{.8/s:.1f}"/>
    <circle cx="695" cy="900" r="22" fill="{WHITE}"/><circle cx="695" cy="1040" r="22" fill="{WHITE}"/>
  </g>
  <!-- neck + headstock -->
  <rect x="{nx0}" y="{neck_top-neck_len}" width="{nx1-nx0}" height="{neck_len+4}" fill="{WHITE}" stroke="{BRASS}" stroke-width="1.6"/>
  {frets}
  <path d="{head}" fill="{WHITE}" stroke="{BRASS}" stroke-width="1.6"/>
  {tuners}
  {strings}
</g>'''


def ferrules():
    out = [f'<path d="M 410 1032 Q 500 1058 590 1032" fill="none" stroke="{BRASS}" stroke-width=".8"/>']
    for i in range(6):
        x = 435 + i * 26
        y = 1000 + (8 if i % 2 else 0)
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="1"/>'
                   f'<circle cx="{x}" cy="{y}" r="3" fill="{BRASS_D}"/>')
    return "\n".join(out)


import base64


def cameos():
    out = []
    RING, CR = 278, 74
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        x, y = CX + RING * math.cos(a), CY + RING * math.sin(a)
        b64 = base64.b64encode(open(f"cameos/cameo_{k+1}.png", "rb").read()).decode()
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{CR+10}" fill="{WHITE}"/>'
            f'<image href="data:image/png;base64,{b64}" x="{x-CR:.1f}" y="{y-CR:.1f}" width="{2*CR}" height="{2*CR}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{CR+3}" fill="none" stroke="{BRASS}" stroke-width="1.4"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{CR+7}" fill="none" stroke="{BRASS}" stroke-width=".5"/>'
            + "".join(f'<circle cx="{x+(CR+10)*math.cos(2*math.pi*i/48):.1f}" cy="{y+(CR+10)*math.sin(2*math.pi*i/48):.1f}" r="1" fill="{BRASS}"/>' for i in range(48)))
    return "".join(out)


DEFS = f'''
<defs>
  <linearGradient id="brassG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#DCC28F"/><stop offset=".5" stop-color="{BRASS}"/><stop offset="1" stop-color="{BRASS_D}"/>
  </linearGradient>
  <radialGradient id="burstFade" cx="500" cy="{PLATE_Y}" r="900" gradientUnits="userSpaceOnUse">
    <stop offset=".08" stop-color="#000"/><stop offset=".22" stop-color="#fff"/><stop offset=".62" stop-color="#fff" stop-opacity=".55"/><stop offset=".85" stop-color="#000"/>
  </radialGradient>
  <mask id="burstM"><rect width="{W}" height="{H}" fill="url(#burstFade)"/></mask>
  <clipPath id="bodyClip"><path d="{BODY}"/></clipPath>
</defs>'''


def art():
    return f'''
<g clip-path="url(#bodyClip)">
  <g mask="url(#burstM)" opacity=".38">{sunburst()}</g>
  <!-- medallion -->
  <circle cx="{CX}" cy="{CY}" r="190" fill="{WHITE}"/>
  {ring(190, 1.4)}{ring(185, .5)}{beads(178, 90, 1.3)}{ring(171, .5)}
  {rosette(146, 16, 22, 16, .38, .75)}
  {ring(118, .7)}{ring(114, .4, 1, "1.5 3")}
  {rosette(98, 8, 14, 10, .3, .5)}
  <!-- deco framing -->
  {deco_fan(500, 1120, 62)}
  {chevrons(500, 1140, 3, 70, 11)}
</g>
{engraved_tele()}
<g clip-path="url(#bodyClip)">{cameos()}</g>
<!-- inset borders -->
<g transform="translate(500 680) scale(0.945) translate(-500 -680)"><path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width="1.6"/></g>
<g transform="translate(500 680) scale(0.928) translate(-500 -680)"><path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width=".6"/></g>
<g transform="translate(500 680) scale(0.915) translate(-500 -680)"><path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width=".6" stroke-dasharray="1.5 4"/></g>
'''


HARDWARE = f'''
<rect x="440" y="128" width="120" height="162" rx="10" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="2"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6f5530"/>' for x, y in [(460, 150), (540, 150), (460, 268), (540, 268)])}
{ferrules()}'''

head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'

mock = f'''{head}{DEFS}
<rect width="{W}" height="{H}" fill="#2a2826"/>
<path d="{BODY}" fill="{WHITE}"/>
{art()}
{HARDWARE}
</svg>'''

# print layer: art only, white knock-outs removed so the body shows through
printable = (f'{head}{DEFS}{art()}</svg>'
             .replace(f'fill="{WHITE}"', 'fill="none"', 0))

open("tele_back_mockup.svg", "w").write(mock)
open("tele_back_print.svg", "w").write(printable)
print("written")

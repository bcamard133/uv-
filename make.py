import math

W, H = 1000, 1260
BRASS = "#B08D57"
BRASS_D = "#8A6A3A"
CHAR = "#2B2B2B"
WHITE = "#F5F2EB"

BODY = ("M 430 118 C 405 245 335 300 225 300 C 125 300 82 380 95 470 "
        "C 108 560 150 600 140 680 C 125 800 62 900 80 1030 "
        "C 100 1172 250 1232 500 1232 C 750 1232 900 1172 920 1030 "
        "C 938 900 875 800 860 680 C 850 600 892 560 905 470 "
        "C 922 300 875 140 765 78 C 680 38 598 58 572 118 Z")

CX, CY = 500, 640  # focal centre


def guilloche():
    out = []
    for ring, (R, a, k, n, op) in enumerate([
        (300, 14, 18, 7, .55), (262, 9, 24, 6, .45), (338, 7, 30, 5, .35)]):
        for j in range(n):
            ph = j * (2 * math.pi / k) / n
            pts = []
            for i in range(721):
                t = i / 720 * 2 * math.pi
                r = R + a * math.sin(k * t + ph) + 3 * math.sin(3 * k * t)
                pts.append(f"{CX + r*math.cos(t):.1f},{CY + r*math.sin(t)*1.05:.1f}")
            out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BRASS}" '
                       f'stroke-width="0.7" opacity="{op}"/>')
    return "\n".join(out)


def rays():
    ox, oy = 500, 292
    out = []
    n = 61
    for i in range(n):
        ang = math.radians(28 + i * (124 / (n - 1)))
        L = 900 if i % 2 == 0 else 620
        w = 1.1 if i % 4 == 0 else 0.6
        x, y = ox + L * math.cos(ang), oy + L * math.sin(ang)
        out.append(f'<line x1="{ox}" y1="{oy}" x2="{x:.1f}" y2="{y:.1f}" '
                   f'stroke="{BRASS}" stroke-width="{w}"/>')
    return "\n".join(out)


def ferrules():
    out = []
    for i in range(6):
        x = 435 + i * 26
        y = 1000 + (8 if i % 2 else 0)
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="1"/>'
                   f'<circle cx="{x}" cy="{y}" r="3" fill="{BRASS_D}"/>')
    return "\n".join(out)


def stars():
    out = []
    import random
    random.seed(7)
    for _ in range(26):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(360, 420)
        x, y = CX + r * math.cos(a), CY + r * math.sin(a) * 1.05
        s = random.uniform(3, 7)
        out.append(f'<path d="M{x:.1f} {y-s:.1f} L{x+s*.25:.1f} {y:.1f} L{x:.1f} {y+s:.1f} L{x-s*.25:.1f} {y:.1f} Z '
                   f'M{x-s:.1f} {y:.1f} L{x:.1f} {y+s*.25:.1f} L{x+s:.1f} {y:.1f} L{x:.1f} {y-s*.25:.1f} Z" fill="{BRASS}" opacity=".7"/>')
    return "\n".join(out)


# Faceless guitarist, waist up
FIG = ("M 500 392 C 535 392 552 420 552 455 C 556 490 566 520 580 545 "
       "C 615 552 640 566 652 590 C 668 625 676 680 680 730 "
       "C 683 770 676 800 660 812 C 640 822 610 800 598 780 "
       "L 602 880 L 398 880 L 404 740 "
       "C 390 750 345 790 318 830 C 305 845 285 835 286 818 "
       "C 287 802 300 795 308 790 C 315 760 318 730 330 700 C 345 660 375 620 398 600 "
       "C 404 575 415 556 420 545 C 434 520 444 490 448 455 "
       "C 448 420 465 392 500 392 Z")
HAIR = ("M 500 384 C 548 384 568 420 566 462 C 566 505 586 540 596 565 "
        "C 570 560 556 548 548 530 C 545 505 540 480 532 470 "
        "C 520 488 510 520 502 548 C 494 520 484 488 470 470 "
        "C 460 480 456 505 452 530 C 444 548 430 560 404 565 "
        "C 414 540 434 505 434 462 C 432 420 452 384 500 384 Z")


def guitar():
    # Tele held sideways: body on the right, neck running left, slight upward tilt
    return f'''
<g transform="translate(585 775) rotate(-8)">
  <g transform="rotate(-90) scale(0.2) translate(-500 -680)">
    <path d="{BODY}" fill="{WHITE}" stroke="{BRASS}" stroke-width="10"/>
    <path d="M 300 420 L 700 420 L 720 700 L 560 760 L 300 700 Z" fill="none" stroke="{BRASS}" stroke-width="7"/>
    <rect x="460" y="430" width="80" height="150" rx="14" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="6"/>
    <rect x="420" y="800" width="160" height="250" rx="10" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="6"/>
    <circle cx="700" cy="900" r="22" fill="url(#brassG)"/><circle cx="700" cy="980" r="22" fill="url(#brassG)"/>
  </g>
  <rect x="-345" y="-11" width="235" height="22" fill="{WHITE}" stroke="{BRASS}" stroke-width="2"/>
  {''.join(f'<line x1="{-335+i*21}" y1="-11" x2="{-335+i*21}" y2="11" stroke="{BRASS}" stroke-width=".8"/>' for i in range(11))}
  <path d="M -345 -12 L -420 -18 C -430 -8 -430 10 -420 16 L -345 12 Z" fill="{WHITE}" stroke="{BRASS}" stroke-width="2"/>
  {''.join(f'<circle cx="{-413+i*12}" cy="-13" r="3" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width=".6"/>' for i in range(6))}
  {''.join(f'<line x1="-420" y1="{-6+i*2.4:.1f}" x2="40" y2="{-6+i*2.4:.1f}" stroke="{BRASS_D}" stroke-width=".35" opacity=".7"/>' for i in range(6))}
</g>'''


svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*4}" height="{H*4}">
<defs>
  <pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
    <line x1="0" y1="0" x2="0" y2="5" stroke="{CHAR}" stroke-width="2.2"/>
  </pattern>
  <pattern id="hatch2" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="{CHAR}" stroke-width="1.1"/>
  </pattern>
  <linearGradient id="brassG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#D9BC86"/><stop offset=".5" stop-color="{BRASS}"/><stop offset="1" stop-color="#7E6135"/>
  </linearGradient>
  <radialGradient id="fade" cx="{CX}" cy="{CY}" r="470" gradientUnits="userSpaceOnUse">
    <stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
  </radialGradient>
  <mask id="fadeM"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <linearGradient id="figFade" x1="0" y1="0" x2="0" y2="1">
    <stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
  </linearGradient>
  <mask id="figM"><rect width="{W}" height="{H}" fill="url(#figFade)" y="380" /></mask>
  <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#E6D3AE" stop-opacity=".75"/><stop offset="1" stop-color="#E6D3AE" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="bodyClip"><path d="{BODY}"/></clipPath>
</defs>
<rect width="{W}" height="{H}" fill="#1c1b19"/>
<path d="{BODY}" fill="{WHITE}"/>
<g clip-path="url(#bodyClip)">
  <g mask="url(#fadeM)" opacity=".55">{rays()}</g>
  <path d="M 470 292 L 530 292 L 760 940 L 240 940 Z" fill="url(#beam)"/>
  <g mask="url(#fadeM)">{guilloche()}</g>
  {stars()}
  <ellipse cx="{CX}" cy="905" rx="190" ry="20" fill="none" stroke="{BRASS}" stroke-width=".8" opacity=".6"/>
  <ellipse cx="{CX}" cy="905" rx="150" ry="14" fill="none" stroke="{BRASS}" stroke-width=".6" opacity=".5"/>
  <g mask="url(#figM)">
    <path d="{FIG}" fill="url(#hatch)" stroke="{CHAR}" stroke-width="2"/>
    <path d="{FIG}" fill="url(#hatch2)"/>
    <path d="{HAIR}" fill="{CHAR}"/>
    <path d="M 580 545 C 590 600 592 650 598 780" fill="none" stroke="{BRASS}" stroke-width="2.4"/>
    {guitar()}
  </g>
  <!-- deco fan at base -->
  <g transform="translate(500 1150)">
    {''.join(f'<path d="M0 0 L{60*math.cos(math.radians(200+i*14)):.1f} {60*math.sin(math.radians(200+i*14)):.1f}" stroke="{BRASS}" stroke-width="1.2"/>' for i in range(11))}
    <path d="M -56 -20 A 60 60 0 0 1 56 -20" fill="none" stroke="{BRASS}" stroke-width="1.4"/>
    <path d="M -0 8 L 8 0 L 0 -8 L -8 0 Z" fill="{BRASS}"/>
  </g>
</g>
<!-- inset double border -->
<g transform="translate(500 680) scale(0.945) translate(-500 -680)">
  <path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width="1.6"/>
</g>
<g transform="translate(500 680) scale(0.93) translate(-500 -680)">
  <path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width=".7" stroke-dasharray="2 5"/>
</g>
<!-- brass hardware: neck plate + ferrules -->
<rect x="440" y="128" width="120" height="160" rx="10" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="2"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6f5530"/>' for x,y in [(460,150),(540,150),(460,266),(540,266)])}
{ferrules()}
</svg>'''

open("tele_back_mockup.svg", "w").write(svg)
print("svg written")

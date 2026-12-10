"""Telecaster back UV print: blended engraved montage on matte white.

1. python3 compose.py   -> montage.png  (the blended photo engraving)
2. python3 make.py      -> tele_back_mockup.svg (preview with brass hardware)
                           tele_back_print.svg  (print art only, transparent)
3. node render.js tele_back_mockup.svg tele_back_mockup.png
"""
import base64

W, H = 1000, 1260
BRASS = "#B08D57"
BRASS_D = "#7E6135"
WHITE = "#F5F2EB"

BODY = ("M 430 118 C 405 245 335 300 225 300 C 125 300 82 380 95 470 "
        "C 108 560 150 600 140 680 C 125 800 62 900 80 1030 "
        "C 100 1172 250 1232 500 1232 C 750 1232 900 1172 920 1030 "
        "C 938 900 875 800 860 680 C 850 600 892 560 905 470 "
        "C 922 300 875 140 765 78 C 680 38 598 58 572 118 Z")

montage = base64.b64encode(open("montage.png", "rb").read()).decode()


def inset(scale, sw, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<g transform="translate(500 680) scale({scale}) translate(-500 -680)">'
            f'<path d="{BODY}" fill="none" stroke="{BRASS}" stroke-width="{sw}"{d}/></g>')


ART = f'''
<image href="data:image/png;base64,{montage}" x="0" y="0" width="{W}" height="{H}"/>
{inset(0.955, 1.4)}{inset(0.942, .5)}{inset(0.93, .5, "1.5 4")}'''

HARDWARE = f'''
<defs><linearGradient id="brassG" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#DCC28F"/><stop offset=".5" stop-color="{BRASS}"/><stop offset="1" stop-color="{BRASS_D}"/>
</linearGradient></defs>
<rect x="440" y="128" width="120" height="162" rx="10" fill="url(#brassG)" stroke="{BRASS_D}" stroke-width="2"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6f5530"/>' for x, y in [(460, 150), (540, 150), (460, 268), (540, 268)])}
{''.join(f'<circle cx="{435+i*26}" cy="{1000+(8 if i%2 else 0)}" r="8" fill="url(#brassG)" stroke="{BRASS_D}"/><circle cx="{435+i*26}" cy="{1000+(8 if i%2 else 0)}" r="3" fill="{BRASS_D}"/>' for i in range(6))}'''

head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'

open("tele_back_mockup.svg", "w").write(
    f'{head}<rect width="{W}" height="{H}" fill="#2a2826"/><path d="{BODY}" fill="{WHITE}"/>{ART}{HARDWARE}</svg>')
open("tele_back_print.svg", "w").write(f'{head}{ART}</svg>')
print("written")

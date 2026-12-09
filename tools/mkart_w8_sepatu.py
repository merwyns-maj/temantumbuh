# Week 8 art: first shoes hero (bare footprints + one flexible shoe with a 1 cm toe gap). Flat, no brand.
# Run: python tools/mkart_w8_sepatu.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artkit import *

SKIN = '#f3cba5'


def foot(cx, cy, s=1.0, col=SKIN):
    """A small footprint: sole + 5 toes."""
    b = f'<ellipse cx="{cx}" cy="{cy}" rx="{38*s}" ry="{70*s}" fill="{col}"/>'
    toes = [(-26, -78, 13), (-8, -90, 11), (8, -92, 10), (22, -86, 9), (34, -74, 8)]
    for dx, dy, r in toes:
        b += f'<circle cx="{cx+dx*s}" cy="{cy+dy*s}" r="{r*s}" fill="{col}"/>'
    return b


H = 400
b = floor(320, H)
# bare footprints walking (left)
b += foot(120, 230, 0.9) + foot(215, 175, 0.9)
b += text(170, 360, 'nyeker', 32, SD)
# shoe (right), side view, bent toe to show it is flexible
b += shadow(600, 318, 200)
b += (f'<path d="M420 300 Q420 230 470 215 L600 205 Q640 200 660 170 L700 165 Q760 170 790 250 Q800 290 780 305 Z" '
      f'fill="{SKY}" stroke="{SKYD}" stroke-width="6" stroke-linejoin="round"/>')
b += f'<path d="M415 300 Q600 330 785 300 L790 318 Q600 345 412 318 Z" fill="{SUN}" stroke="{SUND}" stroke-width="5"/>'   # sole
b += ''.join(f'<path d="M{x} 322 l8 10" stroke="{SUND}" stroke-width="5" stroke-linecap="round"/>' for x in range(450, 780, 40))  # grip
b += f'<path d="M500 222 L560 212 M520 240 L580 230" stroke="{CARD}" stroke-width="7" stroke-linecap="round"/>'           # laces
# toe gap marker
b += f'<path d="M705 140 L775 140" stroke="{TERRA}" stroke-width="6" stroke-linecap="round"/>'
b += f'<path d="M705 128 L705 152 M775 128 L775 152" stroke="{TERRA}" stroke-width="6" stroke-linecap="round"/>'
b += text(740, 115, '±1 cm', 30, TD)
svg('hero-w8-sepatu', H, b)
autocrop(['hero-w8-sepatu'])
print('ok')

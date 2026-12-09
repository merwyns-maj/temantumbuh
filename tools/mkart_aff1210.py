# 12.12 affiliate art (Thu 10 Dec): soft bed vs firm floor mat. Flat, no real faces, no brand.
# Run: python tools/mkart_aff1210.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artkit import *

SKIN = '#f3cba5'; HAIR = '#3b2f2a'; CHEEK = '#f2a38c'


def limb(x1, y1, x2, y2, w=22, col=SKIN):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def head(cx, cy, r=34, mood='happy'):
    mouth = (f'<path d="M{cx-r*0.25} {cy+r*0.35} Q{cx} {cy+r*0.6} {cx+r*0.25} {cy+r*0.35}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
             if mood == 'happy' else
             f'<path d="M{cx-r*0.22} {cy+r*0.5} Q{cx} {cy+r*0.3} {cx+r*0.22} {cy+r*0.5}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}"/>'
            f'<path d="M{cx-r*0.6} {cy-r*0.75} Q{cx} {cy-r*1.35} {cx+r*0.5} {cy-r*0.8} Q{cx+r*0.15} {cy-r*0.95} {cx-r*0.6} {cy-r*0.75}Z" fill="{HAIR}"/>'
            f'<circle cx="{cx-r*0.35}" cy="{cy}" r="{r*0.11}" fill="{INK}"/><circle cx="{cx+r*0.35}" cy="{cy}" r="{r*0.11}" fill="{INK}"/>'
            + mouth +
            f'<circle cx="{cx-r*0.62}" cy="{cy+r*0.3}" r="{r*0.16}" fill="{CHEEK}" opacity=".7"/><circle cx="{cx+r*0.62}" cy="{cy+r*0.3}" r="{r*0.16}" fill="{CHEEK}" opacity=".7"/>')


def tummy(cx, g, sink=0, mood='happy'):
    """Baby on tummy, pushing up on forearms. g = surface line. sink pushes the body into the surface."""
    y = g + sink
    return (limb(cx - 70, y - 14, cx - 120, y - 8, 22) +                      # legs
            f'<ellipse cx="{cx-20}" cy="{y-30}" rx="70" ry="30" fill="{SUN}"/>' +  # body
            limb(cx + 40, y - 40, cx + 70, y - 6, 20) +                       # forearm
            head(cx + 70, y - 82 + sink * 0.6, 32, mood))


def badge(cx, cy, ok):
    col = SAGE if ok else TERRA
    mark = (f'<path d="M{cx-14} {cy} L{cx-3} {cy+12} L{cx+17} {cy-12}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            if ok else
            f'<path d="M{cx-12} {cy-12} L{cx+12} {cy+12} M{cx+12} {cy-12} L{cx-12} {cy+12}" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')
    return f'<circle cx="{cx}" cy="{cy}" r="30" fill="{col}"/>' + mark


H = 420
b = ''
# LEFT: soft adult bed, baby sinks, bed edge drop
b += f'<rect x="20" y="250" width="380" height="110" rx="30" fill="{CARD}" stroke="{LINE}" stroke-width="6"/>'
b += f'<path d="M40 262 Q150 262 175 290 Q220 312 265 290 Q300 262 380 262" stroke="{LINE}" stroke-width="5" fill="none"/>'
b += f'<rect x="20" y="360" width="380" height="26" rx="10" fill="{BOX}"/>'
b += f'<ellipse cx="80" cy="232" rx="55" ry="26" fill="{BLUSH}"/>'          # pillow
b += tummy(220, 262, sink=22, mood='meh')
b += f'<path d="M398 300 L398 400" stroke="{TERRA}" stroke-width="5" stroke-dasharray="10 9" opacity=".7"/>'  # edge drop
b += badge(355, 70, False)
b += text(210, 70 + 12, 'kasur', 34, MUTED)
# RIGHT: firm floor mat
b += f'<rect x="470" y="300" width="390" height="70" rx="16" fill="{FLOOR}"/>'
for i in range(4):
    b += f'<rect x="{480 + i*95}" y="292" width="88" height="20" rx="8" fill="{[SKY, SUN, BLUSH, SAGE][i]}" opacity=".9"/>'
b += shadow(665, 300, 150)
b += tummy(665, 292, sink=0, mood='happy')
b += badge(830, 70, True)
b += text(665, 70 + 12, 'lantai', 34, SD)
svg('hero-aff1210-lantai', H, b)
autocrop(['hero-aff1210-lantai'])
print('ok')

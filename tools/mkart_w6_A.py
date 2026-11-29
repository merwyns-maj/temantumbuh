# Week 6 art: motor milestones hero (sit, crawl, stand, walk). Flat, no real faces.
# Run: python tools/mkart_w6_A.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artkit import *

SKIN = '#f3cba5'; HAIR = '#3b2f2a'; CHEEK = '#f2a38c'
NAMES = []

def limb(x1, y1, x2, y2, w=22, col=SKIN):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def head(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}"/>'
            f'<path d="M{cx-r*0.6} {cy-r*0.75} Q{cx} {cy-r*1.35} {cx+r*0.5} {cy-r*0.8} Q{cx+r*0.15} {cy-r*0.95} {cx-r*0.6} {cy-r*0.75}Z" fill="{HAIR}"/>'
            f'<circle cx="{cx-r*0.35}" cy="{cy}" r="{r*0.11}" fill="{INK}"/><circle cx="{cx+r*0.35}" cy="{cy}" r="{r*0.11}" fill="{INK}"/>'
            f'<path d="M{cx-r*0.25} {cy+r*0.35} Q{cx} {cy+r*0.6} {cx+r*0.25} {cy+r*0.35}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{cx-r*0.62}" cy="{cy+r*0.3}" r="{r*0.16}" fill="{CHEEK}" opacity=".7"/><circle cx="{cx+r*0.62}" cy="{cy+r*0.3}" r="{r*0.16}" fill="{CHEEK}" opacity=".7"/>')

def body(cx, cy, rx=34, ry=40, rot=0, col=SUN):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" transform="rotate({rot} {cx} {cy})"/>'

def sit(cx, g):   # sitting without support
    return (shadow(cx, g, 70) + limb(cx - 30, g - 18, cx + 40, g - 14, 24) + limb(cx + 10, g - 20, cx - 40, g - 12, 24) +
            body(cx, g - 62, 36, 44) + limb(cx - 26, g - 78, cx - 50, g - 40) + limb(cx + 26, g - 78, cx + 50, g - 40) + head(cx, g - 140))

def crawl(cx, g):  # hands and knees
    return (shadow(cx, g, 90) + limb(cx + 40, g - 50, cx + 50, g - 4) + limb(cx + 20, g - 50, cx + 28, g - 4) +
            limb(cx - 50, g - 50, cx - 70, g - 6, 24) + limb(cx - 70, g - 6, cx - 100, g - 8, 22) +
            body(cx - 10, g - 64, 62, 34, -4) + head(cx + 70, g - 96))

def stand(cx, g):  # standing alone, arms up for balance
    return (shadow(cx, g, 55) + limb(cx - 14, g - 70, cx - 18, g - 6, 22) + limb(cx + 14, g - 70, cx + 18, g - 6, 22) +
            body(cx, g - 106, 34, 46) + limb(cx - 26, g - 128, cx - 62, g - 170) + limb(cx + 26, g - 128, cx + 62, g - 170) + head(cx, g - 186))

def walk(cx, g):   # walking alone, mid-step
    return (shadow(cx, g, 60) + limb(cx - 6, g - 70, cx - 34, g - 6, 22) + limb(cx + 10, g - 70, cx + 34, g - 10, 22) +
            body(cx, g - 106, 34, 46, 6) + limb(cx - 24, g - 126, cx - 56, g - 92) + limb(cx + 26, g - 130, cx + 58, g - 160) + head(cx + 6, g - 186))

def chip(cx, y, label, col=SAGE, w=150):
    return f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="52" rx="26" fill="{col}"/>' + text(cx, y + 36, label, 30, CARD)

H, G = 420, 300
b = f'<rect x="0" y="{G}" width="880" height="{H-G}" rx="24" fill="{FLOOR}"/>'
b += f'<path d="M80 {G+10} Q440 {G+70} 820 {G+10}" stroke="{TERRA}" stroke-width="6" stroke-dasharray="14 12" fill="none" opacity=".6"/>'
b += sit(110, G) + crawl(330, G) + stand(560, G) + walk(770, G)
b += chip(110, G + 40, 'duduk') + chip(330, G + 40, 'merangkak', TERRA, 180) + chip(560, G + 40, 'berdiri') + chip(770, G + 40, 'jalan', SKYD)
svg('hero-w6a-motorik', H, b); NAMES.append('hero-w6a-motorik')

autocrop(NAMES)
print('ok', NAMES)

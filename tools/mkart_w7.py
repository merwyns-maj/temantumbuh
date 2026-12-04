# Week 7 art: immunisation schedule hero (calendar card with ticked months + buku KIA). Flat, no syringes or faces.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artkit import *

H = 400
b = floor(330, H)
# calendar card
b += shadow(330, 335, 220)
b += f'<rect x="110" y="40" width="440" height="290" rx="28" fill="{CARD}" stroke="{LINE}" stroke-width="6"/>'
b += f'<rect x="110" y="40" width="440" height="70" rx="28" fill="{SAGE}"/><rect x="110" y="80" width="440" height="30" fill="{SAGE}"/>'
b += text(330, 88, 'JADWAL', 34, CARD)
months = ['0', '1', '2', '3', '4', '9', '10', '12', '18']
for i, m in enumerate(months):
    cx = 165 + (i % 5) * 82; cy = 160 + (i // 5) * 100
    done = i < 6
    b += f'<circle cx="{cx}" cy="{cy}" r="32" fill="{SUN if done else CARD}" stroke="{SUND if done else LINE}" stroke-width="5"/>'
    b += text(cx, cy + 11, m, 30, INK)
b += text(165 + 4 * 82, 270, 'bln', 26, MUTED)
# buku KIA
b += shadow(700, 335, 90)
b += f'<rect x="620" y="110" width="170" height="220" rx="16" fill="{BLUSH}" stroke="{TD}" stroke-width="5"/>'
b += f'<rect x="645" y="140" width="120" height="50" rx="10" fill="{CARD}"/>' + text(705, 176, 'KIA', 34, TD)
b += f'<circle cx="705" cy="250" r="34" fill="{SAGE}"/><path d="M688 250 L700 262 L724 238" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
svg('hero-w7-imunisasi', H, b)
autocrop(['hero-w7-imunisasi'])
print('ok')

# #PatokanUmur 01 art: baby with the anterior fontanelle (ubun-ubun) marked on the crown. Flat, no real face.
# Run: python tools/mkart_p01.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *

H = 520
cx, cy, s = 440, 300, 2.2
r = head_r('adek', s)
b = person('adek', cx, cy, s, expr='senang')
b += floor(470, H)
# soft spot on the crown: dashed diamond + soft glow
dy = cy - r * 0.78
b += f'<ellipse cx="{cx}" cy="{dy}" rx="{r*0.42}" ry="{r*0.2}" fill="{BLUSH}" opacity="0.85"/>'
b += (f'<path d="M{cx} {dy-r*0.17} L{cx+r*0.34} {dy} L{cx} {dy+r*0.17} L{cx-r*0.34} {dy} Z" fill="none" '
      f'stroke="{TD}" stroke-width="7" stroke-dasharray="14 10" stroke-linejoin="round"/>')
# label with leader line
b += f'<path d="M{cx+r*0.38} {dy-r*0.05} Q{cx+r*0.9} {dy-r*0.5} {cx+r*1.25} {dy-r*0.45}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
b += f'<rect x="{cx+r*1.22}" y="{dy-r*0.45-38}" width="230" height="64" rx="32" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
b += text(cx + r * 1.22 + 115, dy - r * 0.45 + 6, 'ubun-ubun', 34, INK)
# sparkles
b += ''.join(f'<path d="M{x} {y-14} L{x+4} {y-4} L{x+14} {y} L{x+4} {y+4} L{x} {y+14} L{x-4} {y+4} L{x-14} {y} L{x-4} {y-4} Z" fill="{SUN}"/>' for x, y in ((170, 130), (130, 260), (740, 330)))
svg('hero-p01-ubun', H, b)
autocrop(['hero-p01-ubun'])
print('ok')

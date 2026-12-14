# v3 cover art for the 15-21 Dec 2026 queue. Flat shapes, token palette, people from people.py.
# Run: python tools/mkart_v3batch.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *

H = 520
def star(x, y, s=14, col=SUN):
    return f'<path d="M{x} {y-s} L{x+s*0.3} {y-s*0.3} L{x+s} {y} L{x+s*0.3} {y+s*0.3} L{x} {y+s} L{x-s*0.3} {y+s*0.3} L{x-s} {y} L{x-s*0.3} {y-s*0.3} Z" fill="{col}"/>'
def tag(x, y, w, s, size=32, col=TD):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{size*1.8}" rx="{size*0.9}" fill="{col}"/>' + text(x + w / 2, y + size * 1.22, s, size, CARD))
def xmark(cx, cy, r=46):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TD}"/>'
            f'<path d="M{cx-r*0.45} {cy-r*0.45} L{cx+r*0.45} {cy+r*0.45} M{cx+r*0.45} {cy-r*0.45} L{cx-r*0.45} {cy+r*0.45}" stroke="{CARD}" stroke-width="{r*0.28}" stroke-linecap="round"/>')
def check(cx, cy, r=46):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SD}"/>'
            f'<path d="M{cx-r*0.45} {cy} L{cx-r*0.1} {cy+r*0.35} L{cx+r*0.5} {cy-r*0.35}" stroke="{CARD}" stroke-width="{r*0.26}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

ART = {}

# 1 separation anxiety: toddler crying, reaching; mama at the door waving
b = f'<rect x="560" y="60" width="200" height="420" rx="16" fill="{BOX}"/><rect x="580" y="80" width="160" height="400" rx="10" fill="{BOXD}"/><circle cx="715" cy="290" r="10" fill="{SUN}"/>'
b += person('mama', 640, 200, 1.5, expr='lembut')
b += person('adek', 270, 270, 1.6, expr='nangis')
b += floor(470, H)
b += bubble(80, 40, 210, ['Mamaaa!'], tail='br', size=38)
ART['hero-v3-pisah'] = b

# 2 toilet training: toddler next to a potty, check mark
b = person('adek', 300, 250, 1.6, expr='senang') + floor(450, H)
b += f'<ellipse cx="590" cy="455" rx="120" ry="28" fill="#000" opacity="0.06"/>'
b += f'<path d="M490 330 L690 330 L660 455 L520 455 Z" fill="{SKY}"/><ellipse cx="590" cy="330" rx="112" ry="34" fill="{SKYD}"/><ellipse cx="590" cy="330" rx="78" ry="20" fill="{CARD}"/>'
b += check(740, 220, 50) + star(170, 120) + star(760, 380, 12, BLUSH)
ART['hero-v3-potty'] = b

# 3 mudik: rear-facing car seat on the back seat, car window
b = f'<rect x="60" y="40" width="760" height="420" rx="60" fill="{SKY}" opacity="0.35"/>'
b += f'<rect x="120" y="300" width="640" height="150" rx="40" fill="{BOXD}"/><rect x="120" y="120" width="140" height="300" rx="40" fill="{BOX}"/>'
b += f'<path d="M560 150 Q470 160 450 300 L470 420 L700 420 Q720 300 690 170 Z" fill="{TERRA}"/><path d="M585 185 Q510 200 495 300 L510 395 L665 395 Q680 300 660 200 Z" fill="{BLUSH}"/>'
b += person('adek', 585, 290, 1.0, expr='senang')
b += f'<path d="M500 340 L670 340" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
b += tag(250, 60, 300, 'hadap belakang', 30, SD)
ART['hero-v3-carseat'] = b

# 4 gendong: mama with a baby carrier, baby's legs in an M (knees above bottom)
b = person('mama', 330, 170, 1.6, expr='lembut') + floor(480, H)
b += person('adek', 330, 300, 0.95, expr='senang')
b += f'<path d="M250 330 Q330 300 410 330 L400 440 Q330 460 260 440 Z" fill="{TERRA}"/>'
b += f'<path d="M255 420 Q215 380 205 330 M405 420 Q445 380 455 330" stroke="{SUN}" stroke-width="30" fill="none" stroke-linecap="round"/>'
b += f'<circle cx="205" cy="322" r="18" fill="#f3cba5"/><circle cx="455" cy="322" r="18" fill="#f3cba5"/>'
b += tag(560, 120, 260, 'kaki bentuk M', 30, SD) + check(690, 300, 50)
ART['hero-v3-gendong'] = b

# 5 baby walker: walker by stairs, red X; toddler crawling on the floor with a check
b = floor(430, H)
b += ''.join(f'<rect x="{80+i*70}" y="{150+i*70}" width="{300-i*70}" height="70" fill="{BOX if i%2 else BOXD}"/>' for i in range(4))
b += f'<ellipse cx="520" cy="300" rx="120" ry="34" fill="{SUN}"/><rect x="430" y="300" width="180" height="70" rx="12" fill="{SUND}"/>'
b += ''.join(f'<circle cx="{x}" cy="385" r="16" fill="{INK}"/>' for x in (445, 520, 595))
b += xmark(650, 200, 50)
b += person('adek', 760, 360, 0.9, expr='senang') + check(820, 250, 34)
ART['hero-v3-walker'] = b

# 6 diare: glass of oralit + sachet + spoon, toddler tired
b = person('adek', 270, 250, 1.6, expr='capek') + floor(450, H)
b += f'<path d="M520 230 L640 230 L625 450 L535 450 Z" fill="{SKY}" opacity="0.5"/><path d="M528 300 L632 300 L625 450 L535 450 Z" fill="{SKY}"/>'
b += f'<rect x="670" y="280" width="140" height="170" rx="14" fill="{CARD}" stroke="{TERRA}" stroke-width="8"/>' + text(740, 380, 'ORALIT', 30, TD)
b += f'<path d="M640 200 L700 140" stroke="{MUTED}" stroke-width="10" stroke-linecap="round"/><ellipse cx="706" cy="132" rx="22" ry="14" fill="{MUTED}"/>'
ART['hero-v3-oralit'] = b

# 7 nyamuk: baby under a net, mosquito outside, lotion bottle with age tag
b = floor(450, H)
b += f'<path d="M140 450 Q140 150 400 120 Q660 150 660 450 Z" fill="{CARD}" opacity="0.65" stroke="{LINE}" stroke-width="6"/>'
b += ''.join(f'<path d="M{170+i*60} 450 Q{200+i*58} 260 400 125" stroke="{LINE}" stroke-width="3" fill="none"/>' for i in range(9))
b += person('adek', 400, 330, 1.2, expr='senang')
b += f'<g transform="translate(730 150)"><ellipse cx="0" cy="0" rx="34" ry="16" fill="{INK}"/><ellipse cx="-10" cy="-26" rx="22" ry="12" fill="{SKY}" opacity="0.8"/><ellipse cx="14" cy="-26" rx="22" ry="12" fill="{SKY}" opacity="0.8"/><path d="M-34 0 L-64 8 M20 12 L30 40 M0 12 L-6 42 M-16 12 L-28 38" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>'
b += xmark(800, 120, 30)
b += f'<rect x="700" y="290" width="110" height="160" rx="22" fill="{SAGE}"/><rect x="725" y="255" width="60" height="40" rx="8" fill="{SD}"/>' + tag(675, 360, 160, '2 bln+', 28, TD)
ART['hero-v3-nyamuk'] = b

# 8 tersedak: two big steps, 5x back blows, 5x chest thrusts
b = ''
for i, (lab, sub, col) in enumerate((('5x', 'tepuk punggung', TERRA), ('5x', 'tekan dada', SD))):
    x = 120 + i * 360
    b += f'<rect x="{x}" y="70" width="300" height="380" rx="40" fill="{col}"/>' + text(x + 150, 250, lab, 140, CARD) + text(x + 150, 330, sub, 34, CARD)
    b += ''.join(f'<circle cx="{x+90+k*30}" cy="400" r="9" fill="{CARD}"/>' for k in range(5))
b += f'<path d="M435 260 L465 260" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M455 245 L472 260 L455 275" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
ART['hero-v3-tersedak'] = b

# 9 hari ibu: mama with a thought bubble of invisible tasks
b = person('mama', 260, 240, 1.7, expr='capek') + floor(460, H)
b += bubble(430, 40, 400, ['popok habis?', 'imunisasi kapan?', 'besok masak apa?'], tail='bl', size=36, think=True)
b += star(820, 300) + star(470, 330, 10, BLUSH)
ART['hero-v3-ibu'] = b

# 10 lingkar kepala: toddler with a tape measure around the head
b = person('adek', 440, 280, 2.0, expr='senang') + floor(470, H)
r = head_r('adek', 2.0)
b += f'<ellipse cx="440" cy="{280-r*0.25}" rx="{r*1.05}" ry="{r*0.28}" fill="none" stroke="{SUN}" stroke-width="22"/>'
b += ''.join(f'<path d="M{440+r*1.05*__import__("math").cos(t/10*3.1416)} {280-r*0.25+r*0.28*__import__("math").sin(t/10*3.1416)} l0 10" stroke="{INK}" stroke-width="3"/>' for t in range(1, 10))
b += f'<path d="M{440+r*1.05} {280-r*0.25} Q{440+r*1.6} {280} {440+r*1.5} {360}" stroke="{SUN}" stroke-width="22" fill="none" stroke-linecap="round"/>'
b += tag(60, 60, 300, '+11 cm setahun', 34, TD) + star(780, 120) + star(130, 330, 12, BLUSH)
ART['hero-v3-lingkar'] = b

for name, body in ART.items():
    svg(name, H, body)
autocrop(list(ART))
print('ok', len(ART))

# --- comparison panels (slide 2 pictures) ---
def panel(x, ok, label, body):
    col = SD if ok else TD
    return (f'<rect x="{x}" y="20" width="400" height="480" rx="36" fill="{CARD}" stroke="{col}" stroke-width="8"/>' + body +
            (check(x + 340, 80, 40) if ok else xmark(x + 340, 80, 40)) + text(x + 200, 470, label, 34, col))

def carried(cx, legs_m):
    b = person('mama', cx, 150, 1.25, expr='lembut')
    b += person('adek', cx, 250, 0.8, expr='senang')
    b += f'<path d="M{cx-60} 270 Q{cx} 250 {cx+60} 270 L{cx+55} 360 Q{cx} 375 {cx-55} 360 Z" fill="{TERRA}"/>'
    if legs_m:
        b += f'<path d="M{cx-50} 350 Q{cx-95} 330 {cx-100} 280 M{cx+50} 350 Q{cx+95} 330 {cx+100} 280" stroke="{SUN}" stroke-width="24" fill="none" stroke-linecap="round"/>'
        b += f'<path d="M{cx-115} 380 L{cx-100} 285 L{cx} 345 L{cx+100} 285 L{cx+115} 380" stroke="{SD}" stroke-width="6" fill="none" stroke-dasharray="10 10"/>'
    else:
        b += f'<path d="M{cx-25} 360 L{cx-28} 430 M{cx+25} 360 L{cx+28} 430" stroke="{SUN}" stroke-width="24" fill="none" stroke-linecap="round"/>'
    return b
cmp = panel(20, True, 'lutut di atas pantat', carried(220, True)) + panel(460, False, 'kaki lurus menjuntai', carried(660, False))
svg('big-v3-gendong-cmp', 520, cmp)

def lap(cx):
    b = f'<rect x="{cx-150}" y="250" width="300" height="160" rx="30" fill="{BOXD}"/>'
    b += person('mama', cx, 170, 1.25, expr='lembut') + person('adek', cx + 10, 300, 0.75, expr='senang')
    return b
def rear(cx):
    b = f'<rect x="{cx-150}" y="250" width="300" height="160" rx="30" fill="{BOXD}"/>'
    b += f'<path d="M{cx-10} 120 Q{cx-90} 130 {cx-105} 260 L{cx-90} 400 L{cx+90} 400 Q{cx+105} 260 {cx+80} 135 Z" fill="{TERRA}"/><path d="M{cx-5} 150 Q{cx-65} 160 {cx-75} 260 L{cx-65} 375 L{cx+65} 375 Q{cx+75} 260 {cx+55} 165 Z" fill="{BLUSH}"/>'
    b += person('adek', cx, 255, 0.85, expr='senang') + f'<path d="M{cx-75} 300 L{cx+75} 300" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    return b
svg('big-v3-mudik-cmp', 520, panel(20, False, 'dipangku', lap(220)) + panel(460, True, 'hadap belakang', rear(660)))
print('cmp ok')

# --- tersedak: how to hold the baby (side view). Back blows: baby face-down along the forearm, head lower than
# the chest, jaw held by the hand, heel of the other hand between the shoulder blades. Chest thrusts: baby face-up
# on the other forearm, head lower, two fingers on the centre of the chest just below the nipple line.
SKIN = '#f3cba5'; ADULT = '#e0b48f'
def side_baby(x, y, ang, face_down):
    # x,y = centre of the body; ang = tilt in degrees (positive = head end lower, head on the left)
    g = f'<g transform="rotate({ang} {x} {y})">'
    g += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="38" fill="{SUN}"/>'                       # body (onesie)
    g += f'<path d="M{x+55} {y-10} Q{x+110} {y-5} {x+118} {y+28}" stroke="{SUN}" stroke-width="26" fill="none" stroke-linecap="round"/>'  # leg
    g += f'<circle cx="{x-100}" cy="{y-4}" r="44" fill="{SKIN}"/>'                             # head
    if face_down:
        g += f'<path d="M{x-138} {y-22} Q{x-100} {y-58} {x-62} {y-26}" fill="{INK}"/>'          # hair on top (back of head up)
        g += f'<path d="M{x-120} {y+22} Q{x-112} {y+30} {x-102} {y+24}" stroke="{TD}" stroke-width="5" fill="none"/>'  # mouth facing down
    else:
        g += f'<path d="M{x-140} {y+14} Q{x-100} {y+52} {x-60} {y+20}" fill="{INK}"/>'          # hair underneath (face up)
        g += f'<path d="M{x-118} {y-22} q8 -6 16 0" stroke="{INK}" stroke-width="5" fill="none"/>'
        g += f'<path d="M{x-112} {y-4} q8 6 16 0" stroke="{TD}" stroke-width="5" fill="none"/>'
    return g + '</g>'
def forearm(x1, y1, x2, y2, w=46):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{ADULT}" stroke-width="{w}" stroke-linecap="round"/>'

def back_blows(ox):
    b = forearm(ox + 330, 250, ox + 90, 330)                  # supporting forearm, sloping down to the left
    b += f'<circle cx="{ox+80}" cy="338" r="30" fill="{ADULT}"/>'   # hand holding the jaw
    b += side_baby(ox + 220, 252, -18, True)
    b += f'<ellipse cx="{ox+185}" cy="145" rx="42" ry="26" fill="{ADULT}"/>'   # striking hand above the upper back
    b += ''.join(f'<path d="M{ox+160+i*24} 180 l-6 22" stroke="{TD}" stroke-width="6" stroke-linecap="round"/>' for i in range(3))
    b += f'<path d="M{ox+60} 395 Q{ox+40} 360 {ox+60} 330" stroke="{SD}" stroke-width="5" fill="none" stroke-dasharray="8 8"/>' + text(ox + 200, 420, 'kepala lebih rendah', 26, SD)
    return b
def chest_thrusts(ox):
    b = forearm(ox + 330, 280, ox + 90, 350)
    b += f'<circle cx="{ox+80}" cy="358" r="30" fill="{ADULT}"/>'
    b += side_baby(ox + 220, 282, -16, False)
    b += f'<path d="M{ox+165} 200 L{ox+163} 262 M{ox+185} 200 L{ox+184} 256" stroke="{ADULT}" stroke-width="16" stroke-linecap="round"/>'  # two fingers
    b += f'<ellipse cx="{ox+175}" cy="190" rx="34" ry="22" fill="{ADULT}"/>'
    b += text(ox + 175, 150, '2 jari, tengah dada', 26, TD) + text(ox + 200, 420, 'kepala lebih rendah', 26, SD)
    return b
svg('big-v3-tersedak-cmp', 520,
    panel(20, True, '1. 5x tepuk punggung', back_blows(40)) + panel(460, True, '2. 5x tekan dada', chest_thrusts(480)))
print('tersedak ok')

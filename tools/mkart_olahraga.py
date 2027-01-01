"""Art for the February 2027 sports-by-age posts (olahraga-umur, satu-kaki, sepeda-umur, renang-umur), kit v2. Zero image credits.

Safety points drawn on purpose:
- every child on a bike wears a helmet and both feet touch the ground on the balance bike.
- pool: an adult is in the water within arm's reach, holding the child. No arm bands in use.
- arm bands appear only as the "bukan pengaman" object.
Covers are 1376 x 893, panels 480 x 480. Usage: python tools/mkart_olahraga.py [name...]
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import tube, blob, shade, line, ellipse, hand, svg_doc, INK, W, SKIN, TERRA, TERRA_SH, SAGE, SAGE_SH, MUSTARD, MUSTARD_SH, CREAM
from mkart_batch_2312 import rrect, WD, H, SKY, WHITE
from mkart_batch_jan import floor, panel, SUN_BG, PINK_BG, MINT_BG
from mkart_main_bareng import kid_head, toddler, ball, put

ROOT = Path(__file__).resolve().parents[1]
NAVY, TYRE, WATER, WATER_SH = '#3F4A6B', '#4F4A4A', '#A9D3E6', '#86BDD6'


def wheel(x, y, r, s=1.0):
    return ellipse(x, y, r, r, TYRE, s) + ellipse(x, y, r * .7, r * .7, WHITE, s) + ''.join(
        line([(x - r * .66 * math.cos(a), y - r * .66 * math.sin(a)), (x + r * .66 * math.cos(a), y + r * .66 * math.sin(a))], s, 3, '#B9B2A8')
        for a in (0, math.pi / 3, 2 * math.pi / 3)) + ellipse(x, y, r * .14, r * .14, MUSTARD, s)


def helmet(cx, cy, r, col, s=1.0):
    """Helmet over a kid_head of radius r: low on the forehead, strap under the chin."""
    k = r / 100
    P = lambda x, y: (cx + x * k, cy + y * k)
    strap = line([P(-96, -6), P(-66, 76), P(0, 106), P(66, 76), P(96, -6)], s, 7)
    shell = blob([P(-112, -18), P(-108, -92), P(-58, -146), P(0, -158), P(58, -146), P(108, -92), P(112, -18), P(60, -36), P(0, -42), P(-60, -36)], col, s)
    vents = ''.join(tube([P(x, -128 + abs(x) * .25), P(x * 1.12, -78)], 15 * k, INK, .2) for x in (-50, 0, 50))
    return strap + shell + vents


def bike(x, y, s=1.0, col=TERRA, pedal=False, trainers=False):
    """Side view, front wheel on the right. (x, y) is the ground under the middle."""
    P = lambda a, b: (x + a * s, y + b * s)
    r = 78 * s
    out = wheel(*P(-130, -78), r, s) + wheel(*P(130, -78), r, s)
    out += tube([P(-130, -78), P(-50, -165), P(95, -195)], 20 * s, col, s)
    out += tube([P(-130, -78), P(-10, -80), P(95, -190)], 20 * s, col, s) if pedal else ''
    out += tube([P(130, -78), P(98, -190), P(88, -262)], 20 * s, col, s)
    out += tube([P(58, -268), P(118, -262)], 20 * s, TYRE, s)
    out += tube([P(-50, -165), P(-58, -208)], 15 * s, '#C9C2B8', s) + blob([P(-112, -214), P(-60, -232), P(-8, -216), P(-14, -200), P(-104, -198)], TYRE, s)
    if pedal:
        out += ellipse(*P(-10, -80), 26 * s, 26 * s, MUSTARD, s) + tube([P(-10, -80), P(14, -40)], 10 * s, '#C9C2B8', s) + rrect(*P(-8, -42), 48 * s, 16 * s, 6, TYRE)
    if trainers:
        out += tube([P(-130, -78), P(-176, -44)], 11 * s, '#C9C2B8', s) + wheel(*P(-182, -32), 32 * s, s)
    return out


def trike(x, y, s=1.0):
    P = lambda a, b: (x + a * s, y + b * s)
    out = wheel(*P(-150, -50), 50 * s, s) + wheel(*P(105, -82), 82 * s, s)
    out += tube([P(-130, -62), P(-40, -120), P(70, -190)], 24 * s, SAGE, s) + tube([P(105, -82), P(72, -190), P(62, -262)], 22 * s, SAGE, s)
    out += tube([P(32, -270), P(92, -262)], 20 * s, TYRE, s)
    out += blob([P(-122, -142), P(-70, -158), P(-18, -142), P(-26, -124), P(-114, -124)], MUSTARD, s) + tube([P(-114, -148), P(-136, -205)], 22 * s, MUSTARD, s)
    out += wheel(*P(-92, -46), 46 * s, s)
    return out + tube([P(105, -82), P(132, -48)], 11 * s, '#C9C2B8', s) + rrect(*P(110, -52), 50 * s, 18 * s, 7, TYRE)


def shoe(x, y, s=1.0, col=TERRA):
    return blob([(x - 30 * s, y - 34 * s), (x + 18 * s, y - 36 * s), (x + 52 * s, y - 14 * s), (x + 50 * s, y), (x - 32 * s, y)], col, s)


def fit(x, y, k, body):
    """Scale a figure around its ground point so the head stays inside the card."""
    return f'<g transform="translate({x} {y}) scale({k}) translate({-x} {-y})">{body}</g>'


def olahraga():
    out = floor(700, '#CFE0D2')
    g = ''.join(line([(880 + k * 56, 330), (880 + k * 56, 690)], 1, 4, '#C9D4CB') for k in range(1, 7)) + ''.join(line([(880, 330 + k * 60), (1270, 330 + k * 60)], 1, 4, '#C9D4CB') for k in range(1, 6))
    out += g + f'<path d="M870,706 V325 H1280 V706" fill="none" stroke="{INK}" stroke-width="30" stroke-linejoin="round"/><path d="M870,706 V325 H1280 V706" fill="none" stroke="{WHITE}" stroke-width="20" stroke-linejoin="round"/>'
    out += ellipse(430, 838, 180, 16, '#B5CDB9', outline=False) + toddler(430, 78, 1.2)
    return svg_doc(WD, H, out + put(ball(), 790, 765, 1.05), MINT_BG)


def satu_kaki():
    """Child balancing on one foot, arms out, other knee lifted."""
    cx, by = 660, 842
    bg, out = floor(700, '#F2D48D') + ellipse(cx - 10, by, 130, 14, '#DDBB6C', outline=False), ''
    P = lambda x, y: (cx + x, by + y)
    out += tube([P(40, -290), P(150, -250), P(128, -150)], 78, NAVY) + tube([P(128, -150), P(118, -112)], 52, SKIN) + shoe(*P(122, -72), 1.25)
    out += tube([P(-30, -290), P(-26, -170), P(-20, -110)], 78, NAVY) + tube([P(-20, -110), P(-18, -40)], 52, SKIN) + shoe(*P(-22, 0), 1.35)
    for sx, dy in ((-1, -50), (1, -20)):
        out += tube([P(sx * 78, -478), P(sx * 190, -490), P(sx * 290, -500 + dy)], 52, SAGE) + hand(*P(sx * 302, -504 + dy), 90 - sx * 90 - sx * 10, 1.6)
    out += blob([P(0, -540), P(92, -516), P(106, -400), P(100, -300), P(0, -272), P(-100, -300), P(-106, -400), P(-92, -516)], SAGE) + shade([P(60, -500), P(88, -480), P(92, -320), P(64, -305)], SAGE_SH)
    return svg_doc(WD, H, bg + fit(cx, by, .92, out + kid_head(*P(0, -655), 140, 'tawa', 1.3)), SUN_BG)


def sepeda():
    """Child on a balance bike: helmet on, both feet on the ground."""
    x, y, s = 670, 840, 1.5
    P = lambda a, b: (x + a * s, y + b * s)
    bg, out = floor(690, '#CFE0D2') + ellipse(x, y, 360, 15, '#B5CDB9', outline=False), ''
    out += tube([P(-40, -215), P(28, -150), P(10, -60)], 50, '#333D5A') + shoe(*P(12, 0), 1.3, TERRA_SH)       # far leg
    out += tube([P(22, -330), P(72, -290), P(88, -272)], 42, MUSTARD_SH) + bike(x, y, s, TERRA)
    out += blob([P(-52, -372), P(6, -368), P(22, -300), P(4, -222), P(-50, -205), P(-98, -225), P(-92, -310)], MUSTARD, 1.2)
    out += tube([P(-52, -222), P(-8, -140), P(-36, -52)], 62, NAVY) + shoe(*P(-34, 0), 1.45)                      # near leg, flat on the ground
    out += tube([P(-34, -340), P(22, -290), P(80, -272)], 48, MUSTARD) + hand(*P(84, -272), 0, 1.4)
    hx, hy = P(-14, -440)
    return svg_doc(WD, H, bg + fit(x, y, .9, out + kid_head(hx, hy, 122, 'tawa', 1.3, look=(8, 0)) + helmet(hx, hy, 126, SAGE, 1.3)), '#E4EEF2')


def water(y, w, h, col=WATER):
    step = w / 8
    pts = ' '.join(f'Q{step * (k + .5):.0f},{y - 26 if k % 2 else y + 26} {step * (k + 1):.0f},{y}' for k in range(8))
    return f'<path d="M0,{y} {pts} V{h} H0 Z" fill="{col}" stroke="{INK}" stroke-width="{W}"/>'


def renang():
    """Parent in the water facing the child, both hands under the child's arms."""
    out = ''.join(rrect(-10 + k * 200, 60, 190, 120, 8, '#DCEBF0', 3) + rrect(-110 + k * 200, 190, 190, 120, 8, '#DCEBF0', 3) for k in range(8)) + water(520, WD, H, WATER_SH)
    ax, ay = 940, 330          # adult
    out += blob([(ax - 150, 560), (ax - 90, 505), (ax + 90, 505), (ax + 165, 560), (ax + 175, 820), (ax - 165, 820)], TERRA, 1.3)
    out += tube([(ax, 430), (ax, 520)], 82, SKIN, 1.2) + kid_head(ax, ay, 138, 'tawa', 1.3, look=(-10, 6))
    kx, ky = 470, 420          # child
    out += blob([(kx - 92, 590), (kx, 562), (kx + 92, 590), (kx + 100, 790), (kx - 100, 790)], MUSTARD, 1.3)
    out += tube([(kx - 78, 600), (kx - 160, 590), (kx - 220, 520)], 46, SKIN, 1.2) + hand(kx - 226, 506, -115, 1.4)
    out += kid_head(kx, ky, 128, 'tawa', 1.3, look=(10, 0), pigtails=True)
    out += tube([(ax - 130, 575), (ax - 240, 660), (kx + 100, 640)], 60, SKIN, 1.3) + hand(kx + 100, 640, 180, 2.0)
    return svg_doc(WD, H, out + f'<g opacity=".93">{water(705, WD, H)}</g>' + ''.join(line([(x, y), (x + 40, y - 12), (x + 80, y)], 1, 6, WHITE) for x, y in ((120, 800), (620, 820), (1120, 790), (330, 850), (880, 860))), '#EEF6F8')


def ban_lengan():
    def band(x, y, rot, col, sh):
        return f'<g transform="translate({x} {y}) rotate({rot})">' + rrect(-82, -72, 164, 144, 58, col, 5) + ellipse(0, -66, 62, 22, sh, 1.2) + ellipse(0, -66, 40, 11, '#8a5a48', .8) + rrect(54, 8, 34, 18, 8, WHITE, 4) + line([(-50, -20), (-50, 34)], 1, 9, WHITE) + '</g>'
    return panel(band(155, 220, -14, TERRA, TERRA_SH) + band(325, 285, 12, MUSTARD, MUSTARD_SH), PINK_BG)


def rompi():
    out = blob([(130, 110), (190, 84), (214, 150), (240, 176), (266, 150), (290, 84), (350, 110), (338, 190), (378, 250), (372, 400), (240, 414), (108, 400), (102, 250), (142, 190)], TERRA, 1.6)
    out += line([(240, 178), (240, 410)], 1, 7)
    for y in (255, 335):
        out += f'<rect x="104" y="{y}" width="272" height="24" fill="{NAVY}"/>' + rrect(212, y - 8, 56, 40, 8, MUSTARD, 4)
    return panel(out + tube([(168, 128), (164, 210)], 16, CREAM, .6) + tube([(312, 128), (316, 210)], 16, CREAM, .6), MINT_BG)


def sejangkauan():
    """Parent's hand holding the child, water line."""
    out = blob([(62, 330), (150, 300), (238, 330), (250, 480), (50, 480)], MUSTARD, 1.3) + kid_head(150, 205, 92, 'tawa', 1.2, look=(6, 0))
    out += tube([(480, 250), (400, 345), (262, 350)], 58, TERRA, 1.3) + tube([(330, 352), (262, 350)], 46, SKIN, 1.3) + hand(252, 350, 180, 1.7)
    return panel(out + f'<g opacity=".93">{water(400, 480, 480)}</g>', '#EEF6F8')


ART = {'v3-olahraga-umur-cover': olahraga, 'v3-satu-kaki-cover': satu_kaki, 'v3-sepeda-umur-cover': sepeda, 'v3-renang-umur-cover': renang,
       'v3-sepeda-1': lambda: panel(bike(240, 385, 1.0), MINT_BG), 'v3-sepeda-2': lambda: panel(trike(255, 385, 1.0), SUN_BG),
       'v3-sepeda-3': lambda: panel(bike(255, 385, .98, '#8FB8C9', True, True), PINK_BG),
       'v3-renang-1': ban_lengan, 'v3-renang-2': rompi, 'v3-renang-3': sejangkauan}

if __name__ == '__main__':
    for name, fn in ART.items():
        if len(sys.argv) > 1 and not any(a in name for a in sys.argv[1:]):
            continue
        svg = fn()
        (ROOT / f'design/svg/kit/{name}.svg').write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(ROOT / f'design/svg/kit/{name}.png'))
        print(name)

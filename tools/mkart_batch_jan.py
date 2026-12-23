"""Cover art and slide panels for the January 2027 posts, drawn with kit v2 and the sticker library.
Zero image credits. Lettering needs the Fredoka font installed (video/tunas-e01/fonts). Covers are 1376 x 893 (the v3 cover card's shape), panels are 480 x 480.

Safety points drawn on purpose:
- napas, kaget, ngeden: baby on its back on a flat, empty mattress (no pillow, blanket, bumper or toys).
- gumoh, pipis, kode plastik: no bottle or teat anywhere.
- bcg: no needle. logo obat: no brand, no dose, no child holding medicine.
- belum jalan: barefoot, holding a low table, no baby walker.
- nafsu makan: soft food in a bowl, no round or hard pieces.
- bercak biru: diaper on, seen from behind.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import (baby_sitting, baby_head, tube, blob, shade, line, ellipse, hand, svg_doc, smooth,
                 INK, W, SKIN, SKIN_SH, BLUSH, TERRA, TERRA_SH, SAGE, SAGE_SH, MUSTARD, MUSTARD_SH, CREAM)
from mkart_batch_2312 import rrect, sticker, WD, H, SKY, WHITE

ROOT = Path(__file__).resolve().parents[1]
SAND, SHEET, SUN_BG, PINK_BG, MINT_BG = '#EFE1CB', '#EEF3EF', '#FCE9BD', '#F9DDD2', '#DDEBE1'
WOOD, WOOD_SH = '#D9A873', '#BF8C58'
BLUE_MARK = '#7F93AE'


def floor(y, col=SAND):
    return f'<rect x="0" y="{y}" width="{WD}" height="{H - y}" fill="{col}"/>' + line([(0, y), (WD, y)], 1, 4)


def text(x, y, s, size, col=INK, anchor='middle', weight=600):
    return f'<text x="{x}" y="{y}" font-family="Fredoka" font-weight="{weight}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{s}</text>'


def drop(x, y, s=1.0, col=SKY):
    return blob([(x, y - 34 * s), (x + 20 * s, y), (x + 14 * s, y + 22 * s), (x, y + 28 * s), (x - 14 * s, y + 22 * s), (x - 20 * s, y)], col, max(s, .7))


def cot():
    """Flat empty mattress seen from above, filling the card."""
    return rrect(60, 40, 1256, 813, 60, WHITE) + rrect(96, 76, 1184, 741, 44, SHEET, 3)


def lying(cx, cy, s, col, col_sh, mood, arms='down', legs='down', tilt=-90):
    """Baby on its back seen from above, head to the left when tilt is -90."""
    out = ''
    for sx in (-1, 1):
        if legs == 'up':   # knees drawn up and out, feet back towards the bottom
            out += tube([(sx * 60, 190), (sx * 165, 200), (sx * 105, 300)], 62, col) + ellipse(sx * 95, 318, 28, 24, SKIN)
        else:
            out += tube([(sx * 55, 210), (sx * 80, 310), (sx * 72, 380)], 62, col) + ellipse(sx * 72, 402, 28, 23, SKIN)
        if arms == 'wide':
            out += tube([(sx * 85, 20), (sx * 190, 0), (sx * 275, -40)], 46, col) + hand(sx * 292, -46, 90 - sx * 90 - sx * 20, 1.5)
        else:
            out += tube([(sx * 85, 20), (sx * 145, 90), (sx * 150, 160)], 46, col) + hand(sx * 152, 178, 90, 1.3)
    body = [(0, -30), (105, 0), (120, 160), (0, 250), (-120, 160), (-105, 0)]
    out += blob(body, col) + line([(0, 10), (0, 210)], 1, 3, col_sh) + baby_head(0, -125, 112, 1.3, mood=mood)
    return f'<g transform="translate({cx} {cy}) rotate({tilt}) scale({s})">{out}</g>'


def standing(cx, by, s, col, col_sh, mood='senang', left=(-1, 1), right=(1, 1), look=(0, 0)):
    """Barefoot toddler, feet flat at by. left / right: hand offsets from the shoulders in units of 100."""
    out = ''
    for sx in (-1, 1):
        x = cx + sx * 50 * s
        out += tube([(x, by - 230 * s), (x + sx * 4 * s, by - 120 * s), (x, by - 40 * s)], 64 * s, '#3F4A6B', s)
        out += blob([(x - 32 * s, by - 34 * s), (x + 28 * s, by - 36 * s), (x + (30 + 14 * sx) * s, by - 8 * s), (x, by), (x - (30 - 14 * sx) * s, by - 8 * s)], SKIN, s)
    body = [(cx, by - 470 * s), (cx + 105 * s, by - 440 * s), (cx + 118 * s, by - 250 * s), (cx, by - 215 * s), (cx - 118 * s, by - 250 * s), (cx - 105 * s, by - 440 * s)]
    out += blob(body, col, s) + shade([(cx + 60 * s, by - 430 * s), (cx + 98 * s, by - 420 * s), (cx + 108 * s, by - 260 * s), (cx + 75 * s, by - 245 * s)], col_sh)
    for sx, (dx, dy) in ((-1, left), (1, right)):
        x0, y0 = cx + sx * 92 * s, by - 415 * s
        x1, y1 = x0 + dx * 100 * s, y0 + dy * 100 * s
        out += tube([(x0, y0), ((x0 + x1) / 2 + sx * 14 * s, (y0 + y1) / 2 + 8 * s), (x1, y1)], 46 * s, col, s)
        out += hand(x1, y1, math.degrees(math.atan2(dy, dx)), 1.3 * s)
    return out + baby_head(cx, by - 560 * s, 108 * s, 1.3 * s, mood=mood, look=look)


def block(x, y, w, col):
    return rrect(x, y, w, w, 14, col) + ellipse(x + w / 2, y + w / 2, w * .2, w * .2, CREAM, .6)


def tantrum():
    out = floor(583, '#F1CDBF') + sticker('batita-nangis-duduk', 330, 70, 760)
    # a banana snapped in two
    out += tube([(1010, 690), (1040, 760), (1100, 795)], 62, MUSTARD) + ellipse(1112, 800, 20, 30, '#FFF3D2', rot=-60) + tube([(1004, 672), (1000, 655)], 18, WOOD_SH)
    out += tube([(1170, 700), (1215, 655), (1225, 590)], 62, MUSTARD) + ellipse(1160, 708, 20, 30, '#FFF3D2', rot=45) + tube([(1226, 572), (1228, 558)], 18, WOOD_SH)
    return svg_doc(WD, H, out, PINK_BG)


def isap_jempol():
    cx, by, s = 640, 1125, 2.7
    hy, r = by - 268 * s, 80 * s
    out = floor(760, '#F1CDBF') + baby_sitting(cx, by, s, CREAM, '#E6D9C6', mood='tenang', arms='lap')
    out += tube([(cx + 150, hy + 330), (cx + 262, hy + 380), (cx + 152, hy + 236)], 92, CREAM, 2.2)     # one arm up to the mouth
    out += ellipse(cx, hy + 58, 15, 10, SKIN_SH, 1.4)                                                   # nose, so the thumb reads as in the mouth
    out += ellipse(cx, hy + 118, 34, 27, '#C96A5B', 1.8)                                                # lips closed around the thumb
    out += tube([(cx + 66, hy + 160), (cx + 38, hy + 138), (cx + 8, hy + 118)], 36, SKIN, 2.0)          # the thumb
    out += blob([(cx + 42, hy + 162), (cx + 100, hy + 138), (cx + 164, hy + 166), (cx + 170, hy + 226), (cx + 112, hy + 254), (cx + 48, hy + 226)], SKIN, 2.2)
    out += line([(cx + 96, hy + 188), (cx + 140, hy + 186)], 1, 7) + line([(cx + 92, hy + 216), (cx + 136, hy + 216)], 1, 7)
    return svg_doc(WD, H, out, PINK_BG)


def ingus():
    cx, cy, r = 600, 470, 340
    out = baby_head(cx, cy, r, 2.0, mood='tenang')
    out += ellipse(cx, cy + 62, 34, 24, SKIN_SH, 1.6)                                                   # nose
    out += blob([(cx + 8, cy + 78), (cx + 30, cy + 78), (cx + 40, cy + 124), (cx + 20, cy + 142), (cx, cy + 124)], '#A9C66B', 1.4)
    out += blob([(1010, 560), (1090, 470), (1170, 540), (1260, 500), (1290, 640), (1210, 760), (1080, 770), (1000, 680)], WHITE, 1.6) + line([(1090, 560), (1130, 640), (1110, 720)], 1, 6, '#CFC4B4') + line([(1200, 580), (1190, 680)], 1, 6, '#CFC4B4')
    return svg_doc(WD, H, out, SUN_BG)


def tissue(col, bg):
    out = blob([(70, 150), (190, 80), (300, 110), (410, 90), (430, 250), (390, 400), (240, 420), (90, 390), (50, 270)], WHITE, 1.6)
    out += line([(120, 180), (160, 240)], 1, 6, '#DDD3C5') + line([(370, 160), (340, 220)], 1, 6, '#DDD3C5')
    return panel(out + blob([(160, 250), (220, 205), (300, 225), (330, 285), (270, 335), (185, 320)], col, 1.2) + ellipse(225, 255, 18, 11, WHITE, outline=False), bg)


def napas():
    out = cot() + lying(600, 446, 1.35, SAGE, SAGE_SH, 'tidur')
    out += f'<circle cx="715" cy="446" r="128" fill="none" stroke="{TERRA}" stroke-width="12" stroke-dasharray="28 20"/>'   # watch the chest
    for k in range(3):   # rise and fall
        out += line([(660 + k * 42, 400), (676 + k * 42, 446), (660 + k * 42, 492)], 1, 10, CREAM)
    return svg_doc(WD, H, out, '#C9D6E4')


def gumoh():
    cx, by, s = 660, 850, 1.7
    out = floor(740, '#C7DBE3') + blob([(330, 800), (660, 760), (1000, 800), (1040, 870), (660, 893), (300, 870)], WHITE)
    out += baby_sitting(cx, by, s, MUSTARD, MUSTARD_SH, mood='senang', arms='lap')
    hy, r = by - 268 * s, 80 * s
    out += blob([(cx - r * .78, hy + r * .84), (cx, hy + r * 1.0), (cx + r * .78, hy + r * .84), (cx + r * .72, hy + r * 1.6), (cx, hy + r * 1.95), (cx - r * .72, hy + r * 1.6)], '#8FB8C9', s)
    out += tube([(cx + r * .1, hy + r * .53), (cx + r * .19, hy + r * .66), (cx + r * .13, hy + r * .82), (cx + r * .2, hy + r * 1.12)], 15, '#FBF3D9')
    out += blob([(cx + r * .02, hy + r * 1.2), (cx + r * .3, hy + r * 1.1), (cx + r * .46, hy + r * 1.3), (cx + r * .2, hy + r * 1.44)], '#FBF3D9', .8)
    return svg_doc(WD, H, out, '#E4EEF2')


def ngeces():
    cx, by, s = 688, 850, 1.7
    hy, r = by - 268 * s, 80 * s
    out = floor(740, '#F1CDBF') + baby_sitting(cx, by, s, SAGE, SAGE_SH, mood='tawa', arms='lap')
    out += blob([(cx - r * .74, hy + r * .86), (cx, hy + r * 1.02), (cx + r * .74, hy + r * .86), (cx + r * .7, hy + r * 1.55), (cx, hy + r * 1.9), (cx - r * .7, hy + r * 1.55)], TERRA, s)
    out += blob([(cx - r * .3, hy + r * 1.25), (cx + r * .15, hy + r * 1.15), (cx + r * .42, hy + r * 1.4), (cx + r * .05, hy + r * 1.62)], TERRA_SH, .7)
    out += tube([(cx + r * .1, hy + r * .55), (cx + r * .14, hy + r * .72)], 13, SKY) + drop(cx + r * .15, hy + r * .98, 1.25)
    return svg_doc(WD, H, out, PINK_BG)


def logo_obat():
    out = floor(720)
    for x, col, k in ((90, '#3f9b57', ''), (510, '#2f6fb5', ''), (930, '#d0402f', 'K')):
        out += f'<path d="M{x},176 L{x + 34},112 H{x + 322} L{x + 356},176 Z" fill="#E9DCC8" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>' + rrect(x, 170, 356, 610, 14, WHITE)
        out += f'<rect x="{x + 3}" y="650" width="350" height="70" fill="{col}" opacity=".35"/>'
        out += f'<circle cx="{x + 178}" cy="365" r="118" fill="{col}" stroke="#1d1d1d" stroke-width="13"/>'
        if k:
            out += text(x + 178, 428, k, 180, '#1d1d1d')
        out += ''.join(line([(x + 60, y), (x + 60 + w, y)], 1, 11, '#D8CDBF') for y, w in ((548, 236), (592, 160)))
    return svg_doc(WD, H, out)


def nafsu_makan():
    cx, by, s = 560, 800, 1.55
    hy, r = by - 268 * s, 80 * s
    out = floor(800, '#F2D48D')
    out += rrect(cx - 190, 330, 380, 440, 60, SAGE) + baby_sitting(cx, by, s, TERRA, TERRA_SH, mood='tenang', arms='lap')
    out += baby_head(cx, hy, r, s, mood='tenang', look=(-13, 3))
    out += rrect(cx - 290, 655, 960, 60, 26, WOOD) + rrect(cx - 250, 715, 40, 178, 10, WOOD_SH) + rrect(cx + 560, 715, 40, 178, 10, WOOD_SH)
    out += blob([(830, 560), (960, 530), (1090, 560), (1060, 590), (860, 590)], '#F5D9A2')
    out += blob([(800, 560), (1120, 560), (1085, 640), (1010, 656), (910, 656), (835, 640)], WHITE)
    out += tube([(1050, 548), (1130, 450)], 17, SAGE_SH)
    return svg_doc(WD, H, out, SUN_BG)


SCRIB = [(0, 0), (90, -70), (40, -110), (-40, -40), (60, 30), (160, -60), (120, -130), (30, -60), (110, 40), (220, -30), (190, -110), (110, -40), (180, 50), (280, -20)]


def scribble(x, y, s, col, w=11):
    return line([(x + a * s, y + b * s) for a, b in SCRIB], 1, w, col)


def big_hand_crayon(x, y, col):
    out = f'<g transform="translate({x} {y}) rotate(-38)">'
    out += rrect(-20, -22, 250, 44, 10, col) + blob([(-20, -20), (-20, 20), (-66, 7), (-70, 0), (-66, -7)], col)
    out += tube([(190, 40), (330, 90), (560, 120)], 130, MUSTARD) + ellipse(150, 26, 92, 74, SKIN)
    out += ''.join(tube([(110 + k * 34, -28), (92 + k * 34, 8), (104 + k * 34, 38)], 32, SKIN) for k in range(3))
    return out + '</g>'


def coretan():
    out = f'<g transform="rotate(-3 688 450)">' + rrect(110, 70, 1060, 800, 18, WHITE) + '</g>'
    out += scribble(230, 420, 1.5, TERRA, 13) + scribble(330, 690, 1.15, SAGE_SH, 13) + line([(760, 250), (850, 190), (930, 270), (840, 340), (760, 270), (860, 200), (960, 260)], 1, 13, MUSTARD_SH)
    return svg_doc(WD, H, out + big_hand_crayon(745, 640, TERRA), WOOD)


def diaper(cx, cy, s):
    p = lambda x, y: (cx + x * s, cy + y * s)
    out = blob([p(-120, -70), p(0, -58), p(120, -70), p(126, -20), p(62, 20), p(44, 78), p(0, 90), p(-44, 78), p(-62, 20), p(-126, -20)], WHITE, s)
    out += line([p(-58, 22), p(-30, 40), p(-24, 78)], s, 4, '#CFC4B4') + line([p(58, 22), p(30, 40), p(24, 78)], s, 4, '#CFC4B4')
    return out + rrect(cx - 116 * s, cy - 56 * s, 46 * s, 28 * s, 8, SAGE, 3) + rrect(cx + 70 * s, cy - 56 * s, 46 * s, 28 * s, 8, SAGE, 3) + drop(cx, cy + 18 * s, .95 * s, '#A9D3E6')


def pipis():
    out = ''
    for i in range(6):
        out += diaper(270 + (i % 3) * 418, 235 + (i // 3) * 400, 1.55)
    return svg_doc(WD, H, out, PINK_BG)


def back_view(cx, cy, s):
    """Baby on its tummy during play, seen from above and behind. Diaper on."""
    out = ''
    for sx in (-1, 1):
        out += tube([(sx * 60, 210), (sx * 110, 320), (sx * 85, 400)], 74, SKIN) + ellipse(sx * 80, 424, 30, 26, SKIN)
        out += tube([(sx * 95, -40), (sx * 185, -90), (sx * 190, -190)], 54, SKIN) + hand(sx * 190, -208, -90, 1.4)
    out += blob([(0, -80), (110, -55), (128, 90), (120, 200), (0, 230), (-120, 200), (-128, 90), (-110, -55)], SKIN)
    out += line([(0, -40), (4, 90)], 1, 4, SKIN_SH)
    out += shade([(-70, 60), (-20, 42), (36, 60), (62, 96), (20, 118), (-44, 116), (-84, 96)], BLUE_MARK)
    out += blob([(-126, 128), (0, 146), (126, 128), (132, 200), (90, 275), (0, 292), (-90, 275), (-132, 200)], WHITE)
    out += rrect(-124, 140, 40, 28, 8, SAGE, 3) + rrect(84, 140, 40, 28, 8, SAGE, 3)
    out += ''.join(ellipse(sx * 108, -178, 19, 25, SKIN) for sx in (-1, 1)) + ellipse(0, -190, 110, 112, SKIN)
    out += line([(-20, -240), (10, -262), (30, -236), (6, -222)], 1, 5)
    return f'<g transform="translate({cx} {cy}) rotate(-78) scale({s})">{out}</g>'


def bercak():
    out = rrect(50, 60, 1276, 773, 50, SAGE) + ''.join(rrect(90 + i * 304, 100, 284, 693, 26, [MINT_BG, '#F7E3B0'][i % 2], 0) for i in range(4))
    out += back_view(610, 470, 1.4)
    out += f'<circle cx="730" cy="446" r="150" fill="none" stroke="{TERRA}" stroke-width="12" stroke-dasharray="26 18"/>'
    return svg_doc(WD, H, out)


def mata():
    cx, cy, r = 688, 480, 370
    out = baby_head(cx, cy, r, 2.0, mood='senang')
    # cover the dot eyes with open eyes: the left one looks straight ahead, the right one turns in
    for sx in (-1, 1):
        x, y = cx + sx * r * .38, cy + r * .08
        out += ellipse(x, y, 62, 62, SKIN, outline=False) + ellipse(x, y, 74, 80, WHITE, 1.8)
        px = x - 34 if sx == 1 else x + 2
        out += ellipse(px, y + 4, 40, 44, INK, outline=False) + ellipse(px + 13, y - 12, 12, 12, WHITE, outline=False)
    return svg_doc(WD, H, out, SUN_BG)


def belum_jalan():
    out = floor(760, '#C7DBE3')
    out += rrect(800, 500, 440, 46, 20, WOOD) + rrect(840, 546, 40, 280, 10, WOOD_SH) + rrect(1160, 546, 40, 280, 10, WOOD_SH)
    out += block(1040, 412, 88, TERRA) + block(1130, 412, 88, SAGE)
    out += standing(600, 840, 1.12, MUSTARD, MUSTARD_SH, 'tawa', left=(-1.3, -.55), right=(1.05, .95))
    return svg_doc(WD, H, out, '#E4EEF2')


def kode_plastik():
    out = floor(770)
    out += blob([(330, 200), (1046, 200), (1120, 700), (1060, 750), (316, 750), (256, 700)], '#D6E9EE')
    out += rrect(200, 700, 976, 84, 34, SAGE) + rrect(370, 160, 636, 60, 28, '#BFDCE4')
    P = lambda a, R: (688 + R * math.cos(math.radians(a)), 490 + R * math.sin(math.radians(a)))
    for k in range(3):  # three chasing arrows
        a, b = P(-90 + k * 120, 205), P(30 + k * 120, 205)
        q = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        ux, uy = (b[0] - a[0]) / 355, (b[1] - a[1]) / 355
        p0, p1, tip = q(.14), q(.70), q(.93)
        out += f'<path d="M{p0[0]:.0f},{p0[1]:.0f} L{p1[0]:.0f},{p1[1]:.0f}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>'
        out += f'<path d="M{tip[0]:.0f},{tip[1]:.0f} L{p1[0] - uy * 42:.0f},{p1[1] + ux * 42:.0f} L{p1[0] + uy * 42:.0f},{p1[1] - ux * 42:.0f} Z" fill="{INK}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    return svg_doc(WD, H, out + text(688, 545, '5', 170))


def kaget():
    out = cot() + lying(690, 380, 1.02, TERRA, TERRA_SH, 'tenang', arms='wide', tilt=0)
    for sx in (-1, 1):
        for k in range(3):
            x = 690 + sx * (345 + k * 34)
            out += line([(x, 250 - k * 22), (x + sx * 20, 320), (x, 390 + k * 22)], 1, 10, MUSTARD_SH)
    r, cx, cy = 114, 690, 252
    out += ellipse(cx, cy + r * .46, 17, 20, '#B5543A')                        # small round "oh" mouth
    for sx in (-1, 1):
        out += ellipse(cx + sx * r * .38, cy + r * .07, 17, 20, INK, outline=False) + ellipse(cx + sx * r * .38 + 5, cy, 6, 6, WHITE, outline=False)
    return svg_doc(WD, H, out, PINK_BG)


def bcg():
    out = blob([(-60, 330), (190, 180), (470, 190), (560, 420), (560, 960), (-60, 960)], SAGE)            # sleeveless shirt
    out += tube([(560, 330), (800, 440), (1010, 640), (1150, 960)], 250, SKIN)
    out += blob([(300, 130), (470, 150), (560, 260), (600, 420), (560, 560), (440, 420)], SAGE) + line([(505, 210), (560, 350), (540, 500)], 1, 5, SAGE_SH)
    out += ellipse(815, 420, 92, 80, '#F3AE9B', outline=False) + ellipse(815, 420, 46, 40, '#DE6A50') + ellipse(812, 412, 17, 14, '#FBEFC9', .5)
    out += f'<circle cx="815" cy="420" r="150" fill="none" stroke="{TERRA}" stroke-width="12" stroke-dasharray="28 20"/>'
    out += baby_head(250, 90, 210, 1.6, mood='senang')
    return svg_doc(WD, H, out, SUN_BG)


def tinggi():
    out = floor(800, '#C7DBE3') + rrect(800, 50, 210, 750, 16, WHITE)
    for i in range(15):
        y = 760 - i * 48
        out += line([(800, y), (800 + (110 if i % 5 == 0 else 60), y)], 1, 6)
    out += standing(560, 850, 1.17, TERRA, TERRA_SH, 'senang', left=(-.35, 1.3), right=(.35, 1.3))
    out += f'<path d="M420,62 H870" stroke="{TERRA}" stroke-width="11" stroke-dasharray="26 18" stroke-linecap="round"/>'
    return svg_doc(WD, H, out, '#E4EEF2')


def urutan_gigi():
    mouth = 'M210,330 Q688,190 1166,330 Q1150,800 688,820 Q226,800 210,330 Z'
    out = ellipse(150, 400, 120, 90, BLUSH, outline=False) + ellipse(1226, 400, 120, 90, BLUSH, outline=False)
    out += f'<path d="{mouth}" fill="#8E3B30" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'
    out += blob([(430, 700), (688, 610), (946, 700), (860, 790), (688, 806), (516, 790)], '#E88B7B')
    out += f'<path d="M222,340 Q688,205 1154,340 Q1140,420 1090,410 Q688,300 286,410 Q236,420 222,340 Z" fill="#EFA193" stroke="{INK}" stroke-width="7"/>'
    gum = lambda x: 300 + ((x - 688) / 466) ** 2 * 118
    for x, w, h in ((530, 74, 96), (612, 80, 112), (694, 80, 112), (776, 74, 96), (318, 112, 100), (946, 112, 100)):   # incisors, then molars
        out += rrect(x, gum(x + w / 2) + 26, w, h, 26, WHITE, 6)
    for x in (610, 694):
        out += rrect(x, 706, 74, 92, 26, WHITE, 6)
    for x in (479, 897):   # the empty canine spots
        out += f'<circle cx="{x}" cy="{gum(x) + 78:.0f}" r="35" fill="none" stroke="{MUSTARD}" stroke-width="9" stroke-dasharray="15 11"/>'
    out += line([(600, 90), (640, 130), (688, 100), (736, 130), (776, 90)], 1, 1, SKIN) + ellipse(645, 90, 22, 14, SKIN_SH, outline=False) + ellipse(731, 90, 22, 14, SKIN_SH, outline=False)
    return svg_doc(WD, H, out, SKIN)


def ngeden():
    out = cot() + lying(640, 446, 1.35, MUSTARD, MUSTARD_SH, 'tidur', legs='up', tilt=-90)
    g = ''
    for sx in (-1, 1):
        g += ellipse(sx * 64, -92, 34, 27, '#E98873', outline=False)                       # flushed cheeks
        g += line([(sx * 26, -152), (sx * 60, -166)], 1, 7)                                # frown
    g += ellipse(0, -74, 26, 12, SKIN, outline=False) + line([(-24, -70), (-12, -80), (0, -70), (12, -80), (24, -70)], 1, 6)
    out += f'<g transform="translate(640 446) rotate(-90) scale(1.35)">{g}</g>'
    for dy in (-1, 1):                                                                     # effort marks by the head
        out += ''.join(line([(430 + k * 60, 446 + dy * 225), (415 + k * 66, 446 + dy * 275)], 1, 11, TERRA) for k in range(3))
    return svg_doc(WD, H, out, SUN_BG)


def omongan():
    out = floor(740, '#C7DBE3') + baby_sitting(400, 850, 1.6, TERRA, TERRA_SH, mood='tawa', arms='wave')
    out += rrect(690, 90, 620, 330, 90, WHITE, 6) + f'<path d="M740,360 L640,470 L830,412 Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    out += f'<rect x="742" y="340" width="110" height="72" fill="{WHITE}"/>'
    out += text(1000, 235, '“Atu mau', 112) + text(1000, 355, 'tutu!”', 112, TERRA_SH)
    return svg_doc(WD, H, out, '#E4EEF2')


def main_sebelahan():
    out = floor(690, '#F1CDBF')
    out += baby_sitting(370, 760, 1.4, SAGE, SAGE_SH, mood='senang', arms='lap') + baby_sitting(1006, 760, 1.4, MUSTARD, MUSTARD_SH, mood='senang', arms='lap')
    out += baby_head(370, 760 - 268 * 1.4, 112, 1.4, 'senang', look=(-6, 9)) + baby_head(1006, 760 - 268 * 1.4, 112, 1.4, 'senang', look=(6, 9))
    out += block(60, 770, 100, TERRA) + block(170, 770, 100, SKY) + block(115, 668, 100, MUSTARD)
    out += block(1110, 770, 100, SAGE) + block(1220, 770, 100, TERRA) + block(1220, 668, 100, SKY)
    return svg_doc(WD, H, out, PINK_BG)


def panel(body, bg=WHITE):
    return svg_doc(480, 480, body, bg)


def coretan_1():
    return panel(scribble(70, 210, .95, TERRA, 9) + scribble(130, 390, .85, SAGE_SH, 9))


def coretan_2():
    spiral = [(240 + (18 + a * 1.15) * math.cos(a / 4.5), 170 + (18 + a * 1.15) * math.sin(a / 4.5)) for a in range(0, 100, 3)]
    return panel(line(spiral, 1, 9, TERRA) + ''.join(line([(80, y), (200, y - 8), (400, y + 4)], 1, 9, SAGE_SH) for y in (360, 395, 430)))


def coretan_3():
    out = line([(240, 60), (330, 110), (335, 210), (240, 260), (150, 215), (148, 110), (236, 62)], 1, 10, TERRA)
    out += ellipse(205, 145, 10, 12, INK, outline=False) + ellipse(275, 142, 10, 12, INK, outline=False) + line([(200, 195), (240, 222), (285, 192)], 1, 9)
    return panel(out + line([(205, 256), (196, 350), (190, 430), (160, 436)], 1, 10, TERRA) + line([(280, 256), (290, 350), (292, 430), (322, 436)], 1, 10, TERRA))


def bercak_1():
    out = blob([(110, -30), (370, -30), (410, 200), (420, 520), (60, 520), (70, 200)], SKIN) + line([(240, 0), (242, 190)], 1, 5, SKIN_SH)
    out += shade([(150, 230), (220, 200), (300, 218), (345, 262), (290, 300), (190, 296), (134, 270)], BLUE_MARK)
    return panel(out + blob([(58, 335), (240, 358), (422, 335), (440, 520), (40, 520)], WHITE), MINT_BG)


def bercak_2():
    out = tube([(60, -40), (200, 170), (240, 330), (230, 520)], 210, SKIN)
    out += shade([(150, 190), (215, 150), (290, 190), (305, 260), (240, 300), (165, 270)], '#D9C46A') + shade([(178, 205), (225, 178), (275, 212), (270, 256), (222, 272), (184, 246)], '#8A5B8C')
    return panel(out, PINK_BG)


def arm(mark):
    return panel(tube([(-60, 250), (240, 235), (540, 260)], 300, SKIN) + mark, SUN_BG)


def bcg_steps(k):
    red = ellipse(240, 235, 92, 80, '#F3AE9B', outline=False)
    return arm([ellipse(240, 235, 70, 60, '#EE9A86', outline=False),
                red + ellipse(240, 235, 52, 46, '#DE6A50') + ellipse(236, 224, 20, 16, '#FBEFC9', .5),
                red + blob([(196, 226), (222, 196), (262, 194), (290, 226), (280, 266), (236, 278), (202, 262)], '#9A5A3C'),
                ellipse(240, 235, 44, 36, '#F9DFD3', outline=False) + ellipse(240, 235, 44, 36, 'none', .6)][k])


def pup_1():
    return panel(blob([(90, 330), (130, 250), (200, 235), (225, 165), (290, 190), (320, 250), (385, 275), (400, 345), (330, 385), (160, 385)], MUSTARD_SH, 2), MINT_BG)


def pup_2():
    return panel(''.join(ellipse(x, y, 62, 56, '#8A5A36', 2) + ellipse(x - 18, y - 18, 14, 10, '#B07B50', outline=False) for x, y in ((160, 200), (300, 180), (220, 310), (350, 310))), PINK_BG)


def rice(cx, cy, w, h):
    return blob([(cx - w / 2, cy + h * .1), (cx - w * .32, cy - h * .42), (cx, cy - h / 2), (cx + w * .34, cy - h * .4), (cx + w / 2, cy + h * .1), (cx + w * .28, cy + h / 2), (cx - w * .3, cy + h * .46)], '#FFF7E6', 1.4)


def egg_half(cx, cy, r):
    return ellipse(cx, cy, r, r * .82, WHITE, 1.4) + ellipse(cx, cy, r * .5, r * .44, MUSTARD, 1)


def fish_bits(cx, cy, r):
    return ''.join(blob([(x - r, y), (x - r * .3, y - r * .6), (x + r, y - r * .3), (x + r * .8, y + r * .5), (x - r * .5, y + r * .6)], '#EBC3A6', 1.2) for x, y in ((cx - r, cy - r * .4), (cx + r * .9, cy - r * .2), (cx, cy + r * .8)))


def carrot_bits(cx, cy, r, n=5):
    spots = [(0, 0), (1.9, .3), (-1.7, .6), (.9, 1.7), (-.8, -1.6), (2.4, -1.4), (-2.4, -1.0)]
    return ''.join(rrect(cx + a * r - r * .7, cy + b * r - r * .7, r * 1.4, r * 1.4, r * .4, '#EE9A4D') for a, b in spots[:n])


def mpasi_piring():
    """Bowl from above: rice and egg fill it, a small heap of carrot."""
    out = ellipse(620, 450, 400, 372, WHITE, 2.2) + ellipse(620, 450, 338, 312, '#F3ECE0', 1.2)
    out += rice(500, 400, 380, 360) + egg_half(745, 330, 112) + egg_half(770, 520, 112)
    out += carrot_bits(600, 640, 24, 5)
    out += tube([(1090, 190), (1130, 560)], 34, SAGE_SH, 1.8) + ellipse(1082, 150, 58, 82, SAGE, 1.8, rot=-6)
    return svg_doc(WD, H, out, SUN_BG)


def mpasi_isi():
    """The same bowl opened up into its four parts with labels."""
    out = ''
    for x, y, bg in ((24, 24, SUN_BG), (700, 24, PINK_BG), (24, 460, MINT_BG), (700, 460, '#F3ECE0')):
        out += rrect(x, y, 652, 409, 44, bg, 0)
    out += rice(190, 215, 240, 210) + egg_half(860, 160, 84) + fish_bits(870, 320, 44)
    out += carrot_bits(180, 655, 24, 5)
    out += blob([(790, 590), (960, 590), (940, 690), (875, 712), (810, 690)], WHITE, 1.6) + ellipse(875, 590, 85, 22, '#FFFDF8', 1.6) + tube([(945, 575), (1000, 500)], 15, SAGE_SH, 1.2)
    for x, y, a, b, c in ((340, 150, 'Nasi', '3 sdm', '30 gram'), (1010, 150, 'Lauk hewani', '1 telur', 'atau ikan 40 gram'), (340, 590, 'Sayur', '10 gram', 'dikit aja'), (1030, 590, 'Lemak', '30 ml', 'santan')):
        out += text(x, y, a, 44, anchor='start') + text(x, y + 84, b, 80, TERRA_SH, anchor='start') + text(x, y + 140, c, 40, anchor='start')
    return svg_doc(WD, H, out, CREAM)


def mini_bowl(rice_w, bits, col, veg):
    out = ellipse(240, 240, 200, 188, WHITE, 1.8) + ellipse(240, 240, 164, 154, '#F3ECE0', 1)
    out += rice(195, 225, rice_w, rice_w * .92) + fish_bits(320, 205, bits) + carrot_bits(262, 338, 13, veg)
    return panel(out, col)


def mpasi_jadwal():
    cx, cy, r = 960, 380, 270
    out = floor(780, '#E9DCC6')
    out += ellipse(cx, cy, r, r, WHITE, 2.4) + ellipse(cx, cy, r - 34, r - 34, '#FFFDF8', 1)
    for h in range(12):
        t = math.radians(h * 30)
        x, y = cx + math.sin(t) * (r - 72), cy - math.cos(t) * (r - 72)
        if h in (0, 6, 8):
            out += ellipse(x, y, 40, 40, TERRA, 1.2) + text(x, y + 16, str(h or 12), 48, WHITE)
        else:
            out += ellipse(x, y, 9, 9, INK, outline=False)
    out += line([(cx, cy), (cx - 98, cy + 57)], 1, 20) + line([(cx, cy), (cx, cy - 150)], 1, 13) + ellipse(cx, cy, 17, 17, INK, outline=False)
    out += baby_sitting(400, 800, 1.75, SAGE, SAGE_SH, mood='senang', arms='up')
    out += blob([(340, 505), (400, 520), (460, 505), (478, 585), (400, 628), (322, 585)], WHITE, 1.8)
    return svg_doc(WD, H, out, SUN_BG)


def mpasi_asi():
    """Mother holding the baby close, a small bowl beside."""
    out = floor(780, '#F2D48D')
    out += blob([(330, 893), (350, 560), (450, 470), (600, 470), (720, 560), (760, 893)], SAGE, 2)
    out += blob([(400, 250), (430, 120), (540, 70), (660, 120), (690, 260), (700, 450), (640, 520), (440, 520), (390, 440)], '#5B4033', 2)
    out += ellipse(545, 270, 118, 138, SKIN, 2)
    out += blob([(424, 260), (440, 150), (545, 110), (650, 150), (668, 270), (610, 190), (500, 178)], '#5B4033', 1.6)
    out += line([(488, 280), (504, 290), (522, 282)], 1, 7) + line([(572, 282), (590, 290), (606, 280)], 1, 7) + line([(520, 338), (546, 352), (574, 338)], 1, 7)
    out += ellipse(482, 316, 20, 12, BLUSH, outline=False) + ellipse(612, 316, 20, 12, BLUSH, outline=False)
    out += tube([(560, 700), (720, 750), (800, 700)], 150, TERRA, 2) + baby_head(500, 620, 96, 1.6, mood='senang')
    out += tube([(712, 590), (760, 740), (560, 800), (440, 760)], 78, SAGE, 2) + ellipse(424, 748, 44, 38, SKIN, 2)
    out += blob([(960, 670), (1240, 670), (1210, 746), (1140, 764), (1056, 764), (990, 746)], WHITE, 2) + blob([(985, 670), (1090, 636), (1215, 670)], '#F5D9A2', 1.6) + tube([(1180, 658), (1250, 560)], 17, SAGE_SH, 1.4)
    return svg_doc(WD, H, out, SUN_BG)


def gtm():
    """Close-up: lips shut, eyes looking away from a full spoon."""
    cx, cy, r = 500, 440, 330
    out = blob([(200, 893), (260, 760), (420, 715), (600, 715), (750, 770), (800, 893)], SAGE, 2) + baby_head(cx, cy, r, 2, mood='tenang', look=(-26, 4))
    out += f'<g transform="translate(70 40)">' + blob([(890, 520), (930, 470), (1010, 450), (1075, 500), (1060, 545), (920, 560)], '#F5D9A2', 1.8)
    out += tube([(1060, 552), (1400, 660)], 30, SAGE_SH, 1.8) + blob([(860, 520), (985, 528), (1100, 520), (1080, 590), (985, 618), (890, 590)], SAGE, 1.8) + '</g>'
    return svg_doc(WD, H, out, PINK_BG)


def small_bowl(x, y, w):
    return blob([(x - w * .4, y), (x, y - w * .2), (x + w * .4, y)], '#F5D9A2', 1.4) + blob([(x - w / 2, y), (x + w / 2, y), (x + w * .36, y + w * .36), (x - w * .36, y + w * .36)], WHITE, 1.6)


def gtm_1():
    out = small_bowl(120, 270, 160) + small_bowl(360, 270, 160)
    out += line([(120, 200), (170, 140), (240, 122), (310, 140), (360, 200)], 1, 9, SAGE_SH) + line([(340, 190), (361, 203), (372, 178)], 1, 9, SAGE_SH)
    return panel(out, MINT_BG)


def gtm_2():
    out = ellipse(240, 240, 168, 168, WHITE, 2.4)
    out += '<path d="M240 240 L240 96 A144 144 0 0 1 240 384 Z" fill="#E07856"/>'
    for h in range(12):
        t = math.radians(h * 30)
        out += ellipse(240 + math.sin(t) * 144, 240 - math.cos(t) * 144, 6, 6, INK, outline=False)
    return panel(out + line([(240, 240), (240, 368)], 1, 13) + ellipse(240, 240, 13, 13, INK, outline=False), PINK_BG)


def gtm_3():
    slices = ''
    for y in (170, 325):   # two snack plates, soft banana cut lengthwise
        slices += ellipse(240, y, 158, 66, WHITE, 1.8) + tube([(150, y - 6), (240, y + 14), (330, y - 6)], 30, MUSTARD, 1.4) + line([(172, y - 2), (240, y + 12), (308, y - 2)], 1, 4, MUSTARD_SH)
    return panel(slices, SUN_BG)


COVERS = {'gtm': gtm, 'mpasi-piring': mpasi_piring, 'mpasi-jadwal': mpasi_jadwal, 'mpasi-asi': mpasi_asi, 'isap-jempol': isap_jempol, 'ingus': ingus, 'tantrum': tantrum, 'napas': napas, 'gumoh': gumoh, 'ngeces': ngeces, 'logo-obat': logo_obat, 'nafsu-makan': nafsu_makan,
          'coretan': coretan, 'pipis': pipis, 'bercak-biru': bercak, 'mata-juling': mata, 'belum-jalan': belum_jalan,
          'kode-plastik': kode_plastik, 'kaget': kaget, 'bcg': bcg, 'tinggi': tinggi, 'urutan-gigi': urutan_gigi, 'ngeden': ngeden,
          'omongan-jelas': omongan, 'main-sebelahan': main_sebelahan}
PANELS = {'v3-gtm-1': gtm_1, 'v3-gtm-2': gtm_2, 'v3-gtm-3': gtm_3, 'v3-mpasi-isi': mpasi_isi, 'v3-mpasi-6': lambda: mini_bowl(150, 26, SUN_BG, 3), 'v3-mpasi-9': lambda: mini_bowl(180, 31, PINK_BG, 5), 'v3-mpasi-12': lambda: mini_bowl(205, 36, MINT_BG, 5),
          'v3-coretan-1': coretan_1, 'v3-coretan-2': coretan_2, 'v3-coretan-3': coretan_3, 'v3-bercak-1': bercak_1, 'v3-bercak-2': bercak_2,
          **{f'v3-bcg-{k + 1}': (lambda k=k: bcg_steps(k)) for k in range(4)}, 'v3-ingus-1': lambda: tissue('#D8ECF2', MINT_BG), 'v3-ingus-2': lambda: tissue('#B5C95A', SUN_BG), 'v3-ingus-3': lambda: tissue('#EDA6A0', PINK_BG),
          'v3-pup-1': pup_1, 'v3-pup-2': pup_2}

if __name__ == '__main__':
    out_dir = ROOT / 'design/svg/kit'
    for name, fn in {**{f'v3-{k}-cover': v for k, v in COVERS.items()}, **PANELS}.items():
        if len(sys.argv) > 1 and not any(a in name for a in sys.argv[1:]):
            continue
        svg = fn()
        (out_dir / f'{name}.svg').write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out_dir / f'{name}.png'))
        print(name)

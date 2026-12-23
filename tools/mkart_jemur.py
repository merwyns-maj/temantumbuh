"""Cover and three panels for posts/v3-jemur-bayi.json (kit v2, zero image credits).

Drawn on purpose: the baby is always a swaddled newborn on its back with the face clear (a newborn
can't sit), and only the "langsung" panel puts it in direct sun, next to the red verdict.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import (baby_head, blob, line, ellipse, svg_doc, INK, W,
                 TERRA, SAGE, SAGE_SH, MUSTARD, MUSTARD_SH)

ROOT = Path(__file__).resolve().parents[1]
WD, H = 1376, 893
SKY, WHITE = '#CFE3EA', '#FFFFFF'


def rrect(x, y, w, h, r, fill, sw=W):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def sun(cx, cy, r, s=1.0):
    rays = ''.join(line([(cx + r * 1.28 * math.cos(a), cy + r * 1.28 * math.sin(a)),
                         (cx + r * 1.65 * math.cos(a), cy + r * 1.65 * math.sin(a))], s, 10, MUSTARD_SH)
                   for a in [i * math.pi / 6 for i in range(12)])
    return rays + ellipse(cx, cy, r, r, MUSTARD, s)


def bundle(cx, cy, s=1.0, rot=0, mood='tidur', wrap=SAGE, wrap_sh=SAGE_SH):
    """Swaddled newborn seen from above; (cx, cy) is the middle, rot turns the whole baby."""
    r, hy = 100 * s, cy - 130 * s
    body = [(cx, cy - 60 * s), (cx + 104 * s, cy - 40 * s), (cx + 122 * s, cy + 70 * s), (cx + 78 * s, cy + 190 * s), (cx, cy + 236 * s),
            (cx - 78 * s, cy + 190 * s), (cx - 122 * s, cy + 70 * s), (cx - 104 * s, cy - 40 * s)]
    out = blob(body, wrap, s) + line([(cx - 84 * s, cy - 30 * s), (cx + 10 * s, cy + 60 * s), (cx + 100 * s, cy + 120 * s)], s, 5, wrap_sh)
    out += line([(cx + 84 * s, cy - 30 * s), (cx + 40 * s, cy + 30 * s), (cx + 14 * s, cy + 56 * s)], s, 5, wrap_sh)
    return f'<g transform="rotate({rot} {cx} {cy})">{out}{baby_head(cx, hy, r, s, mood)}</g>'


def mat(x, y, w, h, col=WHITE):
    return rrect(x, y, w, h, 46, col) + rrect(x + 22, y + 22, w - 44, h - 44, 32, col, 2.5)


def cover():
    out = sun(1130, 245, 135, 1.4)
    out += f'<g transform="rotate(-6 520 560)">{mat(110, 330, 800, 480)}</g>'
    return svg_doc(WD, H, out + bundle(545, 565, 1.62, -62, 'tenang'), SKY)


def langsung():
    out = sun(372, 100, 58)
    for x, y in ((268, 128), (300, 190), (372, 216)):
        out += line([(x, y), (x - 26, y + 34)], 1, 9, MUSTARD_SH)
    return svg_doc(480, 480, out + mat(30, 236, 420, 214) + bundle(250, 340, .78, -78, 'tenang'), '#FBE3A6')


def teduh():
    out = sun(414, 66, 36) + mat(30, 270, 380, 184)
    out += bundle(226, 360, .7, -78, 'senang', MUSTARD, MUSTARD_SH)
    out += line([(436, 150), (436, 452)], 1, 10)
    out += blob([(24, 214), (62, 122), (150, 72), (240, 66), (330, 92), (420, 140), (452, 196), (340, 206), (230, 200), (120, 208)], TERRA)
    return svg_doc(480, 480, out, SKY)


def kaca():
    out = rrect(60, 26, 360, 214, 14, SKY, 6) + sun(330, 96, 34)
    out += line([(240, 26), (240, 240)], 1, 8) + rrect(40, 236, 400, 22, 8, WHITE)
    out += line([(92, 130), (132, 74)], 1, 7, WHITE) + line([(116, 146), (156, 90)], 1, 7, WHITE)
    return svg_doc(480, 480, out + mat(30, 284, 420, 176, '#EEF3EF') + bundle(250, 372, .66, -78), '#F1E2CC')


if __name__ == '__main__':
    for name, fn, w in [('v3-jemur-bayi-cover', cover, WD), ('v3-jemur-langsung', langsung, 480), ('v3-jemur-teduh', teduh, 480), ('v3-jemur-kaca', kaca, 480)]:
        svg = fn(); p = ROOT / 'design/svg/kit' / name
        p.with_suffix('.svg').write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(p.with_suffix('.png')))

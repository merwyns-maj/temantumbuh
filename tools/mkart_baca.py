"""Cover art for posts/v3-umur-baca.json: a child of about 5 with an open book, sounding out a word. Kit v2, no image credits."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import baby_sitting, baby_head, blob, hand, line, svg_doc, INK, SAGE, SAGE_SH, MUSTARD, TERRA, TERRA_SH
from mkart_batch_2312 import rrect, WD, H, WHITE
from mkart_batch_jan import floor, text, ROOT

HAIR = '#5B4334'


def hair(cx, cy, r, s):
    """Short fringe over the egg head, so the child reads older than a baby."""
    return blob([(cx - r * 1.03, cy + r * .02), (cx - r * .98, cy - r * .62), (cx - r * .45, cy - r * 1.12), (cx + r * .2, cy - r * 1.17),
                 (cx + r * .85, cy - r * .82), (cx + r * 1.03, cy + r * .02), (cx + r * .78, cy - r * .36), (cx + r * .3, cy - r * .5),
                 (cx - r * .15, cy - r * .42), (cx - r * .6, cy - r * .5), (cx - r * .84, cy - r * .3)], HAIR, s)


def baca():
    cx, by, s = 400, 830, 1.55
    hy, r = by - 268 * s, 80 * s
    out = floor(740, '#F3D9A4') + baby_sitting(cx, by, s, SAGE, SAGE_SH, arms='lap')
    out += baby_head(cx, hy, r, s, 'tawa', tuft=False, look=(5, 9)) + hair(cx, hy, r, s)
    # open book held in front of the chest: cover, then two pages
    t, b = 590, 775
    out += f'<path d="M{cx - 212},{t - 12} L{cx},{t + 26} L{cx + 212},{t - 12} V{b + 4} L{cx},{b + 42} L{cx - 212},{b + 4} Z" fill="{TERRA}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    for sx in (-1, 1):
        out += f'<path d="M{cx},{t + 20} Q{cx + sx * 90},{t - 42} {cx + sx * 192},{t - 20} V{b - 14} Q{cx + sx * 90},{b - 36} {cx},{b + 24} Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    out += f'<circle cx="{cx - 98}" cy="{t + 75}" r="50" fill="{MUSTARD}" stroke="{INK}" stroke-width="6"/>' + line([(cx - 144, t + 62), (cx - 98, t + 82), (cx - 52, t + 62)], 1, 6)
    out += text(cx + 84, t + 94, 'bola', 62)
    out += hand(cx - 205, t + 110, -10, 2.1) + f'<g transform="translate({2 * (cx + 205)} 0) scale(-1 1)">{hand(cx + 205, t + 110, -10, 2.1)}</g>'
    # speech bubble
    out += rrect(730, 110, 580, 290, 90, WHITE, 6) + f'<path d="M790,350 L640,440 L880,392 Z" fill="{WHITE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="794" y="318" width="96" height="74" fill="{WHITE}"/>'
    out += text(1020, 298, '“bo... la?”', 124, TERRA_SH)
    return svg_doc(WD, H, out, '#FCE9BD')


if __name__ == '__main__':
    p = ROOT / 'design/svg/kit/v3-umur-baca-cover'
    svg = baca()
    p.with_suffix('.svg').write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(p.with_suffix('.png')))

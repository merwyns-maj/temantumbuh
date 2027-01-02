"""Cover art for v3-suara-tidur: crib (sticker) with a small sound machine on a table well away from it.
Safety: baby on its back, empty crib, net outside; speaker on a table, no strap or cord near the crib."""
from mkart_batch_2312 import (ROOT, WD, NIGHT, INK, MUSTARD, SAGE, SAGE_SH, CREAM, TERRA,
                              ellipse, line, rrect, sticker, svg_doc)
import cairosvg


def art():
    out = ''.join(ellipse(x, y, 7, 7, '#FBF4EA', outline=False) for x, y in [(90, 120), (420, 90), (700, 40), (1120, 250), (1290, 120)])
    out += line([(40, 835), (1336, 835)], 1, 6, '#5A628A')
    out += ellipse(896, 136, 90, 90, MUSTARD) + ellipse(936, 106, 80, 80, NIGHT, outline=False)   # moon on the crib's arm
    out += sticker('box-bayi-kelambu', 50, 115, 725)
    out += rrect(1050, 690, 250, 26, 10, '#C08A5E') + rrect(1080, 716, 22, 120, 6, '#C08A5E') + rrect(1248, 716, 22, 120, 6, '#C08A5E')
    out += rrect(1095, 530, 160, 160, 60, SAGE)                                  # round little machine
    out += ellipse(1175, 600, 48, 48, CREAM)
    out += ''.join(ellipse(1175 + dx, 600 + dy, 5, 5, INK, outline=False) for dx in (-20, 0, 20) for dy in (-20, 0, 20))
    out += ellipse(1175, 667, 9, 9, TERRA)
    for k in range(3):                                                            # soft sound, fading toward the crib
        r = 60 + 42 * k
        out += f'<path d="M {1080 - 42 * k} {610 - r * .7:.0f} Q {1080 - 42 * k - r * .45:.0f} 610 {1080 - 42 * k} {610 + r * .7:.0f}" fill="none" stroke="{MUSTARD}" stroke-width="9" stroke-linecap="round" opacity="{1 - .3 * k:.1f}"/>'
    return svg_doc(WD, 1077, f'<g transform="translate(0 110)">{out}</g>', NIGHT)   # the card at art_top 650 is 818 x 640


if __name__ == '__main__':
    f = ROOT / 'design/svg/kit/v3-suara-tidur-cover'
    f.with_suffix('.svg').write_text(art())
    cairosvg.svg2png(bytestring=art().encode(), write_to=str(f.with_suffix('.png')))

"""Lingkar kepala cover art, drawn with kit v2 (zero credits).

Safety point: the tape goes around the WIDEST part of the head, across the forehead just above the
eyebrows and above the ears (WHO / Buku KIA way of measuring). Never across the top of the head.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import (baby_sitting, tube, hand, line, svg_doc, INK, MUSTARD, MUSTARD_SH, SAGE, SAGE_SH, W)

ROOT = Path(__file__).resolve().parents[1]


def scene(Wd=1376, H=724):
    s = 2.0
    cx, by = Wd / 2, 340 + 268 * 2.0
    r, hy = 80 * s, by - 268 * s                      # same head maths as kit.baby_sitting
    body = baby_sitting(cx, by, s, mood='senang', arms='lap')
    ty = hy - 0.36 * r                                 # band centre: above the brows (hy-0.22r) and the ear tops (hy-0.1r)
    band = f'M{cx - 1.03 * r:.1f},{ty + 4:.1f} Q{cx:.1f},{ty - 0.16 * r:.1f} {cx + 1.03 * r:.1f},{ty + 4:.1f}'
    tape = (f'<path d="{band}" fill="none" stroke="{INK}" stroke-width="{0.2 * r + 2 * W * s:.1f}" stroke-linecap="butt"/>'
            f'<path d="{band}" fill="none" stroke="{MUSTARD}" stroke-width="{0.2 * r:.1f}" stroke-linecap="butt"/>')
    ticks = ''
    for i in range(-8, 9):
        x = cx + i * 0.11 * r
        k = (i / 8.0)
        y = ty + 4 - 0.16 * r * (1 - k * k) * 0.5 * 2 / 2 - 0.08 * r * (1 - k * k)
        ticks += line([(x, y - 0.07 * r), (x, y + (0.03 if i % 2 else 0.07) * r)], 1, 2.2)
    # tails from the head sides out to the parent's hands, sleeves coming in from the edges
    tails = ''
    for sx in (-1, 1):
        x0 = cx + sx * 1.0 * r
        hx, hyy = cx + sx * 2.05 * r, ty + 0.25 * r
        tails += tube([(x0, ty + 4), (cx + sx * 1.45 * r, ty + 0.05 * r), (hx - sx * 10, hyy)], 0.16 * r, MUSTARD, s)
        sleeve = [(cx + sx * 3.9 * r, hyy + 0.9 * r), (cx + sx * 3.0 * r, hyy + 0.45 * r), (hx + sx * 0.55 * r, hyy + 0.05 * r)]
        tails += tube(sleeve, 0.62 * r, SAGE, s)
        tails += tube([sleeve[-1], (hx + sx * 0.28 * r, hyy)], 0.42 * r, MUSTARD_SH, s)   # cuff
        tails += hand(hx + sx * 0.18 * r, hyy, 180 if sx > 0 else 0, 1.6 * s)
    return svg_doc(Wd, H, body + tails + tape + ticks)


if __name__ == '__main__':
    out = ROOT / 'design/svg/kit/p02-lingkar-cover'
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = scene()
    out.with_suffix('.svg').write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out.with_suffix('.png')))
    print(out.with_suffix('.png'))

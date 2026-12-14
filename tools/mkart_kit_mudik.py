"""Mudik cover art, kit v2, side view of the back seat. Front of the car is on the LEFT in both panels.

Safety points (AAP HealthyChildren): left panel = wrong (baby held on a lap, no car seat);
right panel = right (infant car seat on the BACK seat, REAR-FACING: baby's face and the seat opening
point to the right, toward the back of the car; harness over the shoulders).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import (blob, shade, tube, line, ellipse, hand, face, svg_doc, smooth,
                 INK, W, SKIN, SKIN_SH, BLUSH, TERRA, TERRA_SH, SAGE, SAGE_SH, MUSTARD, MUSTARD_SH, CREAM)

ROOT = Path(__file__).resolve().parents[1]
SEAT, SEAT_SH = '#B98A62', '#9E7350'
GLASS = '#CFE3EA'
HIJ, HIJ_SH = '#D46F4F', '#BD5C3E'


def rrect(x, y, w, h, r, fill, rot=0):
    tr = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{W}"{tr}/>'


def badge(cx, cy, ok):
    col = '#7FA98F' if ok else '#D9694A'
    out = f'<circle cx="{cx}" cy="{cy}" r="46" fill="{col}" stroke="{INK}" stroke-width="{W}"/>'
    if ok:
        out += f'<path d="M{cx - 22},{cy + 2} L{cx - 6},{cy + 18} L{cx + 24},{cy - 16}" fill="none" stroke="#FBF4EA" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        out += (f'<path d="M{cx - 18},{cy - 18} L{cx + 18},{cy + 18} M{cx + 18},{cy - 18} L{cx - 18},{cy + 18}" '
                f'fill="none" stroke="#FBF4EA" stroke-width="13" stroke-linecap="round"/>')
    return out


def car(x0):
    """Back seat seen from the side, front of the car to the left."""
    out = rrect(x0 + 40, 70, 560, 600, 60, '#F3E7D6')                       # cabin
    out += rrect(x0 + 120, 110, 440, 200, 40, GLASS)                         # side window
    out += line([(x0 + 340, 110), (x0 + 340, 310)], 1, 5)                    # window pillar
    out += rrect(x0 + 55, 230, 80, 380, 34, SEAT_SH, rot=-6)                 # front seat back (front = left)
    out += rrect(x0 + 470, 270, 95, 360, 38, SEAT, rot=8)                    # back seat backrest
    out += rrect(x0 + 150, 545, 430, 85, 34, SEAT)                           # back seat cushion
    return out


def baby_profile(cx, cy, r, s=1.0, facing=1):
    """Bald baby head in profile; facing=1 looks right."""
    f = facing
    head = [(cx, cy - r), (cx + f * 0.85 * r, cy - 0.55 * r), (cx + f * 1.02 * r, cy + 0.1 * r),
            (cx + f * 0.8 * r, cy + 0.8 * r), (cx, cy + 0.95 * r), (cx - f * 0.85 * r, cy + 0.6 * r),
            (cx - f * 0.95 * r, cy - 0.2 * r), (cx - f * 0.7 * r, cy - 0.8 * r)]
    out = blob(head, SKIN, s)
    out += ellipse(cx - f * 0.1 * r, cy + 0.1 * r, 0.16 * r, 0.21 * r, SKIN, s)                 # ear
    out += ellipse(cx + f * 0.55 * r, cy - 0.05 * r, 0.09 * r, 0.11 * r, INK, s, outline=False)  # eye
    out += ellipse(cx + f * 0.58 * r, cy - 0.09 * r, 0.035 * r, 0.035 * r, '#FFFFFF', s, outline=False)
    out += ellipse(cx + f * 0.55 * r, cy + 0.32 * r, 0.15 * r, 0.09 * r, BLUSH, s, outline=False)
    out += line([(cx + f * 0.68 * r, cy + 0.48 * r), (cx + f * 0.8 * r, cy + 0.55 * r), (cx + f * 0.9 * r, cy + 0.45 * r)], s, 4)
    out += line([(cx - f * 0.05 * r, cy - 0.98 * r), (cx + f * 0.08 * r, cy - 1.2 * r), (cx + f * 0.22 * r, cy - 1.12 * r)], s, 4.5)
    return out


def panel_wrong(x0):
    out = car(x0)
    # mum in profile, sitting on the back seat facing left (toward the front), seat belt on
    out += blob([(x0 + 330, 330), (x0 + 430, 320), (x0 + 470, 560), (x0 + 330, 570), (x0 + 300, 450)], SAGE)   # torso
    out += shade([(x0 + 420, 330), (x0 + 450, 340), (x0 + 465, 555), (x0 + 430, 560)], SAGE_SH)
    out += tube([(x0 + 400, 560), (x0 + 250, 560), (x0 + 225, 650)], 80, SAGE)                                    # thigh + shin
    # head with hijab, profile facing left
    out += blob([(x0 + 370, 170), (x0 + 450, 200), (x0 + 470, 290), (x0 + 440, 360), (x0 + 330, 365),
                 (x0 + 300, 280), (x0 + 310, 200)], HIJ)
    out += shade([(x0 + 430, 210), (x0 + 460, 270), (x0 + 440, 350), (x0 + 415, 350), (x0 + 440, 280)], HIJ_SH)
    out += blob([(x0 + 320, 220), (x0 + 375, 215), (x0 + 395, 290), (x0 + 360, 330), (x0 + 315, 320), (x0 + 300, 270)], SKIN)
    out += line([(x0 + 322, 262), (x0 + 334, 258), (x0 + 344, 263)], 1, 4)                                        # closed eye
    out += ellipse(x0 + 335, x0 * 0 + 290, 13, 8, BLUSH, outline=False)
    out += line([(x0 + 316, 300), (x0 + 326, 306), (x0 + 336, 302)], 1, 4)
    # seat belt over her shoulder only
    out += line([(x0 + 440, 330), (x0 + 330, 540)], 1, 12, '#6E6259')
    # baby on her lap, in her arms, nothing holding the baby but her
    out += blob([(x0 + 200, 440), (x0 + 300, 430), (x0 + 330, 520), (x0 + 210, 540)], TERRA)
    out += baby_profile(x0 + 175, 420, 52, 1, facing=-1)
    out += tube([(x0 + 420, 380), (x0 + 360, 470), (x0 + 250, 475)], 40, SAGE)                                   # her arm around the baby
    out += hand(x0 + 240, 472, 180, 1.4)
    out += badge(x0 + 520, 150, False)
    return out


def panel_right(x0):
    out = car(x0)
    # infant car seat on the back seat, REAR-FACING: shell opening and baby face toward the right (rear)
    shell = [(x0 + 230, 380), (x0 + 300, 520), (x0 + 420, 555), (x0 + 480, 520), (x0 + 470, 470),
             (x0 + 380, 470), (x0 + 300, 370)]
    out += blob([(x0 + 200, 545), (x0 + 470, 540), (x0 + 480, 575), (x0 + 205, 580)], '#6E6259')               # base
    out += blob(shell, '#6E6259')
    out += blob([(x0 + 255, 385), (x0 + 310, 490), (x0 + 410, 525), (x0 + 460, 500), (x0 + 380, 480),
                 (x0 + 310, 390)], MUSTARD)                                                                        # padding
    # baby lying in the seat, reclined, face pointing up-right toward the rear window
    out += tube([(x0 + 330, 460), (x0 + 400, 490), (x0 + 455, 480)], 58, TERRA)                                   # body
    out += tube([(x0 + 440, 482), (x0 + 470, 450)], 32, TERRA)                                                    # legs bent
    out += ellipse(x0 + 478, 440, 16, 12, SKIN)
    out += baby_profile(x0 + 300, 420, 50, 1, facing=1)
    # harness straps over both shoulders, buckle
    out += line([(x0 + 335, 450), (x0 + 395, 500)], 1, 9, '#3F4A6B')
    out += line([(x0 + 355, 440), (x0 + 405, 488)], 1, 9, '#3F4A6B')
    out += ellipse(x0 + 400, 496, 11, 9, '#C9CED6')
    # carry handle folded back
    out += f'<path d="M{x0 + 250},{400} Q{x0 + 330},{300} {x0 + 450},{470}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
    out += f'<path d="M{x0 + 250},{400} Q{x0 + 330},{300} {x0 + 450},{470}" fill="none" stroke="#6E6259" stroke-width="12" stroke-linecap="round"/>'
    # seat belt routed through the base
    out += line([(x0 + 520, 330), (x0 + 470, 560)], 1, 10, '#3F4A6B')
    out += badge(x0 + 520, 150, True)
    return out


def scene(Wd=1376, H=893):
    # 893 high = the v3 cover card's shape (818 x 530), so nothing is cropped
    body = panel_wrong(16) + panel_right(700)
    return svg_doc(Wd, H, f'<g transform="translate(0,95)">{body}</g>')


if __name__ == '__main__':
    out = ROOT / 'design/svg/kit/v3-mudik-cover'
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = scene()
    out.with_suffix('.svg').write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out.with_suffix('.png')))
    print(out.with_suffix('.png'))

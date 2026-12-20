"""TemanTumbuh drawing kit v2 (Dec 2026): code-drawn figures in the house picture-book style.

Lessons taken from Fluent Emoji (MIT, studied in /design/refs/fluent) and from our own traced AI art:
1. Outline everything in one dark-brown ink at one width (INK, W), round caps and joins.
2. Limbs are TUBES: a smooth path stroked twice (ink at width+2W, then fill colour). Elbows and
   knees bend through a middle point; no straight sticks.
3. Shapes are smooth curves (Catmull-Rom through a few points), never bare circles and rectangles.
   Heads are eggs, wider at the cheeks.
4. Layer each part: base fill, one darker shade shape on the far side, one small highlight.
5. Faces: dark dot eyes with a white glint, soft brows, small smile, blush ovals on the cheeks.
Everything returns SVG strings; compose with svg_doc(). Colours come from design/tokens.json values.
"""
import math

INK = '#4A3F35'
W = 4  # outline width at scale 1 (AI art is about 3.5 to 4)
SKIN, SKIN_SH = '#F6CDBD', '#E9B19E'
BLUSH = '#F2A08C'
TERRA, TERRA_SH = '#E07856', '#C9623F'
SAGE, SAGE_SH = '#9DBFA6', '#7FA98F'
MUSTARD, MUSTARD_SH = '#F3C45F', '#E0A93A'
CREAM = '#FBF4EA'


def smooth(pts, closed=False, t=0.5):
    """Catmull-Rom spline through pts -> SVG path d (cubic Beziers)."""
    p = list(pts)
    if closed:
        p = [p[-1]] + p + [p[0], p[1]]
    else:
        p = [p[0]] + p + [p[-1]]
    d = f'M{p[1][0]:.1f},{p[1][1]:.1f}'
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d + (' Z' if closed else '')


def blob(pts, fill, s=1.0, ink=INK):
    return f'<path d="{smooth(pts, True)}" fill="{fill}" stroke="{ink}" stroke-width="{W * s:.1f}" stroke-linejoin="round"/>'


def shade(pts, fill):
    """Shade or highlight shape, no outline (drawn inside a part, before its outline is redrawn)."""
    return f'<path d="{smooth(pts, True)}" fill="{fill}"/>'


def tube(pts, width, fill, s=1.0, ink=INK):
    d = smooth(pts)
    return (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{width + 2 * W * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{width:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def line(pts, s=1.0, w=None, col=INK):
    return f'<path d="{smooth(pts)}" fill="none" stroke="{col}" stroke-width="{(w or W) * s:.1f}" stroke-linecap="round"/>'


def ellipse(cx, cy, rx, ry, fill, s=1.0, outline=True, rot=0):
    st = f' stroke="{INK}" stroke-width="{W * s:.1f}"' if outline else ''
    tr = f' transform="rotate({rot} {cx} {cy})"' if rot else ''
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{st}{tr}/>'


def hand(x, y, ang, s=1.0, skin=SKIN):
    """Mitten hand with a thumb, pointing along ang (degrees, 0 = right)."""
    a = math.radians(ang)
    ux, uy, vx, vy = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    P = lambda u, v: (x + (u * ux + v * vx) * s, y + (u * uy + v * vy) * s)
    palm = [P(-6, -12), P(10, -14), P(22, -9), P(26, 2), P(20, 12), P(4, 14), P(-6, 11)]
    thumb = [P(2, -10), P(8, -22), P(16, -21), P(15, -9)]
    return blob(thumb, skin, s) + blob(palm, skin, s) + line([P(10, -3), P(20, -2)], s, 3)


def face(cx, cy, r, s=1.0, mood='senang', look=(0, 0)):
    """Eyes, brows, mouth and blush for an egg head of radius r centred at (cx, cy)."""
    ex, ey = r * 0.38, cy + r * 0.08
    lx, ly = look
    out = ''
    for sx in (-1, 1):
        x = cx + sx * ex
        if mood == 'tidur':  # closed eyes: soft downward arcs
            out += line([(x - r * 0.12, ey), (x, ey + r * 0.07), (x + r * 0.12, ey)], s, 4)
        else:
            out += ellipse(x + sx * 0 + lx, ey + ly, r * 0.085, r * 0.11, INK, outline=False)
            out += ellipse(x + lx + r * 0.03, ey + ly - r * 0.04, r * 0.03, r * 0.03, '#FFFFFF', outline=False)
        out += ellipse(cx + sx * r * 0.58, cy + r * 0.36, r * 0.16, r * 0.1, BLUSH, outline=False)
        out += line([(x - r * 0.1, ey - r * 0.26), (x, ey - r * 0.3), (x + r * 0.1, ey - r * 0.27)], s, 3.5)
    my = cy + r * 0.42
    if mood == 'senang':
        out += line([(cx - r * 0.17, my), (cx, my + r * 0.12), (cx + r * 0.17, my)], s, 4.5)
    elif mood == 'tawa':
        out += f'<path d="M{cx - r * 0.2:.1f},{my:.1f} Q{cx:.1f},{my + r * 0.34:.1f} {cx + r * 0.2:.1f},{my:.1f} Z" fill="#B5543A" stroke="{INK}" stroke-width="{4 * s}" stroke-linejoin="round"/>'
    elif mood == 'tidur':
        out += line([(cx - r * 0.08, my + r * 0.02), (cx, my + r * 0.06), (cx + r * 0.08, my + r * 0.02)], s, 4)
    else:  # tenang
        out += line([(cx - r * 0.1, my + r * 0.04), (cx + r * 0.1, my + r * 0.04)], s, 4)
    return out


def baby_head(cx, cy, r, s=1.0, mood='senang', tuft=True, look=(0, 0)):
    """Bald baby head: egg shape, ears, a hair tuft, far-side shade, face."""
    ears = ''.join(ellipse(cx + sx * r * 0.98, cy + r * 0.12, r * 0.17, r * 0.22, SKIN, s) for sx in (-1, 1))
    egg = [(cx, cy - r * 1.02), (cx + r * 0.82, cy - r * 0.62), (cx + r * 1.0, cy + r * 0.15),
           (cx + r * 0.7, cy + r * 0.82), (cx, cy + r * 0.98), (cx - r * 0.7, cy + r * 0.82),
           (cx - r * 1.0, cy + r * 0.15), (cx - r * 0.82, cy - r * 0.62)]
    sh = [(cx + r * 0.55, cy - r * 0.7), (cx + r * 0.95, cy + r * 0.1), (cx + r * 0.62, cy + r * 0.8),
          (cx + r * 0.4, cy + r * 0.86), (cx + r * 0.78, cy + r * 0.1)]
    tf = line([(cx - r * 0.12, cy - r * 0.98), (cx - r * 0.02, cy - r * 1.22), (cx + r * 0.16, cy - r * 1.18),
               (cx + r * 0.1, cy - r * 1.04)], s, 4.5) if tuft else ''
    return (ears + f'<path d="{smooth(egg, True)}" fill="{SKIN}"/>' + shade(sh, SKIN_SH)
            + f'<path d="{smooth(egg, True)}" fill="none" stroke="{INK}" stroke-width="{W * s}"/>'
            + tf + face(cx, cy, r, s, mood, look))


def baby_sitting(cx, by, s=1.0, onesie=TERRA, onesie_sh=TERRA_SH, mood='senang', arms='up'):
    """Seated baby, onesie, legs in front, base of the bottom at (cx, by). arms: up | lap | reach."""
    r = 80 * s
    hy = by - 268 * s
    body = [(cx, hy + r * 0.9), (cx + 62 * s, hy + 105 * s), (cx + 82 * s, by - 60 * s), (cx + 60 * s, by - 8 * s),
            (cx, by), (cx - 60 * s, by - 8 * s), (cx - 82 * s, by - 60 * s), (cx - 62 * s, hy + 105 * s)]
    body_sh = [(cx + 40 * s, hy + 110 * s), (cx + 78 * s, by - 60 * s), (cx + 55 * s, by - 12 * s), (cx + 30 * s, by - 20 * s),
               (cx + 55 * s, by - 70 * s)]
    legs = ''
    for sx in (-1, 1):
        legs += tube([(cx + sx * 40 * s, by - 30 * s), (cx + sx * 95 * s, by - 8 * s), (cx + sx * 70 * s, by + 18 * s)],
                     44 * s, onesie, s)
        legs += ellipse(cx + sx * 58 * s, by + 26 * s, 26 * s, 17 * s, SKIN, s, rot=sx * -12)
    sh_y = hy + 120 * s
    if arms == 'up':
        A = [[(cx + sx * 55 * s, sh_y), (cx + sx * 100 * s, sh_y - 40 * s), (cx + sx * 112 * s, sh_y - 105 * s)] for sx in (-1, 1)]
        H = [(cx + sx * 114 * s, sh_y - 118 * s, -90 + sx * 15) for sx in (-1, 1)]
    elif arms == 'reach':
        A = [[(cx + sx * 55 * s, sh_y), (cx + sx * 95 * s, sh_y + 20 * s), (cx + sx * 140 * s, sh_y - 10 * s)] for sx in (-1, 1)]
        H = [(cx + sx * 150 * s, sh_y - 14 * s, 90 - sx * 90 - 10 * sx) for sx in (-1, 1)]
    elif arms == 'wave':  # left hand on the lap, right hand up and waving
        A = [[(cx - 55 * s, sh_y), (cx - 78 * s, sh_y + 60 * s), (cx - 45 * s, by - 50 * s)],
             [(cx + 55 * s, sh_y), (cx + 110 * s, sh_y - 30 * s), (cx + 128 * s, sh_y - 100 * s)]]
        H = [(cx - 38 * s, by - 46 * s, 60), (cx + 130 * s, sh_y - 114 * s, -80)]
    else:  # lap
        A = [[(cx + sx * 55 * s, sh_y), (cx + sx * 78 * s, sh_y + 60 * s), (cx + sx * 45 * s, by - 50 * s)] for sx in (-1, 1)]
        H = [(cx + sx * 38 * s, by - 46 * s, 90 + sx * 30) for sx in (-1, 1)]
    arm = ''.join(tube(a, 34 * s, onesie, s) for a in A) + ''.join(hand(x, y, g, 1.35 * s) for x, y, g in H)
    collar = line([(cx - 26 * s, hy + r * 0.95), (cx, hy + r * 1.08), (cx + 26 * s, hy + r * 0.95)], s, 4)
    seam = line([(cx, hy + r * 1.1), (cx, by - 40 * s)], s, 3, onesie_sh)
    return (legs + f'<path d="{smooth(body, True)}" fill="{onesie}"/>' + shade(body_sh, onesie_sh)
            + f'<path d="{smooth(body, True)}" fill="none" stroke="{INK}" stroke-width="{W * s}"/>' + seam + collar
            + arm + baby_head(cx, hy, r, s, mood))


def svg_doc(w, h, body, ground=CREAM):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="{ground}"/>{body}</svg>')


if __name__ == '__main__':
    import sys, cairosvg
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kit-demo.png'
    body = (baby_sitting(260, 520, 1.0, mood='tawa', arms='up')
            + baby_sitting(640, 520, 1.0, MUSTARD, MUSTARD_SH, mood='senang', arms='lap')
            + baby_sitting(1050, 520, 1.0, SAGE, SAGE_SH, mood='tenang', arms='reach'))
    cairosvg.svg2png(bytestring=svg_doc(1376, 640, body).encode(), write_to=out)
    print(out)

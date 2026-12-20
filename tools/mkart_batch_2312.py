"""Cover art for the 23 Dec 2026 to 1 Jan 2027 batch, drawn with kit v2 and the sticker library.
Zero image credits. Canvas 1376 x 893 = the v3 cover card's shape (818 x 530), so nothing is cropped.

Safety points drawn on purpose:
- tidur siang: baby on its back on a flat mattress, nothing else in the bed (no pillow, blanket or toys).
- pesawat: no baby on a lap (AAP advises against lap travel); baby only seen in a window.
- kembang api: fireworks far away, baby wearing earmuffs.
"""
import json, math, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cairosvg
from kit import (baby_sitting, baby_head, tube, blob, shade, line, ellipse, hand, svg_doc, smooth,
                 INK, W, SKIN, SKIN_SH, BLUSH, TERRA, TERRA_SH, SAGE, SAGE_SH, MUSTARD, MUSTARD_SH, CREAM)

ROOT = Path(__file__).resolve().parents[1]
WD, H = 1376, 893
NIGHT, SKY, WHITE = '#2E3454', '#CFE3EA', '#FFFFFF'


def rrect(x, y, w, h, r, fill, sw=W):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def sticker(name, x, y, h):
    cat = json.load(open(ROOT / 'design/stickers/catalog.json'))
    raw = open(ROOT / cat[name]['svg']).read()
    vw, vh = [float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', raw).groups()]
    body = raw[raw.index('>', raw.index('<svg')) + 1: raw.rindex('</svg>')]
    return f'<svg x="{x}" y="{y}" width="{h * vw / vh:.1f}" height="{h}" viewBox="0 0 {vw:g} {vh:g}">{body}</svg>'


def cloud(cx, cy, s=1.0):
    pts = [(cx - 110 * s, cy + 30 * s), (cx - 90 * s, cy - 20 * s), (cx - 40 * s, cy - 45 * s), (cx + 10 * s, cy - 60 * s),
           (cx + 70 * s, cy - 40 * s), (cx + 115 * s, cy + 5 * s), (cx + 100 * s, cy + 40 * s), (cx, cy + 48 * s)]
    return blob(pts, WHITE, s)


def demam():
    b = baby_sitting(560, 820, 1.55, mood='tenang', arms='lap')
    t = rrect(930, 170, 70, 470, 35, WHITE) + f'<rect x="950" y="380" width="30" height="250" rx="15" fill="{TERRA}"/>'
    t += ellipse(965, 680, 62, 62, TERRA) + ''.join(line([(1000, y), (1030, y)], 1, 4) for y in range(220, 600, 55))
    sweat = blob([(410, 300), (425, 270), (440, 300), (425, 318)], SKY, 0.8)
    return svg_doc(WD, H, b + t + sweat)


def pesawat():
    out = cloud(260, 700, 1.4) + cloud(1150, 260, 1.1) + cloud(1060, 760, 1.2)
    out += blob([(560, 470), (700, 470), (560, 760), (480, 740)], '#E9DCC8')                      # lower wing
    out += tube([(250, 430), (700, 415), (1060, 420)], 190, WHITE)                                   # fuselage
    out += blob([(1040, 330), (1150, 360), (1190, 430), (1140, 500), (1040, 510)], WHITE)            # nose
    out += blob([(1100, 380), (1160, 395), (1170, 430), (1110, 420)], SKY)                           # cockpit
    out += blob([(240, 360), (180, 170), (250, 160), (360, 350)], TERRA)                             # tail fin
    out += blob([(600, 380), (760, 380), (640, 150), (560, 160)], '#E9DCC8')                         # upper wing
    for i, x in enumerate(range(380, 1000, 110)):
        if i == 3:
            out += ellipse(x, 430, 46, 52, SKY) + baby_head(x, 436, 30, 0.6, mood='senang', tuft=True)
        else:
            out += ellipse(x, 430, 30, 36, SKY)
    out += tube([(250, 505), (1050, 500)], 14, TERRA)                                                # stripe
    return svg_doc(WD, H, out, SKY)


def dadah():
    b = baby_sitting(688, 830, 1.55, SAGE, SAGE_SH, mood='tawa', arms='wave')
    waves = ''
    for k in range(2):  # motion marks beside the waving hand only
        x0 = 688 + 300 + k * 38
        waves += line([(x0, 170 + k * 10), (x0 + 18, 220 + k * 10), (x0, 270 + k * 10)], 1, 6, MUSTARD_SH)
    return svg_doc(WD, H, b + waves)


def tidur_siang():
    """Seen from above: baby on its back, face up, on a flat mattress with a fitted sheet. Nothing else in the bed."""
    out = ellipse(1200, 150, 80, 80, MUSTARD) + ''.join(
        line([(1200 + 112 * math.cos(a), 150 + 112 * math.sin(a)), (1200 + 150 * math.cos(a), 150 + 150 * math.sin(a))], 1, 8, MUSTARD_SH)
        for a in [i * math.pi / 4 for i in range(8)])
    out += rrect(330, 70, 720, 790, 60, WHITE) + rrect(360, 100, 660, 730, 46, '#EEF3EF', 3)
    cx = 690
    for sx in (-1, 1):
        out += tube([(cx + sx * 70, 600), (cx + sx * 95, 700), (cx + sx * 85, 770)], 66, TERRA)
        out += ellipse(cx + sx * 85, 790, 30, 24, SKIN)
        out += tube([(cx + sx * 90, 400), (cx + sx * 150, 470), (cx + sx * 160, 540)], 48, TERRA) + hand(cx + sx * 162, 560, 90, 1.3)
    body = [(cx, 360), (cx + 110, 390), (cx + 125, 560), (cx, 640), (cx - 125, 560), (cx - 110, 390)]
    out += blob(body, TERRA) + line([(cx, 400), (cx, 600)], 1, 3, TERRA_SH)
    out += baby_head(cx, 265, 112, 1.3, mood='tidur')
    zz = ''.join(line([(x, y), (x + 34, y), (x, y + 34), (x + 34, y + 34)], 1, 6, SAGE_SH) for x, y in [(880, 170), (950, 110)])
    return svg_doc(WD, H, out + zz)


def grafik():
    x0, x1, yb, yt = 170, 1210, 780, 110
    out = rrect(110, 70, 1160, 760, 40, WHITE) + '<clipPath id="card"><rect x="113" y="73" width="1154" height="754" rx="38"/></clipPath><g clip-path="url(#card)">'
    def curve(k):
        pts = []
        for i in range(0, 41):
            t = i / 40
            g = 1 - math.exp(-3.2 * t)
            pts.append((x0 + t * (x1 - x0), yb - 90 - k * 70 - g * 330 - k * g * 40))
        return pts
    bands = [(-1, 0, TERRA), (0, 1, MUSTARD), (1, 4, SAGE), (4, 5.5, MUSTARD)]
    for lo, hi, col in bands:
        a, b = curve(lo), curve(hi)
        d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in a) + ' L' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in reversed(b)) + ' Z'
        out += f'<path d="{d}" fill="{col}" opacity="0.55"/>'
    out += '</g>' + line([(x0, yb), (x1, yb)], 1, 5) + line([(x0, yb), (x0, yt)], 1, 5)
    dots = [(t, 2.5) for t in (0.05, 0.17, 0.3, 0.44, 0.58, 0.72, 0.86)]
    pts = []
    for t, k in dots:
        g = 1 - math.exp(-3.2 * t)
        pts.append((x0 + t * (x1 - x0), yb - 90 - k * 70 - g * 330 - k * g * 40))
    out += line(pts, 1, 7, INK) + ''.join(ellipse(x, y, 16, 16, TERRA) for x, y in pts)
    return svg_doc(WD, H, out)


def kembang_api():
    out = ''
    for cx, cy, r, col in [(260, 190, 120, MUSTARD), (1120, 160, 100, TERRA), (720, 110, 70, SKY), (980, 330, 60, MUSTARD)]:
        for i in range(12):
            a = i * math.pi / 6
            out += line([(cx + 0.35 * r * math.cos(a), cy + 0.35 * r * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], 1, 7, col)
        out += ellipse(cx, cy, 10, 10, col, outline=False)
    out += ''.join(ellipse(x, y, 5, 5, '#FBF4EA', outline=False) for x, y in [(120, 420), (460, 90), (600, 300), (1260, 420), (880, 60), (1230, 620)])
    b = baby_sitting(688, 1010, 1.6, MUSTARD, MUSTARD_SH, mood='senang', arms='lap')
    r, hy = 80 * 1.6, 1010 - 268 * 1.6
    band = tube([(688 - 1.02 * r, hy + 0.05 * r), (688 - 0.6 * r, hy - 1.05 * r), (688 + 0.6 * r, hy - 1.05 * r), (688 + 1.02 * r, hy + 0.05 * r)], 26, SAGE_SH, 1.6)
    cups = ''.join(ellipse(688 + sx * 1.0 * r, hy + 0.12 * r, 0.3 * r, 0.38 * r, SAGE, 1.6) for sx in (-1, 1))
    return svg_doc(WD, H, out + b + band + cups, NIGHT)


def tes_tumit():
    out = tube([(150, 120), (330, 330), (470, 470)], 230, TERRA)                                      # leg in onesie
    foot = [(470, 360), (640, 330), (860, 360), (1010, 440), (1040, 560), (980, 650), (780, 700), (560, 720), (420, 680), (370, 560), (400, 440)]
    out += f'<path d="{smooth(foot, True)}" fill="{SKIN}"/>' + shade([(800, 380), (990, 450), (1030, 560), (960, 640), (880, 600), (930, 480)], SKIN_SH)
    out += f'<path d="{smooth(foot, True)}" fill="none" stroke="{INK}" stroke-width="{W}"/>'
    for i, (x, y, r) in enumerate([(1080, 470, 48), (1095, 575, 40), (1065, 660, 34), (1010, 725, 29), (940, 765, 25)]):
        out += ellipse(x, y, r, r * 0.9, SKIN)
    out += f'<circle cx="480" cy="640" r="62" fill="#F3D9B8" stroke="{INK}" stroke-width="{W}"/>'           # round plaster on the heel
    out += ''.join(ellipse(480 + dx, 640 + dy, 5, 5, '#C9A27E', outline=False) for dx, dy in [(-20, -15), (15, -20), (0, 10), (-15, 20), (22, 15)])
    return svg_doc(WD, H, out)


def jinjit():
    cx, top = 688, 120
    out = line([(160, 830), (1220, 830)], 1, 6)
    out += ''.join(ellipse(x, 840, 60, 10, '#E9DCC8', outline=False) for x in [640, 740])
    for sx in (-1, 1):                                                       # legs straight down, heels lifted, toes on the floor
        x = cx + sx * 52
        out += tube([(x, 560), (x + sx * 6, 680), (x + sx * 4, 735)], 62, '#3F4A6B')
        # foot pointing down: heel up near the ankle, only the toes touch the floor
        out += blob([(x - 34, 735), (x + 30, 735), (x + 22, 800), (x + 6, 830), (x - 12, 830), (x - 26, 795)], SKIN)
        out += line([(x - 50, 760), (x - 70, 760)], 1, 5, TERRA) + line([(x - 46, 780), (x - 62, 780)], 1, 5, TERRA)
    body = [(cx, 330), (cx + 120, 360), (cx + 140, 560), (cx, 590), (cx - 140, 560), (cx - 120, 360)]
    out += blob(body, MUSTARD) + shade([(cx + 70, 370), (cx + 130, 380), (cx + 135, 550), (cx + 95, 560)], MUSTARD_SH)
    for sx in (-1, 1):                                                       # arms out for balance
        out += tube([(cx + sx * 110, 390), (cx + sx * 200, 420), (cx + sx * 280, 380)], 50, MUSTARD) + hand(cx + sx * 300, 375, 90 - sx * 90, 1.4)
    out += baby_head(cx, 250, 112, 1.4, mood='tawa')
    out += ''.join(line([(cx + sx * (110 + k * 30), 800 - k * 25), (cx + sx * (130 + k * 30), 780 - k * 25)], 1, 5, TERRA) for sx in (-1, 1) for k in range(2))
    return svg_doc(WD, H, out)


def jam_tidur():
    out = ellipse(1150, 170, 90, 90, MUSTARD) + ellipse(1190, 140, 80, 80, NIGHT, outline=False)        # crescent moon
    out += ''.join(ellipse(x, y, 7, 7, '#FBF4EA', outline=False) for x, y in [(180, 120), (360, 220), (950, 90), (1260, 380), (120, 400), (820, 210)])
    out += sticker('box-bayi-kelambu', 310, 150, 720)
    return svg_doc(WD, H, out, NIGHT)


SCENES = {'v3-demam-umur': demam, 'v3-pesawat': pesawat, 'v3-dadah': dadah, 'v3-tidur-siang': tidur_siang,
          'v3-grafik-bb': grafik, 'v3-kembang-api': kembang_api, 'v3-tes-tumit': tes_tumit, 'v3-jinjit': jinjit,
          'v3-jam-tidur': jam_tidur}

if __name__ == '__main__':
    out_dir = ROOT / 'design/svg/kit'
    for slug, fn in SCENES.items():
        if len(sys.argv) > 1 and slug not in sys.argv[1:]:
            continue
        svg = fn()
        (out_dir / f'{slug}-cover.svg').write_text(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out_dir / f'{slug}-cover.png'))
        print(slug)

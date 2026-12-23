"""Art for the #MainBareng test (3 posts, Dec 2026): games a parent plays with a child on the slide.
Drawn with kit v2, zero image credits. Every picture has exactly one right answer; check() proves it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from kit import (blob, shade, tube, line, ellipse, hand, baby_head, svg_doc, INK, W, SKIN, TERRA, TERRA_SH, SAGE, SAGE_SH,
                 MUSTARD, MUSTARD_SH, CREAM)

ROOT = Path(__file__).resolve().parents[1]
WHITE, SKY, SKY_SH, NIGHT = '#FFFFFF', '#9cc3e6', '#6f9fca', '#2E3454'
SHADOW = '#5b5560'


def put(body, x, y, s=1.0, flip=False, rot=0):
    """Place art drawn around (0,0)."""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{body}</g>'


def duck(col=MUSTARD, sh=MUSTARD_SH):
    b = blob([(-95, 10), (-60, -15), (0, 0), (50, -10), (85, 10), (80, 60), (30, 88), (-45, 85), (-90, 55)], col)
    b += blob([(-40, 20), (10, 12), (35, 35), (0, 60), (-40, 50)], sh)
    b += blob([(92, -52), (138, -44), (134, -28), (94, -26)], TERRA)
    b += ellipse(52, -45, 50, 48, col) + ellipse(68, -54, 7, 9, INK, outline=False) + ellipse(70, -57, 2.5, 2.5, WHITE, outline=False)
    return b


def fish(col=TERRA, sh=TERRA_SH):
    b = blob([(-70, 0), (-125, -48), (-112, 0), (-125, 48)], sh)
    b += blob([(-80, 0), (-30, -52), (40, -50), (98, 0), (40, 50), (-30, 52)], col)
    b += line([(38, -34), (24, 0), (38, 34)], 1, 4) + blob([(-20, 4), (-48, 18), (-20, 28), (2, 14)], sh)
    b += ellipse(62, -12, 8, 10, INK, outline=False) + ellipse(64, -15, 3, 3, WHITE, outline=False)
    return b


SOCK = [(-34, -90), (34, -90), (36, 10), (92, 42), (98, 78), (60, 96), (-12, 76), (-38, 34)]


def sock(col, sh, pat):
    b = blob(SOCK, col)
    if pat == 'garis':
        b += ''.join(f'<rect x="-32" y="{y}" width="64" height="13" fill="{sh}"/>' for y in (-48, -20, 8))
    elif pat == 'titik':
        b += ''.join(ellipse(x, y, 8, 8, sh, outline=False) for x, y in [(-14, -45), (14, -28), (-14, -8), (12, 14), (0, 45), (40, 58), (68, 72)])
    elif pat == 'tumit':
        b += shade([(-36, 20), (-8, 36), (-4, 70), (-28, 55)], sh) + shade([(66, 40), (92, 46), (94, 78), (62, 90), (56, 62)], sh)
    b += f'<rect x="-40" y="-98" width="80" height="26" rx="10" fill="{sh}" stroke="{INK}" stroke-width="{W}"/>'
    return b


def umbrella():
    b = line([(0, -80), (0, 70), (14, 92), (34, 88), (38, 70)], 1, 10)
    b += (f'<path d="M-112,8 Q-100,-88 0,-92 Q100,-88 112,8 Q84,-14 56,8 Q28,-14 0,8 Q-28,-14 -56,8 Q-84,-14 -112,8 Z" fill="{TERRA}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>')
    return b + line([(-56, 6), (-40, -50), (0, -90)], 1, 3) + line([(56, 6), (40, -50), (0, -90)], 1, 3)


def car():
    b = blob([(-72, -8), (-46, -62), (34, -62), (68, -8)], SKY) + blob([(-120, 34), (-112, -10), (0, -16), (104, -8), (122, 34), (0, 44)], SAGE)
    b += line([(-6, -60), (-6, -14)], 1, 4)
    for x in (-62, 62):
        b += ellipse(x, 44, 30, 30, INK) + ellipse(x, 44, 12, 12, CREAM, outline=False)
    return b


def cup():
    b = f'<path d="M52,-34 Q108,-40 100,10 Q92,46 42,40" fill="none" stroke="{INK}" stroke-width="24"/><path d="M52,-34 Q108,-40 100,10 Q92,46 42,40" fill="none" stroke="{SKY}" stroke-width="15"/>'
    b += f'<path d="M-64,-66 L60,-66 L48,72 Q-2,86 -52,72 Z" fill="{SKY}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>'
    return b + ellipse(-2, -66, 62, 14, WHITE)


THINGS = {'bebek': duck, 'payung': umbrella, 'ikan': fish, 'mobil': car, 'gelas': cup}


def shadow(name):
    """Same shape in one flat colour, so the match is exact by construction."""
    import re
    s = re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{6}"', rf'\1="{SHADOW}"', THINGS[name]())
    return s


# --- game 1: odd one out ---
def level1():
    out = ''
    for i in range(6):
        c = (TERRA, TERRA_SH) if i == 4 else (MUSTARD, MUSTARD_SH)
        out += put(duck(*c), 225 + (i % 3) * 445, 290 + (i // 3) * 450, 1.42)
    return svg_doc(1376, 1009, out, '#E3F0F3')


def level2():
    out = ''
    for i in range(12):
        x, y = 200 + (i % 3) * 355, 130 + (i // 3) * 237
        out += put(fish(), x - (31 if i == 7 else 0), y, 1.15, flip=(i == 7))
    return svg_doc(1100, 970, out, '#DCEBF5')


SOCKS = [  # (colour, shade, pattern): five pairs and one single
    ('A', SAGE, SAGE_SH, 'garis'), ('B', MUSTARD, TERRA, 'titik'), ('C', SKY, NIGHT, 'tumit'), ('D', TERRA, CREAM, 'garis'),
    ('E', SAGE, CREAM, 'titik'), ('F', SKY, NIGHT, 'garis'), ('B', MUSTARD, TERRA, 'titik'), ('D', TERRA, CREAM, 'garis'),
    ('A', SAGE, SAGE_SH, 'garis'), ('C', SKY, NIGHT, 'tumit'), ('E', SAGE, CREAM, 'titik')]
ROT = [-14, 10, 28, -8, 16, -22, 34, 12, -30, 8, -16]


def level3():
    out = ''
    for i, (k, c, sh, p) in enumerate(SOCKS):
        row, col = divmod(i, 3)
        x = (190 + col * 350) if row < 3 else (360 + col * 350)
        y = 130 + row * 236
        out += put(sock(c, sh, p), x, y, 1.0, rot=ROT[i], flip=i in (2, 6, 8))
    return svg_doc(1100, 970, out, '#FBEFD6')


def answers():
    """Three answers side by side, each redrawn from its own level."""
    out = ''
    parts = [('Level 1', duck(TERRA, TERRA_SH), 1.3, False), ('Level 2', fish(), 1.2, True), ('Level 3', sock(SKY, NIGHT, 'garis'), 1.2, False)]
    txt = ['beda warna', 'beda arah', 'biru garis-garis']
    for i, ((lab, b, s, fl), t) in enumerate(zip(parts, txt)):
        x = 235 + i * 453
        out += f'<rect x="{x - 205}" y="30" width="410" height="480" rx="40" fill="{CREAM}"/>' + put(b, x, 200, s, flip=fl)
        for y, sz, col, tx in [(410, 52, TERRA_SH, lab), (470, 42, INK, t)]:
            out += f'<text x="{x}" y="{y}" font-family="Fredoka" font-weight="600" font-size="{sz}" fill="{col}" text-anchor="middle">{tx}</text>'
    return svg_doc(1376, 540, out, NIGHT)


# --- worksheet: match the shadow ---
LEFT = ['bebek', 'payung', 'ikan', 'mobil', 'gelas']
RIGHT = ['mobil', 'ikan', 'gelas', 'bebek', 'payung']


def sheet():
    out = ''
    for i, (a, b) in enumerate(zip(LEFT, RIGHT)):
        y = 130 + i * 250
        out += put(THINGS[a](), 170, y, 1.02) + ellipse(335, y, 11, 11, INK, outline=False)
        out += ellipse(695, y, 11, 11, INK, outline=False) + put(shadow(b), 860, y, 1.02)
    return svg_doc(1030, 1260, out, WHITE)


def sheet_cover():
    """One big duck, three shadows to choose from. No line drawn: the child gives the answer."""
    out = put(duck(), 400, 520, 2.75)
    for i, n in enumerate(['mobil', 'bebek', 'ikan']):
        y = 180 + i * 325
        out += f'<rect x="850" y="{y - 140}" width="440" height="280" rx="44" fill="{WHITE}" stroke="{INK}" stroke-width="{W}"/>' + put(shadow(n), 1065, y, 1.15)
    return svg_doc(1376, 1009, out, '#FBEFD6')


def ball(r=80):
    b = ellipse(0, 0, r, r, TERRA) + f'<path d="M{-r * .9},{-r * .3} Q0,{r * .25} {r * .9},{-r * .3}" fill="none" stroke="{CREAM}" stroke-width="{r * .2}"/>'
    return b + f'<circle r="{r}" fill="none" stroke="{INK}" stroke-width="{W}"/>'


def blocks():
    sq = lambda x, y, c: f'<rect x="{x}" y="{y}" width="78" height="78" rx="10" fill="{c}" stroke="{INK}" stroke-width="{W}"/>'
    return sq(-82, 0, SKY) + sq(4, 0, MUSTARD) + sq(-39, -82, SAGE)


def kid_head(cx, cy, r, mood, s=1.0, hair='#5A4334', look=(0, 0), pigtails=False):
    k = r / 112
    pts = [(-116, 0), (-112, -90), (-60, -142), (0, -152), (66, -140), (114, -88), (116, 0), (94, -46), (48, -80), (8, -58), (-40, -82), (-92, -44)]
    tails = ''.join(ellipse(cx + sx * 138 * k, cy - 20 * k, 34 * k, 46 * k, hair, s) for sx in (-1, 1)) if pigtails else ''
    return tails + baby_head(cx, cy, r, s, mood=mood, tuft=False, look=look) + blob([(cx + x * k, cy + y * k) for x, y in pts], hair, s)


def toddler(cx, top, s=1.0):
    """Child of about 3: big head, short legs, both hands up in a small "I don't know" shrug."""
    P = lambda x, y: (cx + x * s, top + y * s)
    out = ''
    for sx in (-1, 1):
        out += tube([P(sx * 46, 500), P(sx * 48, 590)], 50 * s, SKIN, s)
        out += blob([P(sx * 50 - 36, 590), P(sx * 50 + 36, 590), P(sx * 50 + 42, 630), P(sx * 50 - 42, 630)], TERRA, s)
        out += tube([P(sx * 44, 440), P(sx * 48, 510)], 82 * s, '#3F4A6B', s)
        out += tube([P(sx * 70, 325), P(sx * 145, 385), P(sx * 178, 310)], 46 * s, SAGE, s) + hand(*P(sx * 182, 288), -90 + sx * 25, 1.35 * s)
    out += blob([P(0, 265), P(88, 285), P(108, 390), P(104, 455), P(0, 470), P(-104, 455), P(-108, 390), P(-88, 285)], SAGE, s)
    return out + kid_head(*P(0, 155), 140 * s, 'senang', 1.2 * s, look=(6 * s, -6 * s))


def tadi_cover():
    b = ellipse(420, 962, 190, 16, '#E9DCC8', outline=False) + toddler(420, 65, 1.4)
    b += put(ball(), 860, 880, 1.0) + put(blocks(), 1130, 880, 1.0)
    b += f'<path d="M800,150 H1240 Q1320,150 1320,230 V320 Q1320,400 1240,400 H850 L655,385 L742,320 V230 Q742,150 800,150 Z" fill="{WHITE}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>'
    b += f'<text x="1030" y="304" font-family="Fredoka" font-weight="600" font-size="88" fill="{INK}" text-anchor="middle">Nggak tahu.</text>'
    return svg_doc(1376, 1009, b, '#FBEFD6')


def icon(body):
    return lambda: svg_doc(360, 360, body(), WHITE)


def check():
    from collections import Counter
    c = Counter(k for k, *_ in SOCKS)
    assert [k for k, n in c.items() if n == 1] == ['F'] and all(n in (1, 2) for n in c.values())
    looks = {}
    for k, *look in SOCKS:
        assert looks.setdefault(tuple(look), k) == k  # no two groups look the same
    assert sorted(LEFT) == sorted(RIGHT) and all(a != b for a, b in zip(LEFT, RIGHT))


ART = {'mb1-level1': level1, 'mb1-level2': level2, 'mb1-level3': level3, 'mb1-jawaban': answers,
       'mb2-lembar': sheet, 'mb2-cover': sheet_cover, 'mb3-cover': tadi_cover,
       'mb2-i2': icon(lambda: put(duck(), 158, 170, 1.2)), 'mb2-i3': icon(lambda: put(shadow('bebek'), 158, 170, 1.2)),
       'mb2-i4': icon(lambda: put(umbrella(), 180, 180, 1.3)),
       'mb3-i2': icon(lambda: put(ball(62), 88, 215) + put(blocks(), 256, 200)),
       'mb3-i3': icon(lambda: kid_head(180, 200, 105, 'senang', pigtails=True)),
       'mb3-i4': icon(lambda: kid_head(180, 200, 120, 'tawa'))}

if __name__ == '__main__':
    check()
    from playwright.sync_api import sync_playwright  # Chromium draws the text in our own font
    import re
    out = ROOT / 'design/svg/kit'
    face = f"@font-face{{font-family:Fredoka;src:url({(ROOT / 'fonts/fredoka-latin-600-normal.woff').as_uri()})}}*{{margin:0}}"
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in ART.items():
            svg = fn(); (out / f'{name}.svg').write_text(svg)
            w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', svg).groups())
            pg = b.new_page(viewport={'width': w, 'height': h})
            f = out / f'_{name}.html'; f.write_text(f'<meta charset="utf-8"><style>{face}</style>{svg}')
            pg.goto(f.as_uri()); pg.wait_for_timeout(200); pg.screenshot(path=str(out / f'{name}.png')); f.unlink(); pg.close()
        b.close()

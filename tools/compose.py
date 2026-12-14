"""Compose a scene from stickers (design/stickers/catalog.json). Zero credits.

python3 tools/compose.py scenes/<slug>.json
Scene: {"size": [1376, 768], "ground": "#FBF6EA",
        "floor": {"y": 640, "color": "#EFE3CC"},            # optional
        "items": [{"s": "badge-centang", "x": 1000, "y": 80, "h": 200, "flip": false}, ...]}
x, y = top-left corner; h = drawn height (width keeps the sticker's ratio). Later items sit on top.
Writes design/svg/composed/<slug>.svg and .png; point a slide's "art_path" at the PNG.
Run the ilustrasi safety check on the result like any other picture.
"""
import json, re, sys
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]


def main(scene_path):
    sc = json.load(open(scene_path))
    cat = json.load(open(ROOT / 'design/stickers/catalog.json'))
    W, H = sc.get('size', [1376, 768])
    parts = [f'<rect width="{W}" height="{H}" fill="{sc.get("ground", "#FBF6EA")}"/>']
    if sc.get('floor'):
        f = sc['floor']
        parts.append(f'<rect y="{f["y"]}" width="{W}" height="{H - f["y"]}" fill="{f["color"]}"/>')
    for it in sc['items']:
        m = cat[it['s']]
        raw = open(ROOT / m['svg']).read()
        vw, vh = [float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', raw).groups()]
        body = raw[raw.index('>', raw.index('<svg')) + 1: raw.rindex('</svg>')]
        h = it['h']; w = h * vw / vh
        flip = f' transform="translate({it["x"] * 2 + w},0) scale(-1,1)"' if it.get('flip') else ''
        parts.append(f'<g{flip}><svg x="{it["x"]}" y="{it["y"]}" width="{w:.1f}" height="{h}" '
                     f'viewBox="0 0 {vw:g} {vh:g}">{body}</svg></g>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(parts)}</svg>'
    out = ROOT / 'design/svg/composed' / Path(scene_path).stem
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix('.svg').write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(out.with_suffix('.png')))
    print(out.with_suffix('.png'))


if __name__ == '__main__':
    main(*sys.argv[1:])

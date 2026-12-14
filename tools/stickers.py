"""Sticker library: cut parts out of picked AI pictures, trace them to SVG, catalogue them.

python3 tools/stickers.py cut crops.json      # {name: [source_png_stem, [x0,y0,x1,y1], [tags]]}
Writes design/stickers/<name>.svg (transparent background) and updates design/stickers/catalog.json.
Background removal: flood fill from the crop edge, so only the cream ground connected to the
edge goes; cream inside a drawing (blanket, mat) stays.
"""
import json, sys
from pathlib import Path
import cv2, numpy as np, vtracer

ROOT = Path(__file__).resolve().parents[1]
SD = ROOT / 'design/stickers'
CFG = dict(filter_speckle=4, color_precision=7, layer_difference=16, mode='spline',
           corner_threshold=60, length_threshold=4, splice_threshold=45, path_precision=2)


def grab(c, keep_all=False):
    """GrabCut inside the crop, then keep the main shape (and big pieces next to it)."""
    h, w = c.shape[:2]
    m = np.zeros((h, w), np.uint8)
    bgd, fgd = np.zeros((1, 65)), np.zeros((1, 65))
    cv2.grabCut(c, m, (3, 3, w - 6, h - 6), bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
    a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a, 8)
    if n > 1 and not keep_all:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        a = np.where(lab == big, 255, 0).astype(np.uint8)
    # fill holes so cream areas inside the drawing stay opaque
    inv = cv2.bitwise_not(a); ff = inv.copy(); mm = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(ff, mm, (0, 0), 0)
    return cv2.bitwise_or(a, ff)


def cut_one(name, src, box, tags, tol=14, mode='grab', erase=()):
    if isinstance(mode, str) and mode.startswith('fill'):
        tol, mode = int(mode[4:] or 14), 'fill'
    img = cv2.imread(str(ROOT / 'design/svg/ai' / f'{src}.png'))
    x0, y0, x1, y1 = box
    c = img[y0:y1, x0:x1].copy()
    edge = np.concatenate([c[0], c[-1], c[:, 0], c[:, -1]])
    paper = np.median(edge[edge.sum(1) > 600], axis=0) if (edge.sum(1) > 600).any() else np.median(edge, axis=0)
    for ex0, ey0, ex1, ey1 in erase:  # paint neighbours (crop coords) with paper colour first
        c[ey0:ey1, ex0:ex1] = paper
    k = min(3.0, max(1.0, 500 / min(c.shape[:2])))  # small parts trace badly: enlarge first
    if k > 1:
        c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    h, w = c.shape[:2]
    if mode in ('grab', 'graball'):
        return finish(name, src, box, tags, c, grab(c, mode == 'graball'))
    mask = np.zeros((h + 2, w + 2), np.uint8)
    bg = np.median(np.concatenate([c[0], c[-1], c[:, 0], c[:, -1]]), axis=0)
    flags = 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8)
    for x in range(0, w, 4):
        for y in (0, h - 1):
            if np.abs(c[y, x].astype(int) - bg).max() <= tol and not mask[y + 1, x + 1]:
                cv2.floodFill(c, mask, (x, y), 0, (tol,) * 3, (tol,) * 3, flags)
    for y in range(0, h, 4):
        for x in (0, w - 1):
            if np.abs(c[y, x].astype(int) - bg).max() <= tol and not mask[y + 1, x + 1]:
                cv2.floodFill(c, mask, (x, y), 0, (tol,) * 3, (tol,) * 3, flags)
    alpha = 255 - mask[1:-1, 1:-1]
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return finish(name, src, box, tags, c, alpha)


def finish(name, src, box, tags, c, alpha):
    h, w = c.shape[:2]
    n, lab, st, _ = cv2.connectedComponentsWithStats(alpha, 8)  # drop specks left by erasing
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] < 160:
            alpha[lab == i] = 0
    rgba = np.dstack([c, alpha])
    png = SD / 'src' / f'{name}.png'
    cv2.imwrite(str(png), rgba)
    out = SD / f'{name}.svg'
    vtracer.Config(**CFG).convert_file(str(png), str(out))
    return {'svg': f'design/stickers/{name}.svg', 'w': w, 'h': h, 'from': src, 'box': box, 'tags': tags}


def main(cmd, path):
    crops = json.load(open(path))
    catf = SD / 'catalog.json'
    cat = json.load(open(catf)) if catf.exists() else {}
    for name, spec in crops.items():
        src, box, tags = spec[:3]
        cat[name] = cut_one(name, src, box, tags, mode=spec[3] if len(spec) > 3 else 'grab', erase=spec[4] if len(spec) > 4 else ())
        print(name, cat[name]['w'], 'x', cat[name]['h'])
    json.dump(cat, open(catf, 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:])

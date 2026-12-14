"""Turn an AI picture (PNG) into a real SVG with vtracer (MIT, pip install vtracer).

Usage: python3 tools/vectorize.py design/svg/ai/<name>.png [clean|detail]
  clean  (default) ~150-300 paths, crisp, but can drop faint details (it lost the
         dashed soft-spot marker on the ubun-ubun cover). Re-check the safety detail.
  detail ~900-1200 paths, keeps soft marks, rougher edges.
Writes design/svg/vec/<name>.svg plus a PNG preview next to it. Free, under 2 s, no GPU.
"""
import sys
from pathlib import Path
import vtracer
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
PRESETS = {
    'clean': dict(filter_speckle=6, color_precision=6, layer_difference=20, mode='spline',
                  corner_threshold=60, length_threshold=4, splice_threshold=45, path_precision=2),
}


def main(src, preset='clean'):
    src = Path(src)
    out = ROOT / 'design/svg/vec' / f'{src.stem}.svg'
    out.parent.mkdir(parents=True, exist_ok=True)
    cfg = vtracer.Config.poster() if preset == 'detail' else vtracer.Config(**PRESETS[preset])
    cfg.convert_file(str(src), str(out))
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix('.preview.png')), output_width=1376)
    print(out, out.read_text().count('<path'), 'paths')


if __name__ == '__main__':
    main(*sys.argv[1:])

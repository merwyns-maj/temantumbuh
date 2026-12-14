"""Feed preview: see a cover the way TikTok shows it, before it goes out.

Two views, one PNG each:

1. grid  - the profile grid (3 columns, TikTok crops covers to 3:4),
           newest first, with the candidate cover marked NEW. Use it to
           catch "every cover looks the same" and weak thumb-stop.
2. phone - the cover inside a 9:16 For You frame with the zones TikTok's
           UI covers (top bar, right action rail, bottom caption/music).
           Anything important inside the red zones will be hidden.

Usage:
  python tools/feed_preview.py grid  out.png NEW.png  old1.png old2.png ... [--labels "a,b,c"]
  python tools/feed_preview.py phone out.png cover.png

Zones are approximations measured from TikTok photo-mode screenshots on a
1080x2400 phone (Dec 2026). Re-measure if the app layout changes.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = "fonts/Nunito-Bold.ttf"


def font(size):
    for f in (FONT, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def crop34(im):
    w, h = im.size
    th = int(w * 4 / 3)
    if th <= h:
        top = (h - th) // 2
        return im.crop((0, top, w, top + th))
    tw = int(h * 3 / 4)
    left = (w - tw) // 2
    return im.crop((left, 0, left + tw, h))


def grid(out, new, olds, labels=None):
    tile_w, tile_h, gap = 360, 480, 6
    items = [new] + olds
    cols = 3
    rows = (len(items) + cols - 1) // cols
    W = cols * tile_w + (cols - 1) * gap
    H = rows * tile_h + (rows - 1) * gap + 90
    canvas = Image.new("RGB", (W, H), "#ffffff")
    d = ImageDraw.Draw(canvas)
    d.text((16, 26), "@temantumbuhid  ·  profile grid preview", fill="#161823", font=font(30))
    for i, path in enumerate(items):
        im = crop34(Image.open(path).convert("RGB")).resize((tile_w, tile_h))
        x = (i % cols) * (tile_w + gap)
        y = 90 + (i // cols) * (tile_h + gap)
        canvas.paste(im, (x, y))
        lab = "NEW" if i == 0 else (labels[i - 1] if labels and i - 1 < len(labels) else "")
        if lab:
            d.rectangle((x, y + tile_h - 44, x + tile_w, y + tile_h), fill=(0, 0, 0))
            d.text((x + 12, y + tile_h - 40), ("▶ " if i else "") + lab,
                   fill="#ff3b5c" if i == 0 else "#ffffff", font=font(28))
        if i == 0:
            d.rectangle((x, y, x + tile_w - 1, y + tile_h - 1), outline="#ff3b5c", width=6)
    canvas.save(out)


def phone(out, cover):
    W, H = 1080, 2400
    canvas = Image.new("RGB", (W, H), "#000000")
    im = Image.open(cover).convert("RGB")
    s = W / im.width
    im = im.resize((W, int(im.height * s)))
    top = (H - im.height) // 2
    canvas.paste(im, (0, top))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    red = (255, 40, 60, 90)
    zones = [
        ("top bar", (0, 0, W, 260)),
        ("action rail", (W - 170, 1080, W, 2010)),
        ("caption + music", (0, 1930, W, H)),
    ]
    for name, box in zones:
        d.rectangle(box, fill=red, outline=(255, 40, 60, 255), width=4)
        d.text((box[0] + 16, box[1] + 12), name, fill=(255, 255, 255, 255), font=font(34))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), ov)
    d = ImageDraw.Draw(canvas)
    d.text((24, 300), f"slide area y={top}..{top + im.height}  (photo posts sit centred)",
           fill="#ffffff", font=font(30))
    canvas.convert("RGB").resize((540, 1200)).save(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    labels = None
    if "--labels" in args:
        i = args.index("--labels")
        labels = args[i + 1].split(",")
        args = args[:i] + args[i + 2:]
    mode, out, *paths = args
    if mode == "grid":
        grid(out, paths[0], paths[1:], labels)
    elif mode == "phone":
        phone(out, paths[0])
    else:
        sys.exit(__doc__)

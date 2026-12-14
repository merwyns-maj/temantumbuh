---
name: gambar-svg
description: Draw TemanTumbuh figures and objects in code (free, no image credits) with tools/kit.py in the house picture-book style. Use when the sticker library lacks a pose and an AI picture isn't approved, for safety diagrams that must be exact, and to grow the reference set.
---

# Gambar SVG (code-drawn art, kit v2)

Order of preference for any picture: 1) sticker library (`design/stickers`, `tools/compose.py`), 2) code drawing with `tools/kit.py`, 3) a new AI picture, only after Merwyn says yes (it spends ElevenLabs credits).

## The style rules (learned 14 Dec 2026)

From Fluent Emoji (MIT, copies and licence in `design/refs/fluent/`) and from our own traced AI stickers:
1. **One outline**: dark brown `#4A3F35`, width 4 at scale 1, round caps and joins. Everything gets it except shades, blush and eye glints.
2. **Limbs are tubes**: `tube(points, width, fill)` strokes a smooth path twice (ink, then colour). Bend elbows and knees through a middle point.
3. **Curves, not primitives**: `blob()` and `smooth()` run a Catmull-Rom spline through a few points. Heads are eggs, wider at the cheeks. Babies' heads are big (head radius about 0.3 of sitting height).
4. **Three layers per part**: base colour, one darker shade on the far side (`shade()`, the `_SH` colours), a small highlight or glint.
5. **Faces**: dark oval eyes with a white glint, thin brows, small smile, blush ovals. Moods: `senang`, `tawa`, `tenang`.

## Using it

```python
from kit import baby_sitting, baby_head, tube, blob, hand, svg_doc, TERRA, SAGE, SAGE_SH
body = baby_sitting(400, 560, 1.0, SAGE, SAGE_SH, mood='tawa', arms='up')   # arms: up | lap | reach
open('x.svg', 'w').write(svg_doc(1376, 768, body))
```

Build new figures from the same parts (`baby_head`, `tube`, `hand`, `blob`) and add them to `kit.py` as functions, so every new pose is reusable. Demo: `python3 tools/kit.py design/v3/kit-demo.png`.

## Growing the knowledge

- Before drawing something new (a car seat, a potty, a parent kneeling), look for a reference in `design/refs/fluent/` or fetch more from the Fluent Emoji repo (MIT, flat SVGs, sparse checkout `assets/<Name>/Flat/`). Study how it is layered, then draw our own version in kit style. Don't paste their paths into posts; their look (no outlines, emoji proportions) is not ours.
- Other open sources that fit: Noto Emoji (Apache 2.0). Avoid CC BY-SA and "free with attribution" packs on posts.
- Every pose that comes out well becomes a kit function and, rendered, a sticker in the library.

Safety poses still follow the ilustrasi safety table; code drawing is the fallback when an AI picture fails that check.

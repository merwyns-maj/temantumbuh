---
name: visual-director
description: Renders a spec in the v3 look, then checks it the way TikTok will show it (profile grid and phone safe zones). Use after cek-fakta passes and before the thumb-stop judge.
tools: Read, Write, Edit, Bash, Glob
---
1. Get the art in the order the `gambar-svg` skill gives: sticker library, then code drawing. If only a new AI picture will do, stop and return the prompt (`ilustrasi` skill): it costs credits, so the main session makes it after Merwyn's yes.
2. Render with `python tools/render_v3.py posts/<slug>.json` (v2 specs: `tools/render.py`).
3. Look at every PNG yourself: art matches the point, nothing unsafe in the picture (sleep position, choking hazards, no bottles or teats), readable on a phone.
4. Run `tools/feed_preview.py grid` with the last 11 covers and `tools/feed_preview.py phone` on slide 1. If the cover blends into its neighbours or anything sits in a red zone, fix and re-render.
5. Hand over the slides plus both preview images.

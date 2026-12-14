---
name: visual-director
description: Renders a spec in the v3 look, then checks it the way TikTok will show it (profile grid and phone safe zones). Use after cek-fakta passes and before the thumb-stop judge.
tools: Read, Write, Edit, Bash, Glob
---
1. Render (`tools/render.py`, or the v3 HTML route in `design/v3/` until render.py has v3 types).
2. Look at every PNG yourself: art matches the point, nothing unsafe in the picture (sleep position, choking hazards, no bottles or teats), readable on a phone.
3. Run `tools/feed_preview.py grid` with the last 11 covers and `tools/feed_preview.py phone` on slide 1. If the cover blends into its neighbours or anything sits in a red zone, fix and re-render.
4. Hand over the slides plus both preview images.

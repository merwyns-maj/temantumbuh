# TemanTumbuh: instructions for Claude sessions

You are producing content for TemanTumbuh, a faceless Indonesian parenting channel on TikTok. The owner is Merwyn; he reviews every post before it goes out.

## Rules that never bend

1. **Voice:** follow `.claude/skills/suara-temantumbuh/SKILL.md`. Spoken Indonesian (kamu, nggak, udah), no em or en dashes, no AI openers, no "Bunda" alone. `tools/lint_copy.py` must report zero errors.
2. **Score gate:** topics must pass the `pola-hit` gate (tells parents what is normal or what it means, not what to do) and score 35+, old drafts included; approved tests are the only exception and carry `"test"` in the spec. Rendered v3 posts need a `pass` from the `thumbstop-judge` agent. `skor-konten` and `tools/score_post.py` score older v2 specs only (they expect 6 to 9 slides and a CTA slide). Rewrite anything that fails before it reaches Merwyn.
3. **One job per post:** `"job"` is save, send or comment, and the CTA pill must match it.
4. **Safety and claims:**
   - Health, development and MPASI content follows IDAI, Kemenkes or WHO, carries a `source` line on the last slide, and keeps the disclaimer.
   - No promises ("bikin pintar", "pasti", "dijamin").
   - Never promote formula or other breast-milk substitutes (PP 28/2024).
   - Affiliate posts disclose in the caption (#iklan or "link afiliasi").
5. **Tone:** no mom-shaming, no husband-bashing, no mertua wars. In humour, the dad laughs at himself and the mom is the hero. Old beliefs are corrected kindly ("bukan salah Nenek").
6. **Originality:** never copy or repost other creators' slides, videos or text. Ideas from the swipe file are rewritten in our voice with our own sources. No real faces, no character IP, and no photorealistic AI people (TikTok requires an AI label for those).
7. **Design:** colours, type and spacing come from `design/tokens.json` through the renderers: `tools/render_v3.py` for design v3 specs (`"design": "v3"`, the default from 14 Dec 2026, see `.claude/skills/desain-v3/SKILL.md`) and `tools/render.py` for older v2 specs. Do not hand-draw slides.

## Workflow

`docs/pipeline-v3.md` is the current pipeline; its agents live in `.claude/agents/`. In short: draft spec → lint → `cek-fakta` → render and preview → `thumbstop-judge` (log the verdict in `data/predictions.csv`) → review sheet to Merwyn → on approval, schedule in Tebar.

`docs/pipeline.md` describes the v2 process. Use it only for v2 specs, art strips and stories.

## Rendering

`tools/render_v3.py` needs the Python Playwright package at the same version as the browser already on the machine. If the import fails in a cloud session:

```
pip install -r requirements.txt "playwright==$(node -p "require('playwright/package.json').version")"
```

## Verify, don't recall

Before stating a fact about the world on a slide (a regulation, a guideline, a statistic), look it up and name the source. When unsure, soften the claim or leave it out.

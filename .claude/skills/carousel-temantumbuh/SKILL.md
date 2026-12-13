---
name: carousel-temantumbuh
description: Plan and write a TemanTumbuh TikTok carousel spec (posts/<slug>.json) from a topic: hook, slide-by-slide structure, art notes, CTA, caption and first comment, ready for lint, render and score. Use before writing any new carousel.
---
# Carousel TemanTumbuh

Pairs with `suara-temantumbuh` (voice), `skor-konten` (score) and `tools/render.py` (the only way slides get drawn). Outside carousel skills were read for patterns only (swipe structure, per-slide design notes); nothing was copied.

## 1. Decide before writing
- **Job:** save, send or comment. One. It decides the CTA pill and the last slide.
- **Who it's for:** age band (`usia`, e.g. "0-12 BULAN") and the moment they scroll (9 pm, baby finally asleep).
- **The one surprise:** the thing they didn't expect. If you can't name it in one line, pick another angle.
- **Source:** guideline first (see `research-papers` in the AI office): WHO, IDAI, Kemenkes, AAP. No source, no health claim.

## 2. Structure (5 to 9 slides; 6 to 9 scores higher)
| # | Slide | Type | What it does |
|---|---|---|---|
| 1 | Hook | `hook` | 2-4 lines, each ≤15 characters, one accent line. A flat statement with concrete words: reassurance, a new rule, a kind myth-bust, or named objects. Never a topic label or a bare question. `sub` = one line that promises the payoff. |
| 2 | The rule | `cheatsheet` | The answer up front: per-age table or 3-4 rows. Save posts live or die here. |
| 3-6 | How | `point` or `cheatsheet` | One idea per slide. Activities, objects and methods get an art strip (`art`) showing how; numbers, times and named everyday things on at least half of them. |
| 7 | Watch out / when to see a doctor | `cheatsheet` | Safety limits and red flags. Calm, not scary. |
| last | CTA | `cta` | Headline that matches the job, `pill` (SIMPAN… / KIRIM KE… / a question), `sub2` naming who to send it to, `source`, `disclaimer: true`. |

**Kata riset slide (test from 13 Dec, see `experiment-design`):** one `cheatsheet` slide, kicker "KATA RISET", with 2-3 numbers from a guideline or systematic review, each turned into everyday terms ("hampir 1 dari 5 bayi", not "22,1%"), plus one line on what it means for the parent. Rules: only numbers from sources read with `research-papers` (at least the abstract); say "studi nemuin" for associations, never "bikin" or "menyebabkan"; name the source and year on the slide; one study is never the whole story, so prefer reviews.

**Swipe pull:** every slide ends with a reason to see the next one (a number still to come, "yang sering kelewat:", a question the next slide answers). The hook's `sub` sets that up.

## 3. Art notes
For each `point` slide, write one line in the spec under `art_note`: what the strip shows, step by step, in our flat illustration style (no real faces, no character IP, no photoreal people). New art goes to the illustration step; reuse existing art keys when one fits.

## 4. Caption, title, first comment
- `tiktok_title`: the hook plus the payoff, searchable words first ("Tummy time berapa menit? …").
- `caption`: 2 short paragraphs saying the rule and the how, then the question, then `Sumber: …`, then 3-5 hashtags including the series tag.
- `first_comment`: the same question with 👇, easy to answer in one word or number.
- Affiliate: disclose (#iklan or "link afiliasi"); affiliate posts must be videos to get the yellow basket.

## 5. Before it goes to Merwyn
1. `python tools/lint_copy.py posts/<slug>.json` → 0 errors.
2. `python tools/render.py posts/<slug>.json out/<slug>` → fix copy on any overflow; look at the contact sheet.
3. Judged half into `data/judged.json`, then `python tools/score_post.py posts/<slug>.json`. Under 70: rewrite the lowest criterion (usually the hook).
4. `sources` in the spec hold the full records; the slide says the body and year in plain words.
5. Status `draf, menunggu review Merwyn` and the target `slot`. Nothing is scheduled without his ok.

## Never
Formula, bottles or teats (PP 28/2024). Promises ("pasti", "bikin pintar"). Mom-shaming, husband-bashing, mertua wars. Copying other creators' slides or text.

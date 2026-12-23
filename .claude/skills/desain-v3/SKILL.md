---
name: desain-v3
description: "Design rules for TemanTumbuh carousels from Dec 2026 (v3): covers that stop the scroll, a visual answer on slide 2 instead of a text table, and a last slide that gives a reason to follow. Use when specifying, rendering or reviewing any carousel."
---

# Desain v3

Read with `design/tokens.json` (colours stay) and the prototype in `design/v3/` (`compare-18bln.png`, `proto.html`).

## Why v3

`design/v3/grid-14dec.png` shows the last 12 covers on the profile grid: same cream ground, same logo row, same chips, same layout. In the feed TikTok also avoids showing similar items back to back, and a viewer who has seen our look once scrolls past it. Swipe-through is the other leak: the Gelar dokter post lost about 70% of viewers between slide 1 and 2, and our body slides are mostly text tables, which Merwyn rightly calls "AI slop".

## What the new look did (checked 23 Dec 2026)

The first 11 v3 carousels got a median of 242 views and no hit. The 13 carousels before them (1 to 14 Dec) got 567 with two hits, partly while Promote was running. People who saw v3 posts stayed about as long as before (10 s against 9 s) and finished about as often (20% against 22%), so there is no sign that the look keeps people longer. Seven of the 11 were advice topics, so this doesn't prove the look is worse either.

In a blind test, picture scores (stop, universal, swipe) had no useful link with views (rank correlation 0.06), and the v3 covers scored above the old ones. **So design is for being readable and clear. Reach comes from the topic.** Don't spend a second round on a cover's look to chase views: fix what is unclear, then move on.

## Cover (slide 1)

- **One message, readable in a second.** By default the reassuring answer ("Nggak merangkak? Bisa normal.") in 2 to 3 short lines, with the age or number very big when it is the point. See "Cover line" in `pola-hit`.
- **Never a number that needs explaining.** "+11 cm" and "-2 sampai +1 SD" mean nothing until slide 2. Use the child's age, or the amount a parent already measures.
- **No logo row, no series pill, no kicker chips on the cover.** Brand goes in one small line in the bottom-left; the series number (#PatokanUmur 07) in the bottom-right.
- **Rotate the ground colour by series** so the grid alternates: Malam (night) for tumbuh kembang, sun/yellow for MPASI, blush for ASI and the mother, krem only for safety. Never 3 krem covers in a row.
- **The illustration shows the answer or the moment**, large (at least 35% of the slide), and Tunas or the child reacts to the question.
- **No "geser" and no page dots.** TikTok shows its own dots.
- Keep everything inside the safe area: check with `python tools/feed_preview.py phone`.

## Slide 2: the visual answer

The answer is drawn, not listed. Pick one device:

| Device | Use for | Example |
|---|---|---|
| Age ruler | ranges and milestones by age | kata per usia, duduk/merangkak/jalan |
| Scale or gauge | amounts | ASIP ml, porsi MPASI, jam tidur |
| Stage strip | a sequence | urutan gigi, tekstur MPASI |
| Normal vs cek dokter split | red flags | kapan ke dokter |
| Decoder card | labels and codes | gelar dokter, kode KIA |

Tables are allowed only as the screenshot slide at the end of a depth post, never as slide 2. The one exception is a sheet post (below).

### Sheet post (Test J, see `pola-hit`)

A daily routine for one age is a page parents zoom into and save, so it may be dense.
- The sheet is slide 1 or slide 2, one page, with the age as the biggest text and one drawing per block.
- 6 or 7 blocks (parts of the day), at most 2 short lines each. Every line readable on a phone at full size. A plain text table does not count.
- Reading order is obvious: time, drawing, what happens. No paragraphs.
- Then one "kapan cek" or safety slide, and the normal closing card with source and disclaimer.

### Give them something to look for

Views on our carousels rise with time on the post (`pola-hit`, section 1). On slide 2, the parent should be able to find their own child: age marks, amounts by age, or a normal vs cek dokter split. If slide 2 can be read in two seconds, add the comparison, not more text.

## Length

4 slides: cover, visual answer, the "kapan cek" or the one thing to do, closing card. Completion falls as slides are added (7 slides: about 5% reach the end on the Gelar post).

## Closing card (last slide)

Not the same mascot card every time. It does three things:
1. The follow reason: "Besok #PatokanUmur 08: [next question]".
2. A comment prompt that asks the child's age ("Anakmu sekarang umur berapa?"). The Duduk post's question got 137 comments.
3. Source and disclaimer (house rule, unchanged).

## Review step

Before sending to Merwyn, run:
```
python tools/feed_preview.py grid out/grid-<slug>.png out/<slug>/slide-1.png <last 11 covers...>
python tools/feed_preview.py phone out/phone-<slug>.png out/<slug>/slide-1.png
```
and put both images on the review sheet. If the new cover looks like its neighbours on the grid, redo it.

## Rendering

`python tools/render_v3.py posts/<slug>.json` draws v3 specs (`"design": "v3"`). Slide types:

| Type | Draws |
|---|---|
| `cover_v3` | the cover |
| `ruler` | age ruler |
| `bars` | amounts by age (scale) |
| `steps` | numbered stage strip, up to 4 |
| `split` | normal vs cek dokter |
| `cards` | decoder cards |
| `art` | one large picture with labels |
| `close_v3` | the closing card |

The docstring and the function for each type in `tools/render_v3.py` show its fields. If none fits, add a type there rather than building a slide by hand.

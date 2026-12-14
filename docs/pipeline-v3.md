# Pipeline v3 (proposed 14 Dec 2026, for Merwyn's review)

Replaces the daily run in `docs/pipeline.md` once Merwyn approves. Publishing, Tebar and the human gate are unchanged.

## Why change

- Hits drive the account (top 5 posts = 82% of views in 60 days), and every hit was a lookup question with a number or age range. The old score (skor-konten) never told a hit from a flop, so topic choice now comes first and is scored on the hit pattern (`pola-hit`).
- The covers all look alike on the grid and slide 2 is usually a text table (`desain-v3`).
- Videos lose viewers at 0:01 (`video-pendek`).
- Tebar can't see traffic source, search queries or retention; TikTok Studio can (`baca-studio`).

## Flow

```
Sun   topic-scout ──► backlog/topics-YYYY-WW.md (10 ranked topics, pola-hit 35+)
          │
          ▼  Merwyn picks / vetoes in one batch (5 min)
Daily writer ─► cek-fakta ─► visual-director ─► thumbstop-judge ─► review sheet ─► Merwyn ─► Tebar
                                   (grid + phone preview)        (<15/25: rewrite cover)
Nightly studio-analyst (mini PC, 18:00-23:00, read only) ─► data/studio/posts.csv + Discuss line in Arachelle's brief
20:30   community ─► reply drafts ─► Merwyn ─► reply-video picks ─► video-producer (weekends)
Weekly  affiliate-matcher ─► products on winning topics only, earnings log
```

## Cadence

- 1 new carousel a day, 19:00 Mon to Fri; the week's strongest topic on Tuesday.
- 12:00: re-cuts only with a new angle and 6+ weeks after the original; otherwise leave empty.
- Weekends: 1 to 2 comment-reply videos, tests.
- 1 post in 5 carries the yellow basket, always on a lookup topic.

## Parked

- Instagram Reels and Threads (IG 11 followers after 18 posts, Threads 0): stop the extra IG render and posting work; cross-post only if it costs nothing, revisit at 5K TikTok followers.
- Dad series, play ideas, parenting-skill posts on TikTok (median 200 to 350 views). Play ideas move to the worksheet/Kitab product.

## Tests (one at a time, rule from the growth plan: 2x with 3+ posts a side)

- **Test G (2 weeks): v3 cover + visual slide 2 vs v2**, same topic family (#PatokanUmur), alternating days. Metric: views at 48 h and swipe to slide 2 (Studio).
- **Test H (after G): 15 s comment-reply video vs no video** on weekends. Metric: follows per 1K views, promoted traffic excluded.

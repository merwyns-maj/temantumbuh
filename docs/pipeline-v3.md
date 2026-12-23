# Pipeline v3 (approved 14 Dec 2026)

Replaces the daily run in `docs/pipeline.md`. Merwyn still approves every post, and posts are scheduled in Tebar.

## Why change

- Hits drive the account (top 5 posts = 82% of views in 60 days), and every hit was a lookup question with a number or age range. The old score (skor-konten) never told a hit from a flop, so topic choice now comes first and is scored on the hit pattern (`pola-hit`).
- The covers all look alike on the grid and slide 2 is usually a text table (`desain-v3`).
- Videos lose viewers at 0:01 (`video-pendek`).
- Tebar can't see traffic source, search queries or retention; TikTok Studio can (`baca-studio`).

## Flow

```
Sun   topic-scout ──► backlog/topics-YYYY-WW.md (10 ranked topics, pola-hit gate and 35+)
          │
          ▼  Merwyn picks / vetoes in one batch (5 min)
Daily writer ─► cek-fakta ─► visual-director ─► thumbstop-judge ─► review sheet ─► Merwyn ─► Tebar
                                   (grid + phone preview)        (fix: smallest change, once)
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

## Topic mix (from 23 Dec 2026)

At least 5 of the week's carousels pass the `pola-hit` gate and score 35+. At most 1 or 2 advice posts a week, each with a reason in `"test"`. Old drafts go through the gate before they are put into v3.

## Tests (one at a time, rule from the growth plan: 2x with 3+ posts a side)

- **Test G, closed 23 Dec 2026, no visible lift:** 11 v3 carousels, median 242 views, 0 hits. Not a clean read, because 7 of the 11 were advice topics and the posts before them ran beside Promote. v3 stays for readability. Original plan: **v3 cover + visual slide 2 vs v2**, same topic family (#PatokanUmur), alternating days. Metric: views at 48 h and swipe to slide 2 (Studio).
- **Test H (after G): 15 s comment-reply video vs no video** on weekends. Metric: follows per 1K views, promoted traffic excluded.
- **Test K (January): answer-first covers vs question covers.** The 24 Dec to 1 Jan posts are nearly all questions; January covers put the reassuring answer first. Metric: median views at 7 days and posts over 5K, passing topics only.

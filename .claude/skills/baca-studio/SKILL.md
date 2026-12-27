---
name: baca-studio
description: Read TikTok Studio analytics for @temantumbuhid in the built-in browser on the home mini PC (evenings 18:00 to 23:00) and log what Tebar can't see. Use for the nightly metrics run, the weekly review, and whenever a post needs a diagnosis.
---

# Baca Studio

Tebar gives views, likes, saves, shares, follows and completion. TikTok Studio adds the parts that explain why: traffic source, search queries, retention, new vs returning viewers, and the demographics.

## Rules

- Read only. Never change settings, never post, never reply from the browser.
- Use the built-in browser on the mini PC, where Merwyn is signed in. The PC is on 18:00 to 23:00 WIB; schedule runs inside that window.
- Keep it light: one pass a night, the posts of the last 7 days plus the account pages.

## Pages

- Account: `https://www.tiktok.com/tiktokstudio/analytics` (tabs Overview, Content, Viewers, Followers)
- Post: `https://www.tiktok.com/tiktokstudio/analytics/<video_id>` and `/viewers`
- The video id is the number at the end of the TikTok URL (Tebar `get_post_performance` lists it).

Read with `get_page_text`, not screenshots.

## What to log (one row per post per night, `data/studio/posts.csv`)

`date, video_id, slug, views, avg_watch_s, full_watch_pct, new_followers, fyp_pct, search_pct, profile_pct, other_pct, top_query, top_query_pct, drop_at_s, new_viewers_pct, female_pct, age_25_34_pct`

## Reading it

- **other_pct above about 10%** usually means Promote traffic. Mark the row `promoted` and leave it out of follows-per-1k comparisons.
- **drop_at_s = 0:01 on a video**: weak opening frame (see `video-pendek`).
- **avg_watch_s on carousels** is the first number to read. Under 8 s: the cover or slide 2 gave nothing to stay for. 16 s or more: study it, because 5 of our 8 posts over 5K views are there (22 Dec 2026).
- **High views, low saves**: cold audience; the topic was broad but the answer wasn't worth keeping.
- **Search queries** are topic ideas in the parents' own words. Copy any query above 2% into `backlog/search-queries.md`.
- Account Followers tab: watch the "Others" location share (21.9% on 14 Dec). If it keeps rising, ask Merwyn whether Promote ran with an automatic audience.

## Baseline, 14 Dec 2026

- Account, last 7 days: For You 94.6%, profile 3.1%, search 2%, following 0.3%.
- Followers: 70% female, 66% aged 25 to 34, 76% Indonesia.
- Duduk/merangkak/jalan (107K): For You 96.5%, average watch 21 s, 23.5% saw every slide, 429 new followers, 100% non-followers, 77% new viewers. Top search: "bayi harus merangkak sampai umur berapa" (5.8%).
- Pasta gigi video (80 views): average watch 4.7 s, most viewers gone at 0:01, video 37 s long.
- Alergi video (2.2K): 20.4% "Other" traffic (Promote), 1.7% full watch, gone at 0:01.

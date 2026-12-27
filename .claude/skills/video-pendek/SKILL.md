---
name: video-pendek
description: Make TemanTumbuh short videos that people keep watching past second one, with ElevenLabs voice and sound, Remotion or lemo-opuscar for picture. Use for comment-reply videos, affiliate demos and any TikTok or Reels video.
---

# Video pendek

## What went wrong so far (TikTok Studio, 14 Dec 2026)

All 5 voiced videos (ASIP ml, alergi, urutan gigi, main di lantai, pasta gigi) lost most viewers **at 0:01**. They were 37 to 43 seconds long, opened on a still prop with a slow text line, and the voice started after the text. Median views 223; the two affiliate videos got 80 and 85. Follows on the alergi video were mostly from Promote (20% "Other" traffic), so they don't prove video converts.

**Characters match the covers (from 15 Dec 2026).** Draw people in the kit v2 style (`tools/kit.py`, gambar-svg): one dark-brown outline, egg heads, far-side shade, glinting eyes, blush; or animate traced stickers from `design/stickers/`. Never the old round-head faces. v01 (`motion/src/LihatJelas.tsx`) is the reference.

## Rules

1. **Answer in the first frame.** The number or the verdict is on screen at 0.0 s and the voice says it in the first second ("Delapan belas bulan? Normalnya tiga kata.").
2. **12 to 20 seconds** by default. One question, one answer, one "kapan cek". Longer only in Test I below.
3. **Something moves in the first 0.5 s**: a hand, the character turning, the number counting up. No static opening.
4. **Voice from 0.0 s.** ElevenLabs Melati (the voice Merwyn liked, v4 with emotion tags), warm and a bit amused, like a friend who's been there. Use `[excited]`, `[whispers]`, `[laughs softly]` sparingly.
5. **Sound only on story actions, kept quiet** (a focus shimmer, a stamp pop, a sparkle) from ElevenLabs Sound Effects, at 0.3 to 0.4 volume. **No whoosh or swoosh on scene changes**: Merwyn found transition sounds annoying (14 Dec 2026). Music bed low so the voice wins. Loudness -14 LUFS overall (ffmpeg loudnorm).
6. **No progress bar of our own.** TikTok shows its own; ours only takes space at the top (dropped 14 Dec 2026).
7. **Captions** burned in, large, centre-upper third, never in the bottom 25% (caption zone) or the right 170 px (action rail).
8. **Look distinct from the carousels.** Use one lemo-opuscar style as the video look (candidates: `crayon-book`, `marker-paper`, `sketchnote`, `paper-popup`), adapted once to the brand palette and kept. Follow lemo-opuscar `DIRECTOR.md`: hook in 3 s, one native move, sound is half the film.

## What top parenting videos do (22 Dec 2026)

From 8 Bicarasikecil videos with 59K to 2.6M views, all 43 to 111 s long:
- **The first line is a parent's question plus the worry behind it**, in their words: "is swallowing it dangerous?", "is the back strong enough yet?" The answer follows at once.
- **A count is promised early** ("5 fakta"), so there is a reason to stay.
- **A real doctor's face** is on the covers, talking to the camera. The tracks named on the posts are mostly well-known love songs (titles read, not listened to). We are faceless, so don't expect the same result, and never write or voice a script as if we were a doctor.

Socialinsider's study of 8 million brand videos (Jan to Jun 2026) also found higher median views above 60 s (7,200 or more) than at 15 to 30 s (1,000). It is a correlation on brand accounts.

### Test I: longer question videos (proposed 22 Dec 2026)

- 3 videos of 40 to 60 s on topics that already won as carousels: worry question at 0.0 s, short answer by 3 s, then 3 to 5 numbered facts, each with a new picture.
- Music: only our own track or TikTok's commercial library.
- **Pass:** at least 2 of 3 reach the median carousel views at 7 days, with an average watch of 12 s or more. If not, stop making voiced videos except comment replies.

## Formats

| Format | When | Length |
|---|---|---|
| **Balas komentar** (reply-with-video to a real comment) | 2 to 3 a week, weekends | 12 to 18 s |
| **Patokan 15 detik** (video twin of a carousel hit, new angle) | after a carousel passes 5K views | 15 to 20 s |
| **Demo produk** (affiliate) | only on a topic that already won as a carousel | 15 to 20 s |

## Cover

Render a cover still (e.g. `LihatJelasCover`): the question as a headline at y 260 to 520 and the answer number visible, so it survives the 3:4 grid crop (y 240 to 1680). Check with `tools/feed_preview.py grid`. On the business account, upload it as `cover_media_id`.

## Checks before sending to Merwyn

- Frame at 0.0 s and 1.0 s contain the number or verdict (export stills with `npx remotion still --frame=0` and `--frame=30`).
- Length 20 s or less (Test I videos: 40 to 60 s).
- `python tools/feed_preview.py phone` on the 1.0 s still: nothing important in red zones.
- Voice transcript (ElevenLabs speech-to-text) matches the approved script word for word.
- AI label: needed only for realistic AI people. Our flat illustrations don't need it; keep using it on posts where Merwyn decided so.

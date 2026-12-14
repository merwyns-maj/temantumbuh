---
name: video-pendek
description: Make TemanTumbuh short videos that people keep watching past second one, with ElevenLabs voice and sound, Remotion or lemo-opuscar for picture. Use for comment-reply videos, affiliate demos and any TikTok or Reels video.
---

# Video pendek

## What went wrong so far (TikTok Studio, 14 Dec 2026)

All 5 voiced videos (ASIP ml, alergi, urutan gigi, main di lantai, pasta gigi) lost most viewers **at 0:01**. They were 37 to 43 seconds long, opened on a still prop with a slow text line, and the voice started after the text. Median views 223; the two affiliate videos got 80 and 85. Follows on the alergi video were mostly from Promote (20% "Other" traffic), so they don't prove video converts.

## Rules

1. **Answer in the first frame.** The number or the verdict is on screen at 0.0 s and the voice says it in the first second ("Delapan belas bulan? Normalnya tiga kata.").
2. **12 to 20 seconds.** One question, one answer, one "kapan cek". Anything longer is a carousel.
3. **Something moves in the first 0.5 s**: a hand, the character turning, the number counting up. No static opening.
4. **Voice from 0.0 s.** ElevenLabs Melati (the voice Merwyn liked, v4 with emotion tags), warm and a bit amused, like a friend who's been there. Use `[excited]`, `[whispers]`, `[laughs softly]` sparingly.
5. **Every action has a sound** (pop, swoosh, page turn, tick) from ElevenLabs Sound Effects; music bed under -18 LUFS so the voice wins. Loudness -14 LUFS overall.
6. **Captions** burned in, large, centre-upper third, never in the bottom 25% (caption zone) or the right 170 px (action rail).
7. **Look distinct from the carousels.** Use one lemo-opuscar style as the video look (candidates: `crayon-book`, `marker-paper`, `sketchnote`, `paper-popup`), adapted once to the brand palette and kept. Follow lemo-opuscar `DIRECTOR.md`: hook in 3 s, one native move, sound is half the film.

## Formats

| Format | When | Length |
|---|---|---|
| **Balas komentar** (reply-with-video to a real comment) | 2 to 3 a week, weekends | 12 to 18 s |
| **Patokan 15 detik** (video twin of a carousel hit, new angle) | after a carousel passes 5K views | 15 to 20 s |
| **Demo produk** (affiliate) | only on a topic that already won as a carousel | 15 to 20 s |

## Checks before sending to Merwyn

- Frame at 0.0 s and 1.0 s contain the number or verdict (export stills with `npx remotion still --frame=0` and `--frame=30`).
- Length 20 s or less.
- `python tools/feed_preview.py phone` on the 1.0 s still: nothing important in red zones.
- Voice transcript (ElevenLabs speech-to-text) matches the approved script word for word.
- AI label: needed only for realistic AI people. Our flat illustrations don't need it; keep using it on posts where Merwyn decided so.

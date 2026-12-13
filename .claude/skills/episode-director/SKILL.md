---
name: episode-director
description: Turn a TemanTumbuh Series script into a shot plan and pacing check for the pop-up book look (lemo-opuscar engine): scenes, camera, page turns, pop-ups, Short cut. Use after the script is approved and before rendering.
---
# Episode director

Series look and rules: video/README.md and the series template. Reference build: video/tunas-e01/.

## Shot plan, per scene
- Spread (which pages), what pops up and on which line, camera (top-down, 3/4, track), duration, the line(s) on it.
- Opening: closed book flat from straight above about 3 s, tilt to 3/4 only as the first page pops. Closing: pull back, tilt top-down, book closes flat, next-episode card, about 9 s.
- Every pop-up lands on a spoken word or a beat, never in silence. Unpopped pieces lie folded flat on the page (never hidden).
- Journeys: track the vehicle, scenery pops up ahead and folds behind, a reaction line from Tunas.
- The moment: hold the frame, 2 s of silence, no music, then the "Sakit sebentar" or "Aha" sting.
- Ingat ya! spread: Tunas, Mama, Papa face camera; a memory card pops with a chime as each speaks.

## Pacing check (fail = fix before render)
- No gap over about 2 s without a line, sound beat or visible movement (except the moment).
- Every scene of 15 s or more has at least one line.
- Total 3 to 5 min. A page turn every 20 to 40 s.
- Adults same height. Cast looks match the template (Mama no hijab, sage dress, flower clip; Papa yellow shirt).

## Short (9:16, about 50 s)
- The setup line, the moment, one recap line, end card "cerita lengkap di YouTube".
- Keep faces and text inside the centre 80% (TikTok and Shorts buttons cover the edges).

## Output
video/tunas-eXX/shots.md, then build with lemo-opuscar (or the repo's main.js pipeline). Check stills at 3 points (-ss before -i) before one full encode.

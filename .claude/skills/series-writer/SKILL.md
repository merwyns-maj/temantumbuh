---
name: series-writer
description: Write a TemanTumbuh Series episode script (script.json) for ages 2 to 5 as a narrator-led read-aloud: story beats, lines, recap. Use for any new episode or script rewrite.
---
# Series writer

Inputs: the episode brief (video/briefs/), the series template (video/README.md, tunas-e01/script.json as the format).

## Shape
- Narrator-led hybrid: about 70% Narator, 30% character lines. Narator reads the book and voices small parts (friend, cat, wind). Tunas, Mama, Papa: one sentence per line, rarely two. Tunas has the fewest lines.
- One-reader episodes (flag `"one_reader": true`): every line is spoken by Narator; character lines carry `"as": "Tunas"` so the voice director changes timbre.
- Arc, always: Setup, Feeling (named and allowed), Support (Mama and Papa), The moment (2 s silence before it), Why it helps (one reason), Ending (warmth, pride), Ingat ya! recap (about 20 s: Tunas, Mama, Papa, one lesson each).
- Length 3 to 5 min. A page turn every 20 to 40 s. Never more than about 2 s without a line, sound or movement (except the one silence).

## Words
- Spoken Indonesian a 3-year-old follows: short sentences (under 10 words for characters, under 15 for Narator), concrete nouns, present tense.
- Repeat the key phrase 3 times across the episode (it becomes the recap line). Use sound words (cring, tik tik, hap!) and counting.
- Ask the child one question per page sometimes ("Kamu pernah takut gelap?"), then leave a 1 s beat.
- No fear for fear's sake, no shaming ("anak nakal"), no threats ("nanti disuntik"), no bribes with sweets. Papa laughs at himself, never the butt. Mama and Papa equal.
- Health or science lines: one simple true reason, checked against IDAI, Kemenkes, WHO or AAP, the source named in the YouTube description (not on screen). No doses, no brand names, no medicine shown as a treat.

## Output
- video/tunas-eXX/script.json in the e01 format: lines with time, speaker, tone, text; music cues from the series set only; sound effects.
- video/tunas-eXX/short.md: the ~50 s vertical cut, one recap line, end card "cerita lengkap di YouTube".
- A note of total time, line count per speaker (check the 70/30 split) and any line you're unsure about.

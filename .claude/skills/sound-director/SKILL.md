---
name: sound-director
description: Plan and check music and sound effects for TemanTumbuh Series episodes and Shorts: spotting sheet, cue choice, character motifs, sound effects synced to picture, silence, mix levels, ElevenLabs music and SFX prompts. Use after the script is approved, before audio is generated. For TikTok background tracks use musik-anak instead.
---
# Sound director

Principle: sound is part of the teaching, not decoration. Every cue and effect helps a 2 to 5 year old follow the story, feel the moment, or remember the lesson. Busy, loud, constant sound tires small children and works against our "slow, like a book" mission.

## 1. Spotting session (per episode, before any generation)
Like Bluey's team, decide scene by scene where music goes and where it doesn't (Romper and Griffith interviews with Joff Bush: spotting sessions, a new approach per episode). Write `video/tunas-eXX/sound.md`:

| Time | Scene | Music cue | Effects | Why |
|---|---|---|---|---|

Rules for the sheet:
- Music comes from the series set only: Pembuka, Penutup, Pagi, Deg-degan, Peluk, Jalan, Penasaran, Hore, Ingat ya (exactly 20 s), Malam. Stingers: chime, Aha, Sakit sebentar. Same key family (F major) so cues join smoothly.
- Each episode gets ONE small new idea on top of the set (a motif for its object: toothbrush "cring", raindrop plucks, a sand-timer tick). That's what makes episodes feel different without new full tracks.
- The moment: music out, 2 s of silence, then the sting. Never fill this silence.
- At least 30% of the runtime has no music under the narration: the voice is the star, like a parent reading.
- Page turn = a soft paper sound, every time (it's the series' signature and tells the child "new page").

## 2. Character motifs
- Tunas: 3 notes on glockenspiel, rising (growth). Plays when Tunas pops up and in the recap.
- Mama: warm 2-note interval on soft piano. Papa: a playful bassoon or ukulele slide when he laughs at himself.
- Keep motifs under 2 s and never over dialogue.

## 3. Sound effects
- Effects follow what's on screen and land exactly on the frame (pop-up = soft paper pop, footsteps match steps). A child links sound and picture only when they're in sync.
- Gentle and rounded: no sudden loud hits, no alarms, sirens, screams or scary low rumbles. Thunder (E04) is distant and soft, with a character reacting calmly.
- No more than about 1 effect every 3 s on average. Fewer is better.

## 4. Mix
- Episode loudness −18 LUFS integrated, intro −16 LUFS, true peak −1.5 dB.
- Duck music about 12 dB under any voice. Effects sit 3 to 6 dB under the voice.
- Shorts: same mix, louder start allowed (first 2 s), still no blasts.

## 5. Making it (ElevenLabs, Creator plan)
- Merwyn's own tracks win: if `video/<film>/audio/music/<cue>.own.wav` exists, use it.
- Eleven Music prompt pattern: "<mood> preschool underscore, <tempo> bpm, F major, <instruments: ukulele, glockenspiel, soft piano, light shaker>, gentle, no vocals, loopable, <seconds> s".
- Sound effects prompt pattern: "<object> <action>, soft, cartoon paper pop-up book, close, clean, no background noise".
- Check the credit balance before a batch. Never re-run a generation to retry; pick from the takes made.
- Original only. Never ask for "like Bluey", "like Baby Shark" or any named song or show.

## 6. Checking (I can't hear audio)
- Measure, don't guess: `ffmpeg -i ep.mp4 -af ebur128 -f null -` for loudness, `silencedetect` to confirm the 2 s silence exists, and the spotting sheet against the final timeline.
- Merwyn listens to every new cue and the first episode mix before anything is published. Log his verdict here.

## Log
- 13 Dec 2026: skill created. Sources: Joff Bush interviews on per-episode spotting and unique scores (Romper, Bluey blog); Kids' Slow Media rubric (Internet Matters: sound should serve a purpose, frequent effects and loud music compete for attention); AAP on fast-paced media being harder for young children to process.

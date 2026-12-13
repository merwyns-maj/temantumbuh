---
name: voice-director
description: Direct ElevenLabs voices for TemanTumbuh: the Mama voice on TikTok videos and the Series cast, emotion tags, one-reader timbre changes, levels and credit budget. Use before any speech generation.
---
# Voice director

## Defaults (13 Dec 2026)
- Model: eleven_v4 with inline direction tags ([warm], [excited], [whispering], [laughs softly], [gentle], [curious]). Merwyn liked this over the old flat multilingual_v2 setup.
- TikTok Mama voice: Melati, Bright and Breezy (voice_id wwJyGJhlbQfNmPt9DbbT).
- Series cast: the voices named in the series template (Narator, Mama, Papa, Pak Dokter, Perawat, Penjaga). Tunas is a clone named Tunas in the account: ElevenLabs blocks designing child voices, so never try to design one.

## Writing for the voice
- Write how a parent reads aloud: commas for breath, "..." for a soft pause, one tag at the start of each mood change, not every sentence.
- Excited is for hooks and discoveries; warm for comfort; gentle and slower for bedtime and the recap. Never shouting, never baby talk.
- One-reader episodes: one Narator voice. For a character line, set the tag and the text's rhythm: Tunas [playful, small voice], Mama [warm, soft], Papa [deeper, goofy]. Keep the same voice_id.

## Budget and takes
- Check the balance (account usage) before a batch. About 400 characters per 25 s TikTok video, about 5,000 per episode.
- Never call a generation again to retry: it charges again. Pick from the takes made; regenerate only a single line that's wrong, on purpose.
- Merwyn approves the voice of any new character before a full episode is voiced.

## Levels
Episodes −18 LUFS, intro −16 LUFS, true peak −1.5 dB. TikTok videos: voice clearly above music (duck music about 12 dB under speech).

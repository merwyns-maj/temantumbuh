# Growth plan: 22 Oct to 4 Nov 2026

Goal: more views, engagement and followers on TikTok (Instagram stays second).
Owner: Merwyn approves content. Claude runs the tests, the numbers and the schedule.

## 1. Where we are (TikTok, as of 21 Oct 22:00 WIB)

| Post | Series | Score | Views | Likes /1k | Shares /1k |
| --- | --- | --- | --- | --- | --- |
| d01 Stimulasi | pintar | 88 | 26,983 | 54 | 13.5 |
| d04 Mitos bayi | pintar | 96 | 4,612 | 33 | 3.7 |
| d02 Potong anggur | mpasi | 96 | 3,304 | 40 | 0.9 |
| d11 Siap SD | sekolah | 95 | 3,100 | 49 | 8.1 |
| d03 Mainan dapur | main | 86 | 1,342 | 37 | 1.5 |
| d07 Ayah, part 2 | ayah | 93 | 411 | 29 | 7.3 |
| d05 Keluhan suami | ayah | 91 | 362 | 41 | 5.5 |
| s01 Stiker WA | ayah | 93 | 279 | 50 | 7.2 |

- 8 posts, about 44,000 views, median 2,200 per post.
- Followers: 54 (17 Oct) to 106 (20 Oct), about 17 a day. That is roughly 2.4 followers per 1,000 views, which is low: people watch but do not follow.
- d31 (7 indra) was posted by hand on 21 Oct, so it is not in Metricool yet.
- Instagram is too small to read (single-digit reach on most posts, Stories at zero).

What the data says:
1. **The dad series is narrow, not bad.** Its share rate is fine (5 to 7 per 1k), but TikTok never pushes it past the first small audience. Most parenting viewers are moms, and these posts speak to dads.
2. **Practical 0 to 3 topics with a calming hook win.** d01, d04 and Siap SD all reassure ("kamu udah", "bukan salah Nenek", "nggak boleh ada tes calistung").
3. **Our score does not predict views yet.** Every post scored 86 to 96, so the score cannot tell them apart. Spearman between total score and views is 0.23 across 8 posts (noise). The hook criterion tracks views best (0.51). The "does its one job" criterion goes the wrong way (-0.39), because the dad posts got 5/5 on it and then flopped.
4. **We cannot see saves, watch time or traffic sources for photo posts** through Metricool. TikTok Studio shows them.

## 2. Constraint: Metricool free plan

20 published posts a month, reset on the 1st. October is used up, so **Merwyn posts by hand until 1 Nov**. Claude sends the slides and caption at 17:30 for a 19:00 post (and at 10:30 for a 12:00 post).
Even after the reset, 20 a month is under one TikTok post a day. Upgrading to Starter (about US$20 to 25 a month) is the decision to make by 1 Nov if we want daily or twice-daily posting.
Saving quota: no more Instagram Stories until they show reach.

## 3. Tests (one variable at a time)

With about 8 posts a week, only big differences are real. Rules:
- Compare **rates per 1,000 views** (likes, shares, comments, follows) and **views at 48 hours**, not lifetime views.
- Same slot and the same kind of topic on both sides.
- Call a winner only at **2x or more** difference, with at least 3 posts per side. Anything smaller is "no difference yet".

### Test A: short video vs carousel (22 Oct to 4 Nov)
- Video side: recut our best carousels into 15 to 25 second videos with `tools/recut.py`, plus the animated Tunas experiments. Posted at 12:00, TikTok only.
  1. Thu 22 Oct 12:00: d01 Stimulasi video
  2. Sat 24 Oct 09:00: e01 Susu bisa nari (animated)
  3. Tue 27 Oct 12:00: d04 Mitos bayi video
  4. Thu 29 Oct 12:00: d11 Siap SD video
- Carousel side: the 19:00 posts the same weeks.
- Extra for videos only: TikTok gives average watch time and full-watch rate. Target over 40% full-watch.
- Decision on 4 Nov: if videos get 2x the 48-hour views or follows per 1k, they get a daily slot.

### Test B: hooks (29 Oct to 4 Nov)
- For the two video posts that week, make two first frames (calming hook vs problem hook, e.g. "Kamu udah stimulasi anak" vs "Takut anakmu kurang stimulasi?").
- Run both as Instagram Trial Reels (shown to non-followers only, so there's no duplicate post on the feed). TikTok gets the winner a day later.
- Record the result in the hook anchors of the score rubric.

### Test C: follow CTA on series posts (from 26 Oct)
- Every other post in a series ends with "Follow buat Seri Anak Pintar bagian berikutnya". Compare followers gained per 1,000 views with posts that end with the usual save or send CTA.

## 4. Focus and content mix (proposed, from 22 Oct)

**Focus on one segment: parents of children aged 0 to 3, mostly moms.** It is where all our top posts sit. TikTok also learns faster who to show us to when every post speaks to the same person, and it is the best fit for affiliate products (newborn list, toys, MPASI tools).

- 60% Seri Anak Pintar (stimulation, development, myths)
- 25% Seri MPASI (safety, menus, GTM). No formula, bottles or teats (PP 28/2024).
- 15% Seri Main di Rumah for 1 to 3 (save posts, video-friendly experiments)
- Paused: Seri Ayah Baru (carousels) and Seri Siap Sekolah. Siap Sekolah comes back in January for the SPMB season.

Alternatives considered:
- MPASI only: big search demand, but more claim risk and a narrower age window (6 to 24 months).
- Siap Sekolah (3 to 6): fits the worksheet lane, but it is seasonal and only one post so far.
- **Dad series:** stop it as carousels. Bring it back as a short, funny video once Test A shows videos work. It is still useful as a send-to-partner post, so keep the sticker pack link in the bio.
- Turn good comment questions into **reply-with-video** answers (e.g. "d01 ini untuk umur berapa?"). They are cheap to make, TikTok shows them to people who saw the original post, and they reward the commenter.

## 5. Followers and engagement

- Profile (Merwyn does this on his phone):
  - Bio: "Ide main dan tips anak 0 sampai 5 tahun. Sumber IDAI dan WHO. Stiker WA gratis di bawah."
  - Pin d01, d04 and Siap SD.
- Reply to every comment within the first hour after posting. Claude drafts replies on request (batch is fine).
- End questions with numbered choices ("ketik nomornya"). This is the easiest comment to write.
- Post every day at the same time, so people learn when we show up.

## 6. Score calibration

- **28 Oct (planned):** about 12 posts will have 7 days of data. Run section 4 of `skor-konten`. Proposed changes, at most 5 points moved:
  - Add **Audience breadth** (who stops: all parents of 0 to 5 vs one narrow group).
  - Take the points from **Does its one job** (15 to 10). It rewarded the dad posts that did not get reach.
  - Tighten the anchors so a normal post scores around 70, not 90. Use d01 and d04 as the 5/5 hook examples.
- From then on, each week: fill the actual columns of `data/predictions.csv` from Metricool. Merwyn sends one TikTok Studio screenshot per week (saves and watch time) on Monday.

## 7. Targets for 4 Nov (vs today)

| Metric | Now | Target |
| --- | --- | --- |
| Median views per TikTok post (48h) | about 2,200 | 3,000 |
| Followers | 106 | 300 |
| Followers per 1,000 views | 2.4 | 4 |
| Shares per 1,000 views on send posts | 5.5 median | 6 |
| Score vs views (Spearman) | 0.23 | 0.5 |

## 8. Decisions (Merwyn, 21 Oct)

1. Focus on parents of 0 to 3: yes.
2. Short video at 12:00 from Thu 22 Oct: yes. The d01 video (20.6 s) was sent for review.
3. d12 "Kamus suami" stays on Fri 23 Oct as the last dad-series carousel.
4. Metricool Starter: try it for 1 month (monthly billing), then review against the 4 Nov results.
5. Bio and pins: TikTok pins are d01, d04 and d02 (all 0 to 3). The sticker link goes in the TikTok bio as text and in the Instagram link field.

## 9. Test D: two posts a day (2 to 15 Nov, agreed 29 Oct)

- 12:00 "Contekan Cepat": 3 to 4 illustrated slides, one practical tip to save (0 to 3 focus, source on the last slide, score 70+). If one is not good enough, that day has one post.
- 19:00 full carousel as now.
- Both via Tebar, TikTok Public, auto music. Merwyn approves the whole week in one batch on Saturday.
- Judge on 15 Nov: median views per slot, whether 19:00 posts drop after noon posts start, followers per week vs 27 Oct to 1 Nov. Keep two a day if the total rises and 19:00 holds.
- Needs Tebar Starter (Rp17,900) after the Pro trial ends around 9 Nov: Free allows 30 posts a month.

Topic plan, week of 2 Nov:
- 19:00: d21 kirim ke pengasuh, d22 jawaban sopan "kok kurus?", d27 buku per usia, d29 18 bulan belum ngomong (IDAI/KPSP), d23 alat MPASI kepake vs pajangan, d24 mainan 100 cara, d15 screen time (WHO).
- 12:00 Contekan: tanda bayi kenyang, porsi MPASI per usia, cek suhu air mandi, posisi tidur aman, gigi pertama, nenangin bayi nangis malam, demam: kapan ke dokter.

## 10. Review, 4 Nov (Tebar numbers, synced 4 Nov 08:39 WIB)

| Metric | Before (21 to 26 Oct) | Since 27 Oct | Target 4 Nov |
| --- | --- | --- | --- |
| Median views per post (lifetime) | 227 (7 posts) | 608 (10 posts) | 3,000 |
| Followers | 117 (21 Oct) | 168 (4 Nov) | 300 |
| New followers per day | 2.9 | 4.9 | |
| Followers per 1,000 views | 2.8 | 3.2 | 4 |

- Organic is rising: median views up about 2.7x since the illustrated v2 design and the new hooks. Targets for 4 Nov are missed (they assumed the launch-week pace).
- Best post since launch week: w2n gigi pertama (Contekan, 12:00), 5,588 views in under a day, 15.5x the account's usual. The first two noon Contekan posts both beat the 19:00 carousels of the same days (1,142 and 5,588 vs 562 and 556). Early, not yet a result: Test D is judged on 15 Nov.
- Promote: skipped for now, per the rule agreed 29 Oct (organic is rising). Revisit on 15 Nov with Test D.

## 11. Review, 16 Nov: Test D verdict (Tebar numbers, synced 16 Nov 07:31 WIB)

Views are lifetime views at the sync. The baseline posts are 15 to 20 days old, while Test D posts are between half a day and 14 days old, so newer posts are understated. Posts from 14 and 15 Nov are still climbing. The account-level daily views in Tebar lag by a few days (they do not include most of the 14 Nov hit yet), so per-post views are used below.

| Metric | Baseline: 27 Oct to 1 Nov, one post a day | Test D: 2 to 15 Nov, two a day |
| --- | --- | --- |
| Median views, 19:00 post | 610 (6 posts) | 621 (14 posts); week 1: 636, week 2: 415 |
| Median views, 12:00 post | n/a | 273 (14 posts); week 1: 830, week 2: 217 |
| Median views per day, both posts | 623 | 1,466 |
| New followers per week | +37 (26 Oct to 2 Nov) | +16 (2 to 9 Nov), +49 (9 to 16 Nov) |
| Followers | 130 (26 Oct) | 232 (16 Nov) |

- **Verdict: keep two a day, with a watch on noon.** Both rules agreed on 29 Oct are met: total views per day more than doubled, and the 19:00 slot held (621 vs 610; week 1 at similar ages was 636).
- **Noon faded in week 2.** In week 1 the noon post beat the 19:00 post on 4 of 7 days. In week 2 it won on only 1 of 7, and the noon median dropped from 830 to 217. Week 2's noon topics were narrower newborn issues (late teeth, kaki O, ruam popok, kepala peyang, cegukan, ASIP). Format and slot are still confounded: in the one swap (7 Nov), the short post at 19:00 got 2,199 and the long one at noon got 230. Week 4 (Test E: format swapped on Tue, Thu and Sat) separates them.
- **Hits, not volume, drive growth.** Three posts made 79% of Test D views: gelar dokter anak (73,300, 19:00 long), gigi pertama (23,238, 12:00 short) and kata pertama (10,981, 19:00 long). All three are reference posts with age or milestone ranges, or a decoder of something parents see but can't read. Without the hits, the median post did about 415 views.
- **Followers didn't scale with views.** Gelar dokter anak got 73,300 views and 25 follows (0.3 per 1,000 views). The hits reach non-followers who save and leave. Weekly follower gain averaged 32.5 vs 37 at baseline.
- **Promote: still skip.** Reach isn't the bottleneck (organic hits reached 73k); conversion is. Fix the profile and pinned posts first (pin the three hits, plus a bio line that names the series), then retest. Revisit on 30 Nov.
- **Persona panel, forward check** (results in data/panel/results_2026-11-16.txt). On the 16 posts judged before they went out, Spearman vs views was panel +0.44 and skor-konten +0.57. Within one slot it drops to panel +0.00 (19:00) and +0.38 (12:00), and skor-konten +0.15 and -0.35. So most of the signal is just "19:00 long beat 12:00 short this week". The panel ranked kata pertama 3rd and gelar 8th of 16. Neither the panel nor skor-konten spots a hit yet.
- **skor-konten change (proposed):** add a "topic type" item worth about 20 points: a reference post a parent will come back to (age or milestone ranges, decoding a label, a referral path) scores high; opinion or myth lists score low. Take the points from the hook-craft items, which showed no signal within a slot. Leave slot and format weights alone until Test E ends on 22 Nov.

## 12. Review, 23 Nov: Test E verdict (format vs slot, Tebar numbers synced 23 Nov 07:31 WIB)

Test E ran 16 to 22 Nov. Mon, Wed, Fri and Sun put the short post at 12:00 and the long one at 19:00. Tue, Thu and Sat swapped them. Growth spurt (Sun 12:00, short) failed because Tebar dropped a slide, and went out Mon 23 Nov instead, so it is left out. Tantrum minimarket went out at 19:07 on Sun. Views are lifetime views at the sync, so Fri to Sun posts have had only one to three days and are understated. Each cell has three or four posts: this is a small sample, and one post can move a median.

| | 12:00 | 19:00 | All |
|---|---|---|---|
| Short | 467 (wake window 467, ASIP ml 17,921, jam tidur 189) | 894 (susu UHT 894, kolik 1,217, gula 314) | 681 |
| Long | 431 (ASI naik 2,026, mastitis 431, finger food 303) | 180 (overstimulasi 773, kakak adik 181, ayah main 179, tantrum 170) | 303 |
| All | 449 | 314 | |

- **Format matters more than slot.** Short beat long overall (median 681 vs 303) and in both slots (467 vs 431 at noon, 894 vs 180 at 19:00). Slot did not point one way. Short did better at 19:00, long did better at noon, so there is no slot effect to act on.
- **The hit was a short reference post again.** ASIP ml (Wed 12:00, short, 4 slides) got 17,921 views, 426 saves and 56 follows. That is 3.1 follows per 1,000 views, against 0.5 per 1,000 on Gelar dokter anak. A how-much number parents look up is the best format we have found for both saves and follows.
- **Long posts keep people for less.** Completion rates for long posts were 2 to 24% (median about 12%), short posts 13 to 41% (median about 31%). The long posts that did fine (ASI naik 2,026, overstimulasi 773) are reference posts too.
- **Noon fade (section 11): gone.** The noon median was 830 in week 1 and 217 in week 2. In week 4 it was 449, slightly above 19:00 (314). The week-2 dip looks like noise, not a dead slot.
- **Followers: 334, +75 in the 7 days** (best week so far; +16 and +49 in the two weeks before). Account views were 36% lower than the week before, which had the 93k Gelar dokter anak hit.

**Decisions**
- Week 5: keep two posts a day at 12:00 and 19:00, all short (4 to 5 slides), and put the most "look it up" post of each day in either slot.
- skor-konten: give no weight to slot. For format, drop the "aim for 6 to 9 slides" machine check, which marks our best posts down, and score 4 to 5 slides as full marks. Apply the reference-post item proposed in section 11 (about 20 points), since ASIP ml confirms it.
- Recheck on 30 Nov with week 5 numbers: all-short weeks will show whether short wins on topic or on format.

## 13. Decision, 27 Nov: Test F (carousel vs voiced video) and the Promote test

Based on the four-persona review (project doc `research/persona-review-27nov.md`). Merwyn: "I follow you, it's an A/B test."

**Cadence.** Post 1 new post a day, plus 3 to 4 re-cuts of winners a week, instead of 2 posts a day. Play, dad and parenting-skill posts go down to 2 a week at most.

**Test F, two weeks.**
- Make each lookup topic both as a 4-slide carousel and as a 22 to 27 s voiced video (`tools/voice_reel.py`: Mama voice at level 2, burned-in captions, `sting-ceria` at the end).
- Primary metric: follows per 1,000 views at 48 hours. Secondary metric: views.
- Video wins if it gets at least 1.3x the carousel on 2 of 3 topics. If so, move to a 50/50 split.
- The first video is ASIP ml. Its carousel baseline is 18,996 views and 3.3 follows per 1,000.

**Cover rule.** The number or the age goes on slide 1.

**Promote test.**
- Post: ASIP ml carousel, then Gigi pertama.
- Goal: Followers, with an automatic audience in Indonesia.
- Budget: Rp 200k in total, for example Rp 50k a day for 4 days. Merwyn sets it up and pays on desktop.
- Continue only if the cost per follower makes sense.
- Promote needs an original sound, not the auto-added music.

## 14. Unlocks for later (saved 29 Nov at Merwyn's request)

### A. TikTok Studio analytics through the browser (needs the home mini PC)
**Setup:** Merwyn signs in to TikTok Studio in the built-in browser on the mini PC. Claude only reads the analytics pages. It never changes settings and never posts from the browser.

**What it adds that Tebar doesn't have**
- Per-slide swipe drop-off for photo posts.
- Traffic sources (For You, profile, search, following).
- Search terms.
- Viewer stats.

**Plan: tag every post with what went wrong**
| Tag | What it looks like |
|---|---|
| Weak hook | Low views against the account's usual, or a short slide 1 watch |
| Weak continuation | Big drop from slide 1 to 2: the cover gave it away, or slide 2 looks dense |
| Weak value | People reach the end but few save, share or follow |
| Too long | Steady drop slide by slide, few reach the end |

Run it across all posts, add the table to the weekly review, and feed it into the skor-konten calibration.

**First reading, from Merwyn's screenshot on 29 Nov (Gelar dokter, 93k views)**
- 97.6% of views came from For You. Only 0.4% came from Search.
- About 70% left after slide 1 (100% → ~30% at slide 2), and about 5% reached slide 7.
- Lessons:
  - The hook works.
  - 7 slides is too long.
  - Put the most-asked answer on slide 2.
  - Put the exact search phrase on the cover and in the caption's first line.

**Until the mini PC is ready:** Merwyn can send screenshots of the drop-off graph for a mix of hits and flops, and Claude analyses them by hand.

## 15. Plan, 6 to 12 Dec: build-up to the 12.12 affiliate series (agreed 3 Dec)

**Audience:** babies under 2. Motorik comments point to children of about 6 to 15 months.

**Cadence (Merwyn, 3 Dec):** back to 2 posts a day. 12:00 is a re-cut of a past winner (Sun 6 Gigi pasta, approved; Mon 7 Growth spurt; Tue 8 Kolik 3-3-3; Wed 9 ASIP hitung stok). 19:00 is the new lookup post.

**Mix:** all carousels with a number or age on the cover. Videos are paused until the gigi video (Sat 5) result is in. ASIP video got 172 views and the allergen video 136, against Motorik's 8k+ in one day.

**Value posts**
| Day | Topic | Note |
|---|---|---|
| Sun 6 | 18 bulan, berapa kata? | Re-cut of Kata pertama |
| Mon 7 | Tummy time berapa menit per usia | WHO |
| Tue 8 | Tekstur MPASI per usia | |
| Wed 9 | Jadwal imunisasi IDAI 0-18 bulan | Verify every age |

**12.12 series:** affiliate posts at 19:00, posted by Merwyn from the TikTok app with the yellow basket. Value posts at 12:00.
| Day | Affiliate post | Product | Value post at 12:00 |
|---|---|---|---|
| Thu 10 | Kenapa main di lantai, bukan di kasur | Firm playmat | Bantal & selimut |
| Fri 11 | Oromotor itu apa | Board book | Sepatu pertama |
| Sat 12 | Pasta gigi fluoride | Fluoride toothpaste with BPOM, soft brush | Gendong aman pinggul |

**Payday, 25 Dec:** "Dari dot ke gelas" (straw cup) or "Stok ASIP" (storage bags and cooler).

**Rules for the series**
- No whistles. Evidence for non-speech oral motor exercises is weak (ASHA).
- No bottles or teats (house rule, PP 28/2024).
- One product per post. Each post names the cheap option and one thing "nggak perlu dibeli". Disclose with #iklan or "link afiliasi".

**Input from Merwyn:** product screenshots from the TikTok Shop affiliate marketplace, due Mon 8 Dec.

**Ads:** the Rp 200k Promote test is already running (Merwyn, 3 Dec). The affiliate posts themselves are not boosted.

## 16. Revamp v3 decisions (Merwyn, 14 Dec 2026: "all good, proceed")

Evaluation doc: claude.ai Docs "TemanTumbuh revamp v3: evaluation and plan". Pipeline: `docs/pipeline-v3.md`.

1. v3 look approved for Test G (big number cover, colour rotation, drawn slide 2, 4 slides). Renderer: `tools/render_v3.py`.
2. Tue 15 Dec 12:00 Bantal peyang is swapped for #PatokanUmur 01 (ubun-ubun) once Merwyn approves the slides. Bantal goes back to the backlog.
3. Instagram Reels and Threads parked until TikTok reaches 5K followers.
4. Dad, play and parenting-skill posts stopped on TikTok. Play ideas move to the worksheet product.
5. Yellow basket only on lookup topics, at most 1 post in 5.
6. Branch `revamp-v3` merged into main: the v3 agents and skills are the default pipeline.

Test G starts with #PatokanUmur 01 (Tue 15 Dec 12:00). #PatokanUmur 02 (lingkar kepala normal per usia) is promised for Mon 21 Dec 19:00. The vision topic became video v01 (Melati v4 voice, ElevenLabs music and sfx).

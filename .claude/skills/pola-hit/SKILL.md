---
name: pola-hit
description: Pick and shape TemanTumbuh topics with the hit pattern tested on 87 of our carousels (Oct to Dec 2026). First a gate (does it tell parents what is normal, or what to do?), then a score. Use when refilling the calendar, choosing tomorrow's post, converting an old draft, or judging whether a re-cut is worth making.
---

# Pola hit (topic engine)

Views on this account come from a few hits: 8 posts made 83% of all views to 23 Dec 2026, and half of all carousels land between about 270 and 1,100. Topic choice can raise the chance of a hit. It does not raise the usual post.

## 1. The pattern (from our own hits)

What the covers really said:

| Views | Cover | What it tells the parent |
|---|---|---|
| 108K | Nggak merangkak? Bisa normal. | what is normal (age range) |
| 98K | Dokter anak juga punya jurusan lagi. Kodenya ada di belakang nama. | what something means |
| 36K | Tumbuh gigi nggak bikin demam. | what is normal |
| 28K | Bayi 1-6 bulan cukup 90-120 ml sekali minum. | what is normal (amount) |
| 22K | "Aaa ooo" itu udah latihan ngomong. | what something means |
| 14K | 18 bulan, berapa kata harusnya? | what is normal (number) |
| 5K | Sering nyusu bukan tanda ASI kurang. | what something means |

**Every hit explains something. None gives instructions.** In a blind test (`data/backtest-2026-12-23.csv`), two raters who saw only the cover and slide 2 scored how much each post tells the parent what to do:

| Post | Carousels | Over 5K views | Median |
|---|---|---|---|
| Mostly explains (instruction score under 5 of 10) | 36 | 7 | 578 |
| Mostly instructs (5 or more) | 51 | 0 | 409 |

The launch post (d01, about 36K, a list of things you already do) is not in Tebar's list, so it is not in the test. The raters are two runs of the same AI model, so their agreement is not independent proof. Duduk, 18 bulan and Growth spurt got part of their views while Promote was running. Without those three the split is still 4 hits against 0.

Do not learn from follow counts between 28 Nov and 12 Dec 2026. Promote ran in that period, so follows per 1,000 views on Duduk, 18 bulan, ASIP stok and the 28 Nov to 1 Dec posts are mixed with paid ones. Clean follow rates: ASIP ml about 3 per 1,000, Kata pertama about 2, Gelar dokter and Gigi about 0.5, whole account about 1.4.

### Time on the post goes with views (22 Dec 2026, 89 of our carousels)

| Average time on the post | Posts | Median views | Posts over 5K |
|---|---|---|---|
| under 8 s | 21 | 267 | 0 |
| 8 to 11 s | 32 | 527 | 1 |
| 12 to 15 s | 21 | 546 | 2 |
| 16 s or more | 15 | 3,414 | 5 |

This is a correlation, part of it may run the other way, and time is only known after posting, so it cannot be used as a score. Saves alone don't explain hits: our posts over 5K views and the rest have nearly the same save rate (8 to 9 per 1,000). So ask of every topic: **what will the parent stay to read, compare or find on this post?** "Find my child's age in the picture" is a good answer. "One line of advice" is not.

## 2. Gate, then score

**Gate: does the post tell a parent what is normal, or what something means?**
- `normal`: an age, amount or range they can hold against their own child. Pass.
- `meaning`: a sign, word, code or behaviour decoded. Pass.
- `advice`: how to, what to do, what to buy, what to avoid, safety warnings, play ideas, day plans. **Fail.** It gets no main slot, however useful it is.

Judge the finished cover, not the topic name. "Baby walker: 230 ribu bayi masuk IGD" is advice. "Jalan sendiri, umur berapa normalnya?" from the same draft is `normal`. Try to turn a failed topic around this way before parking it.

An advice post can still go out for a reason other than reach (urgent safety, an approved test, affiliate). Then put the reason in `"test"` in the spec and don't expect views.

**Score: 0 to 10 each, total 50.**
1. **Universal question.** Would most parents of a child this age wonder it this month? (milestones, amounts: 8 to 10. A symptom some babies get: 3 to 5.)
2. **Number or meaning.** Is the answer a number, age or range a parent can check against their own child, or a code they see all the time and can't read? (yes: 9 to 10, a list of tips: 2)
3. **Calming turn.** Does the answer make a worried parent breathe out? ("rentangnya lebar", "bisa normal")
4. **Visual answer.** Can it be drawn as an age ruler, a scale, a stage strip or a before/after, not a table? (see `desain-v3`)
5. **Broad window.** How wide is the age window? (0 to 24 months: 10. One week of newborn life: 3.) The weakest of the five: alone it showed no link with views.

Write a topic only if it passes the gate **and** scores 35 or more. Otherwise park it in `backlog/`.

**This applies to old drafts too.** Of the 11 carousels posted from 15 to 22 Dec, 7 were advice posts, most of them older drafts put into the new design with no topic check on record. Only 4 passed. Every new v3 spec therefore carries `"topic": {"kind": "normal", "pola_hit": 41}`, or `"test": "<reason>"`, and the linter stops specs without one.

### What to expect

- Posts that passed both: 15, with 5 over 5K views (1 in 3). All others: 72, with 2.
- The pattern was partly learned from these same posts, so expect less than 1 in 3 from new ones. Since the rule was written on 14 Dec, 4 passing posts have had 0 hits. That is too few to judge.
- The score missed two hits (Gelar dokter and Gigi), and most passing posts still land under 1,100. A pass is a ticket, not a forecast. Plan at least 5 passing posts a week.
- **Check:** after the next 16 passing carousels, without Promote: 3 or more over 5K, keep the rule. 0 or 1, drop it and start again. 2, run 8 more.

### Cover line

6 of the 7 hits gave the answer on the cover, and slide 2 gave the detail. Flops used that form too, so this is a lead, not proof.
- Answer first (default): "[worry]? Bisa normal." / "[thing] bukan tanda [fear]." / "[age] cukup [amount]."
- Question: "[age], berapa [thing] harusnya?" Use it when the number itself is the surprise.

The 24 Dec to 1 Jan posts are nearly all question covers. Use the answer-first form in January and compare the two groups.

## 3. Franchise, not one-offs

Hits come in families. Run **#PatokanUmur** as a numbered series (one per weekday) so a viewer who liked one has a reason to follow for the next. Number it on the cover corner and on the last slide ("Besok: #PatokanUmur 08, umur berapa gigi geraham keluar?").

Candidate families, each to be checked against a source before writing (IDAI, KPSP Kemenkes, WHO, CDC, AAP):
- Motorik per usia (tengkurap, duduk, merangkak, berdiri, jalan, lari, naik tangga)
- Bicara per usia (ocehan, kata pertama, 2 kata, kalimat)
- Angka per usia (ASI/ASIP ml, porsi MPASI, jam tidur, berat naik per bulan, lingkar kepala)
- Gigi per usia (urutan, kapan tanggal, kapan ke dokter gigi)
- Decoder (gelar dokter, kode di buku KIA, label di kemasan, hasil lab bayi)

### Test J: one-page sheets (proposed 22 Dec 2026)

Two small accounts got about 45 to 50 saves per 1,000 views with a plan for one age: a weekly play schedule for age 2 (316.6K views) and a daily routine for age 2 (273.4K views). Milestone charts for 0 to 12 months are crowded: only 3 of 24 in one TikTok search passed 1,000 likes.

- Make 3 daily routine sheets ("jadwal harian": tidur, makan, susu, mandi, main): 6 to 12, 12 to 18 and 18 to 24 months. Times are shown as an example, never as a rule, and sleep and feeding amounts come from WHO, IDAI or Kemenkes. Our own words and drawings. Never copy another account's sheet.
- Play schedules stay off TikTok, because play posts were stopped in the v3 plan (`docs/pipeline-v3.md`). They fit the worksheet product. Reopen this only if Merwyn says so.
- These are advice posts, so they fail the gate and run only as a test (`"test": "Test J"`), at most one a week.
- **Pass:** at least 2 of 3 reach 2x the median views of the previous 10 carousels at 7 days, with an average time of 16 s or more. Otherwise stop.
- Being useful is not enough on its own: our "menu seminggu" (24 Nov) had 36 saves per 1,000 but only 496 views. The new part is one narrow age and a full plan on one page.

## 4. Re-cuts

Re-cuts of the same topic within three weeks lost 75 to 95% of the views (Growth spurt 5,310 then 319; Kolik 1,355 then 365; Gigi 31.6K then pasta 250). Rules:
- Wait at least **6 weeks** before the same topic again.
- A re-cut needs a **new angle** (a different age, a different question), not the same slides with a new cover.
- Never two posts on the same topic in the same week.

## 5. Days

Over 78 posts, Tuesday did 1.65x the usual views, Saturday and Sunday 0.7x (correlation only). Put the strongest topic of the week on Tuesday 19:00. Use weekends for comment-reply videos and tests.

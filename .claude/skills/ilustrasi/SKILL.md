---
name: ilustrasi
description: Make TemanTumbuh cover art and slide pictures with ElevenLabs image models in the house vector style (picture-book flat vector, token palette), and check every safety pose before it reaches a slide. Use when a cover, visual-answer slide or video scene needs a picture that the sticker library and tools/kit.py can't supply, and for the safety check on any picture.
---

# Ilustrasi (vector illustrations)

Order for any picture: sticker library, then code drawing (`gambar-svg`), then a new AI picture after Merwyn says yes, because it spends credits. Don't use the old `people.py` shapes. Merwyn picked the look: **generation UoLOM0HouXnLAWSca1y8** (ElevenLabs flow `LgRvPffH0byYETEieKLM`), saved as `design/refs/style-anchor.svg`. Clean dark-brown outlines, flat soft colours, rounded shapes, bald baby in a terracotta onesie, adult sleeves in sage with mustard cuffs, cream ground.

## Which model

| Need | Model | How |
|---|---|---|
| A new scene where the exact pose doesn't matter (covers, moods, objects) | `recraft-v4.1-pro-vector` | Prompt only. Output is a real SVG. |
| A pose or layout that must be exact (first aid, sleep position, carrier, car seat, how-to) | `gemini-3-pro-image` | Wire two references: the style anchor, then a pose reference drawn in code (`tools/mkart_*.py`) that is known to be correct. Put the pose reference last so its aspect ratio wins. |

**Credits.** Images and voice share one ElevenLabs credit pool (creator tier, 131k a month, resets around the 27th). gemini-3-pro-image is about 1,218 credits a picture and recraft about 1,060, halved while the MCP launch discount lasts. Budget: one picture per post (about 600 to 900 credits), not runs of 4, and leave at least 40k credits for voice each month.

**Without ElevenLabs.** Figma MCP `generate_vector_illustration` (real vectors) or `generate_image`, which spend Figma AI credits on Merwyn's starter team plan instead; feed the same style anchor PNG as a reference and run the same safety check. Free fallback: hand-drawn SVG in `tools/mkart_*.py` (lower polish, zero credits). Local models on the mini PC are not an option (no GPU).

**Sticker library first (zero credits).** Before generating, check `design/stickers/catalog.json` (name, tags, source). If the parts exist, write `scenes/<slug>.json` and run `python3 tools/compose.py scenes/<slug>.json`, then use `design/svg/composed/<slug>.png` as `art_path`. Generate only a pose or object we don't have and can't draw with `tools/kit.py`.
- Grow the library after every pick: add the parts to a crops file (`[source png, [x0,y0,x1,y1], tags, mode, erase boxes]`, mode `grab` for parts with neighbours, `fillNN` for parts on plain paper) and run `python3 tools/stickers.py cut <crops.json>`. Check the cut-outs on the dark ground before using them.
- Ask the image model for single subjects on a plain cream background when the picture is meant for the library; they cut cleanly. Scenes with doors, windows or furniture behind a person do not (the 14 Dec mother at the door was left out).
- `tools/vectorize.py <png> [clean|detail]` traces a whole picture. `clean` can drop faint marks (it lost the p01 soft-spot marker), so re-run the safety check on any traced or composed picture.

Tools: ElevenLabs MCP `creative_generate_image`. References: `creative_add_flow_asset_node` (a past generation, e.g. the style anchor) and `creative_attach_reference_file` (a public https file; push pose references to `design/refs/` in the public repo and use the raw.githubusercontent.com link). One flow per post, one picture per post (generations_count 1); never re-run to retry (each run charges credits). Pick, then download the SVG or PNG from `full_res_url` (signed, about 2 h) into `design/svg/ai/<slug>-<name>.svg|png`, and set `"art"` in the spec.

## Prompt template

```
Flat vector illustration in the TemanTumbuh picture-book style: clean dark-brown (#4a3f35) outlines,
flat soft colours, rounded friendly shapes, warm palette terracotta #e07856, sage #7fa98f,
mustard #f3c45f, blush #f6cdbd, cream background #fbf4ea.
[Subject + exact action, in plain physical terms: who, what position, which way the face points,
what is higher or lower, where each hand is.]
[Framing: wide 2-panel / single centred scene / space at the top for a headline.]
No text, no letters, no numbers, no logos.
```

With references, say what each one is for ("Reference 1 gives ONLY the style, do not copy its pose. Reference 2 gives the EXACT pose and composition.").

## Rules

- **No text inside the picture.** Words come from `render_v3.py`, so they stay sharp, correct and editable.
- **Flat, never photoreal.** No realistic babies or people (TikTok needs an AI label for those, and they are off-brand).
- **House safety rules hold in pictures too:** no bottles, teats or formula (PP 28/2024); babies sleep on their back, on a flat empty surface, no pillow, bumper or blanket; car seat rear-facing; no baby walker shown in use as a good thing.
- **No character IP** and no look-alikes of known characters.

## Safety check (every picture, before it goes on a slide)

The models draw nicely but don't know first aid. On 14 Dec 2026 all four prompt-only versions of the choking holds were wrong (baby face-up for back blows, head higher than the body, whole palm instead of two fingers). Check the picture against the source, point by point, and write the result in the spec as `"art_check"`:

| Topic | Must show |
|---|---|
| Tersedak, back blows | baby face-down along the forearm, head lower than the chest, jaw held, blow between the shoulder blades |
| Tersedak, chest thrusts | baby face-up, head lower, two fingers at the centre of the chest just below the nipple line |
| Tidur aman | on the back, flat firm surface, nothing else in the bed |
| Gendong | knees higher than the bottom (M), face visible, close enough to kiss, chin off the chest |
| Car seat | rear-facing, back seat, harness on |
| MPASI / food | no whole grapes, nuts or round slices for small children |

If a picture fails, keep the code-drawn diagram (correct but plain) and say so in the review. Never ship a wrong pose because it looks better.

## Where it fits

`visual-director` runs the safety check before rendering and returns a prompt when a new AI picture is needed; the main session generates it after Merwyn's yes. `thumbstop-judge` and Merwyn see the picture on the review sheet as usual.

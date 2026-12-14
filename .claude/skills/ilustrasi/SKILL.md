---
name: ilustrasi
description: Make TemanTumbuh cover art and slide pictures with ElevenLabs image models in the house vector style (picture-book flat vector, token palette), and check every safety pose before it reaches a slide. Use for any new cover, visual-answer slide or video scene, instead of hand-coded SVG shapes.
---

# Ilustrasi (vector illustrations)

From 14 Dec 2026 the art comes from an image model, not from `people.py` shapes. Merwyn picked the look: **generation UoLOM0HouXnLAWSca1y8** (ElevenLabs flow `LgRvPffH0byYETEieKLM`), saved as `design/refs/style-anchor.svg`. Clean dark-brown outlines, flat soft colours, rounded shapes, bald baby in a terracotta onesie, adult sleeves in sage with mustard cuffs, cream ground.

## Which model

| Need | Model | How |
|---|---|---|
| A new scene where the exact pose doesn't matter (covers, moods, objects) | `recraft-v4.1-pro-vector` | Prompt only. Output is a real SVG. |
| A pose or layout that must be exact (first aid, sleep position, carrier, car seat, how-to) | `gemini-3-pro-image` | Wire two references: the style anchor, then a pose reference drawn in code (`tools/mkart_*.py`) that is known to be correct. Put the pose reference last so its aspect ratio wins. |

**Credits.** Images and voice share one ElevenLabs credit pool (creator tier, 131k a month, resets around the 27th). gemini-3-pro-image is about 1,218 credits a picture and recraft about 1,060, halved while the MCP launch discount lasts. Budget: one picture per post (about 600 to 900 credits), not runs of 4, and leave at least 40k credits for voice each month.

**Without ElevenLabs.** Figma MCP `generate_vector_illustration` (real vectors) or `generate_image`, which spend Figma AI credits on Merwyn's starter team plan instead; feed the same style anchor PNG as a reference and run the same safety check. Free fallback: hand-drawn SVG in `tools/mkart_*.py` (lower polish, zero credits). Local models on the mini PC are not an option (no GPU).

**Vector copies and the sticker library.** `tools/vectorize.py <png> [clean|detail]` (vtracer, MIT, free, under 2 s) turns a picked picture into a real SVG we can recolour and animate in Remotion. `clean` can drop faint marks (it lost the soft-spot marker on p01), so re-run the safety check on the SVG. Plan: every picked picture also goes into `design/stickers/` as separate parts (baby poses, parent hands, props) so later scenes are composed from parts at zero credit and only new poses are generated.

Tools: ElevenLabs MCP `creative_generate_image`. References: `creative_add_flow_asset_node` (a past generation, e.g. the style anchor) and `creative_attach_reference_file` (a public https file; push pose references to `design/refs/` in the public repo and use the raw.githubusercontent.com link). One flow per post, one run of 4 per post; never re-run to retry (each run charges credits). Pick, then download the SVG or PNG from `full_res_url` (signed, about 2 h) into `design/svg/ai/<slug>-<name>.svg|png`, and set `"art"` in the spec.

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

`visual-director` runs this skill before rendering. `thumbstop-judge` and Merwyn see the picture on the review sheet as usual.

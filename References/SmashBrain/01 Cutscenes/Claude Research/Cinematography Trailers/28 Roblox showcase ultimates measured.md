---
title: "Roblox showcase ultimates measured"
tags: [research, cinematography, roblox, showcase, measured, critique, claude-campaign, track-j]
date: 2026-10-25
---

# Roblox showcase ultimates measured

**Purpose:** compare SMASH's genre peers (Roblox anime ultimate showcases) with AAA supers using the same measurement method, and pull out what to copy and what to avoid.

## Evidence (vault files, sampled contact sheets inspected)

| Showcase | File | Length | Raw segments / ASL | Sheet |
|---|---|---|---|---|
| Sukuna Cutscene Showcase (Roblox Studio) | `01 Cutscenes/References/cutscene-vfx/videos/Sukuna Cutscene Showcase…mp4` | 11.3 s | 37 / 0.28 s | [sheet](Media/Roblox%20Sukuna%20showcase%20shot%20sheet.jpg) |
| Asta Evo Ultimate (Anime Apocalypse) | `01 Cutscenes/References/cutscene-vfx/videos/Asta Evo…mp4` | 14.3 s | 15 / 0.95 s | [sheet](Media/Roblox%20Asta%20Evo%20shot%20sheet.jpg) |
| Saber Excalibur Morgan Showcase V2 | `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/RUrB7zh3Q7Q/reference.mp4` | 35.4 s | 62 / 0.56 s | [sheet](Media/Roblox%20Saber%20Morgan%20showcase%20shot%20sheet.jpg) |
| Rell Seas vs Blox Fruits gravity | `01 Cutscenes/References/cutscene-vfx/videos/Rell Seas…mp4` | 16.6 s | 19 / 0.87 s | [sheet](Media/Roblox%20Rell%20Seas%20vs%20Blox%20Fruits%20shot%20sheet.jpg) |

## Observations

**Sukuna.** It's bookended by plain wide shots on a grey baseplate (opening 1.1 s, ending 1.9 s + 1.5 s). The middle is about 2 s of inverted impact frames (white silhouettes, red slash lines on black), then a whiteout, a red domain, a low-angle hero, extreme close-ups of a cat-eared avatar, and a red vertical-slash insert. *Copy:* the bookends (start and end in gameplay-like wides), the palette discipline (red, black, white), and the low-angle power beat. *Avoid:* about 2 s of strobing frames, which is a photosensitivity risk and against the owner's "no blinding white".

**Asta Evo.** Silhouette against a giant sun-like orb, red-tinted close-ups of the face (glowing eyes) and a whiteout climax. Half the frame is covered by the uploader's title and Discord overlays, which is a reminder that showcase uploads aren't clean references. *Copy:* silhouette-in-light activation. *Avoid:* a long whiteout (about 1.6 s).

**Saber Morgan.** Opens on a calm wide (3.3 s), then black frames with a glow, and then for most of 6 to 30 s **pink and purple VFX fill the frame** while the avatar is mostly hidden or cropped to fragments (a sword hilt, the back of the head). The ASL of 0.56 s compounds it. *This is the anti-pattern that matches owner complaints:* "nothing blocks the screen", "too fast and hard to grasp", and his preference for physical, readable effects. *Copy:* only the calm establishing open and the end shot of the red eye-orb.

**Rell Seas vs Blox Fruits.** In a split-screen comparison, Blox Fruits plays the gravity move **in the gameplay camera with the HUD visible** (purple rings, meteor from the top, orbital views). Rell Seas uses **authored cuts**: a feet-and-ground ECU, a rock lifting, the hero standing on a floating rock, a sky shot with the meteor, and the impact. *Lesson:* authored cuts sell scale and specific body actions (feet planting, the lift) that a gameplay camera can't. The Rell Seas version ends on full-screen fire, which is another readability risk.

## Common Roblox-showcase habits vs AAA supers

| Habit | Roblox showcases | AAA supers (notes 23 to 25) | SMASH should |
|---|---|---|---|
| Activation | glow and close-up | CU against an abstract background | use the AAA version |
| Connect in gameplay space | often skipped | always | always |
| Cut rate | 0.3 to 0.6 s | 0.9 to 1.2 s | vary 0.5 to 5 s over 40 s |
| VFX coverage | often fills the frame | VFX around a readable body | body first (owner) |
| Return | cut to wide | gate, then fight line repositioned | gate, then fight line |

## Failure checklist
- [ ] VFX covering more than about 40% of the frame for more than 1 s while the body is unreadable.
- [ ] Shots under 0.25 s that aren't intentional impact frames.
- [ ] Strobing impact frames longer than 0.5 s.
- [ ] No arena connect or return.

## Sources
The vault files listed, created by Roblox developers and uploaded to YouTube (community showcases, labelled as leads for genre conventions). Measured locally with ffmpeg scene detection and inspected sheets.

## Evidence limits
These are sampled stills. Motion quality and fluidity cannot be judged from stills. The four videos aren't a representative sample of the genre.

## Next exercise
Make the same sheet for the current SMASH Sukuna ultimate and compare it side by side with this Sukuna showcase.

Related: [Measured shot lengths](14%20Measured%20shot%20lengths%20across%20reference%20cutscenes.md) · [Impact frames measured](15%20Impact%20frames%20measured%20and%20translated.md) · [Sukuna ultimate director prompt](../../Production%20Guides/Sukuna%20ultimate%20-%20director%20prompt.md) · [INDEX](INDEX.md)

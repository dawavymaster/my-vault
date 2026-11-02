---
title: Gotham art direction
tags: [maps, gotham, art-direction, night, noir, research, track-n]
date: 2026-10-25
---
# Gotham art direction

## Purpose
A style card for SMASH Gotham: dark, wet, gritty and Injustice/Arkham in feel, yet readable for fights, with no glowing characters.

## Mechanism (own words)
**Batman: The Animated Series, "Dark Deco"**
- Art deco architecture drawn from 1940s New York, mixed with film noir.
- Backgrounds painted with **light colours on black paper**, the reverse of usual practice, so the default is darkness and light is *added* only where needed.
- The era is undefined (1940s cars, airships, high-tech gadgets) and the palette is vintage.

**The Level Design Book on darkness**
- Follow "Hollywood darkness": *feel* dark without *being* dark.
- Moonlight is bluish.
- Fill light comes from dim, soft, unshadowed bluish lights.
- Some shadows should still fall to true black so the full dynamic range is used.
- Rim light picks out silhouettes.
- Avoid relying on dark albedo.
- Avoid plain blue/orange ("blorange") by adding a third hue.
- Its Overwatch example: night maps are actually fairly bright, and the dark feeling comes from contrast, specular and dark silhouettes against a brighter horizon.

## Application to Smash Universe
**Existing vault state (keep):**
- Night, rain, wet streets.
- Street lights are PointLights with no shadows and a 60-stud range cap.
- Held lighting: Ambient (20, 23, 27), Exposure -0.2, Brightness 0.85, applied continuously by GothamClient175.
- Landmarks: Bat-Signal, construction crane, gargoyles, Wayne building.
- Owner rules: characters must not glow; high-detail weathered meshes; fictional brands only (Wayne allowed).

**Style card additions (proposal):**

| Aspect | Rule |
|---|---|
| Value key | **Dark map with a lit floor.** Pocket floors at luma 35 to 60 under street lights, walls 15 to 35, sky slightly lighter than the skyline silhouettes so buildings read against it |
| Painting on black | Start from darkness; every light needs a motive (lamp, window, sign, Bat-Signal). Light the *floor and lower walls* of pockets, not the characters |
| Palette | sodium amber `#E0A04A` for street lamps, cold moon cyan `#5F8FB0` as fill, a **third hue** of muted magenta-violet `#6E4A78` from neon and window light (avoids plain blue/orange), wet asphalt `#1B1E23`, brick `#4A3530` |
| Rain and wetness | wet specular on streets helps; keep reflections of neon signs out of the main fight lanes |
| Range | lights can now reach 120 studs (Roblox raised the cap in Sept 2025). Fewer, larger lights can replace many small ones ([45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md)) |
| Atmosphere | blue-grey haze, denser in the distance, so the skyline steps back in layers |
| Signal | the Bat-Signal beam is the global landmark. Visible from every spawn, softly lit, never bloomed to white |
| Characters | no character-attached lights. Separation comes from a lit floor behind them plus a cool rim from the sky fill ([Dark-map character separation without glowing avatars](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)) |

**Do:** pools of amber lamplight, wet streets, steam vents at the edges, gargoyle silhouettes, the Bat-Signal.
**Don't:** pitch-black alleys, green or orange grading over everything, neon-pink bloom, glowing heroes, gore.

Exact values are in [63 Recipe Gotham night rain street](63%20Recipe%20Gotham%20night%20rain%20street.md).

## Failure checklist
- [ ] A black-suited hero (Batman, Venom) invisible in a pocket.
- [ ] Only blue and orange used, so the image looks generic.
- [ ] Bright neon reflections in fight lanes.
- [ ] Lights added to characters to "fix" visibility (owner forbids glow).
- [ ] Bat-Signal or neon blooming to white.
- [ ] Alleys with no light motive.

## Sources (what was read)
- Wikipedia, [Batman: The Animated Series](https://en.wikipedia.org/wiki/Batman:_The_Animated_Series): Dark Deco, light-on-dark paper, vintage palette. Read via a summary fetch.
- The Level Design Book, [Lighting for darkness](https://book.leveldesignbook.com/process/lighting/darkness): read in full.
- Roblox DevForum, [Extended Light Ranges: Doubling the Limit to 120](https://devforum.roblox.com/t/extended-light-ranges-doubling-the-limit-to-120/3954367): the official announcement (2025-09-23), first post read.
- Vault: [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- Gotham screenshots were not re-inspected in this pass. The luma bands are proposals.
- Whether GothamClient175 still clamps light ranges to 60 wasn't checked.

## Next exercise
Put a black-costume R6 dummy in each Gotham pocket. Screenshot from the gameplay camera and measure silhouette contrast against the floor behind it.

Related: [35 Night lighting that stays readable](35%20Night%20lighting%20that%20stays%20readable.md) · [63 Recipe Gotham night rain street](63%20Recipe%20Gotham%20night%20rain%20street.md) · [28 Metropolis art direction](28%20Metropolis%20art%20direction.md) · [INDEX](INDEX.md)

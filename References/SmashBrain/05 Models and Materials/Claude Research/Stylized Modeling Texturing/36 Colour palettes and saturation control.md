---
title: Colour palettes and saturation control
tags: [research, claude-campaign, track-o, texturing, colour, palette]
date: 2026-10-25
---
# Colour palettes and saturation control

## Purpose
Build each prop's palette from a few source colours and control saturation, so props sit with their hero and the arena instead of looking random or garish.

## Mechanism
Valve's guide gives a compact method:
- Pick a **primary** colour, then secondary and tertiary using a structured scheme: complementary, split-complementary, analogous or triadic.
- Introduce new colours only as **blends** of those source colours plus greys; mix complements to make muted tones; tint with white and shade with black to extend values.
- **Saturation draws the eye**, so keep it low over large areas and high only in very small focal spots; reduce it toward less important areas.
- **Never max out an RGB channel**, leaving headroom for in-game lighting.
- Avoid colours that dominate the map, so heroes don't blend into the arena.
- Recheck in greyscale after colouring.

Valve's worked revisions (Witch Doctor, Lion, Beastmaster) repeatedly reduce overall saturation and add it back only at landmarks, and simplify palettes to analogous or muted complementary schemes.

Overwatch gives each hero a distinct palette within an optimistic, bright world (Cook and Becker). Diablo III ties environment colour schemes to story beats (80.lv summary).

## Application to Smash Universe
- **Hero props inherit the hero's palette.** Cap: navy, red, white, steel. Thor: steel, dark leather, red cape, gold accents. Batman: matte black, dark grey, yellow accent. GL: green, black, white. Keep each prop to the hero's 3 or 4 colours plus greys.
- **Steel isn't grey**: tint metals toward the scene's key light (warm) and shadow (cool) slightly, rather than neutral grey, for a painted look.
- **Saturation budget**: the most saturated element on a prop should be small: the star on Cap's shield, the gem on a ring, the strap tip on Mjolnir. Large areas (shield rings, hammer head) at moderate saturation.
- **Arena contrast**: Kahndaq uses gold and sand; a gold-heavy prop (Superman-Prime items) will blend there. Check props against each arena's dominant colours.
- **Roblox colour space**: Studio's Color3 values and texture colours are sRGB; pick colours in sRGB in Figma and Blender, and check that Blender's view transform is Standard (not Filmic/AgX) when judging colour for Roblox, or colours will look different in Studio.
- Moderation-safe and text-free still applies to any painted pattern ([Moderation-safe texturing](44%20Moderation-safe%20texturing.md)).

## Failure checklist
- [ ] A new hue invented that isn't a blend of the source colours.
- [ ] Large areas at full saturation.
- [ ] RGB channel at 255 on a lit surface.
- [ ] Judged colours under Blender's AgX/Filmic view transform.
- [ ] Prop disappears against an arena's dominant colour.

## Sources
- [official] Valve, Dota 2 Character Art Guide (colour and saturation, schemes, mixing, key palettes, application examples), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full.
- [secondary] Cook and Becker, Designing Overwatch, https://www.cookandbecker.com/en/article/378/designing-overwatch.html. Read via fetch.
- [secondary] 80.lv, Blizzard art philosophy in Diablo III, https://80.lv/articles/blizzard-art-philosophy-in-diablo-iii/. Read via fetch.
- [vault] E 06 Colour scripts and palette limits. Index entry read.

## Evidence limits
The view-transform warning is from general Blender experience (Standard versus Filmic/AgX changes displayed colour), not a source read this session. Hero palettes are summarised from common depictions and must be checked against the owner's references.

## Next exercise
Make one palette swatch image per hero with props (5 colours max each), saved under `SmashBrain/91 Shared References/Reference Collections/` if the owner approves, and use it as the palette atlas source.

Related: [Track O index](INDEX.md) · [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md) · [Palette atlas texturing](37%20Palette%20atlas%20texturing.md) · [Colour scripts and palette limits](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/06%20Colour%20scripts%20and%20palette%20limits.md)

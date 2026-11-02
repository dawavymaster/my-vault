---
title: "Recipe: gold shine and glare on a character (Superman-Prime)"
tags: [vfx, recipe, glare, shine, gold, superman-prime, non-mesh]
date: 2026-10-25
---
# Recipe: gold shine and glare on a character (Superman-Prime)

## Purpose
Owner request 2026-10-25: "Add a gold effect: VFX that make him glare and look shiny (non-mesh)" for Superman-Prime. The goal is a character that reads as metallic, radiant gold, without turning into a glowing blob or hiding the costume.

## Mechanism (own words)
Shine reads from **moving specular glints**, not from overall glow:
- small, very bright, star-shaped highlights that appear on edges, travel and vanish;
- a soft warm halo kept low in value;
- occasional larger "glare" lens-star flashes at peak moments.

Riot: save the top value spike for brief moments and keep the body in mid values. A constant glow kills the sparkle. Twinkle timing should be irregular and fairly slow (calm pacing) in idle, faster in power moments. Particles can't change the costume's material. Any gold material or texture change is a separate costume decision. This recipe is only the non-mesh VFX layer on top.

## Roblox recipe
Glint sockets: about 10 attachments on edge features (shoulder tops, forearm edges, chest emblem, belt buckle, boot tips, cape edge, hair crown). Use VFX_* naming per [attachments](22%20Attachments%20as%20VFX%20rigs.md).

| # | Layer | Settings | Rate / timing |
|---|---|---|---|
| 1 | Specular glints (primary) | one emitter per socket; T_Glint (4-point star with long thin rays, white); LockedToPart true; Speed 0; Size (0, 0) → (0.3, 0.9) → (1, 0); Rotation (0, 45); RotSpeed (−30, 30); Lifetime 0.25-0.4; LightEmission 1; LightInfluence 0; Brightness 4; Color (0, white) → (0.5, 255,230,150) → (1, 255,190,60); ZOffset 0.5 | a script picks 1 random socket every 0.18-0.45 s and Emits 1 (irregular twinkle); power state every 0.08-0.15 s |
| 2 | Sweep glint | on a socket attachment moved along the chest emblem path (tween 0.35 s): T_Glint small, Rate 40 while moving, Lifetime 0.1, LockedToPart true | every 2.5-4 s idle; on pose changes |
| 3 | Warm halo (low value) | aura carrier (3 x 5.5 x 2), Cylinder, Volume, Speed 0.5, soft round texture, Size 2.5-3.5, Transparency (0, 1) → (0.3, 0.88) → (1, 1), Lifetime 1.2, LockedToPart true, LightEmission 1, Color 255,200,90 | Rate 4 |
| 4 | Gold dust motes | Box Volume around the body, Speed 0.3, Acceleration (0, 0.8, 0), Size 0.08-0.15, Lifetime 1-1.6, flicker Transparency keys (0.3, 0.2), (0.4, 0.7), (0.5, 0.2), (1, 1), LightEmission 1 | Rate 6 |
| 5 | Glare flash (peak moments only) | on chest or eyes: T_LensStar (6-8 long rays) Size (0, 2) → (0.15, 7) → (1, 0), Rotation (0, 30), Lifetime 0.35, Brightness 5; plus a horizontal streak (Squash −0.85, Size 9) for an anamorphic flare | on hit landed, ultimate pose, entrance |
| 6 | Light | PointLight Range 8, Brightness 0.6, warm, steady; Brightness 2 during glare | always (subtle) |

Bloom: with project Threshold about 0.9, only glints and glare bloom, which is correct.

## Failure checklist
- A constant bright glow instead of twinkles.
- Glints in a regular rhythm (looks mechanical; randomise intervals).
- Glints floating off the body (LockedToPart false).
- Halo bright enough to hide the S emblem or face.
- Glare flashes on every M1 (reserve for peaks).
- Used in Gotham, where characters must not glow: tone down to glints only or confirm with the owner.
- Mesh lens-flare parts (violates non-mesh).

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): value spikes, illumination.
- [VFX Apprentice timing](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): calm versus aggressive pacing.
- Roblox ParticleEmitter reference (LockedToPart, Squash, Brightness) and post-processing guide (Bloom Threshold), local imports.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Prime gold 2026-10-25; Gotham 2026-10-10), [Superman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Superman.md).

## Evidence limits
An untested original recipe. No reference image of the desired gold look was provided in this track; ask the owner or pull a reference before authoring.

## Next test
Make a 10-second idle loop and a glare moment on a Prime dummy. Record at normal speed on a bright and a dark map and confirm it reads "shiny gold", not "glowing".

Related: [Track index](INDEX.md) · [Value and colour hierarchy](04%20Value%20and%20colour%20hierarchy.md) · [Aura recipe](35%20Recipe%20aura%20without%20outline.md)

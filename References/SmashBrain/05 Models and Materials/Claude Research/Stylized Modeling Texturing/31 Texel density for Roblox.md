---
title: Texel density for Roblox
tags: [research, claude-campaign, track-o, texturing, texel-density, budgets]
date: 2026-10-25
---
# Texel density for Roblox

## Purpose
Choose texture sizes by pixels per stud, so every SMASH asset looks equally sharp next to its neighbours and no texture is wasted.

## Mechanism
Texel density is texture pixels per unit of surface, here pixels per stud (px/stud). Consistent density across assets stops one blurry prop sitting next to one razor-sharp prop. Roblox doesn't publish a density standard, but its numbers imply one:
- Recommended sizes: 256 px for a 5 x 5 stud object (about 51 px/stud), 512 for 10 x 10 (51 px/stud), 1024 for 20 x 20 (51 px/stud). Those recommendations are consistent at about **51 px/stud** across one face's width.
- Built-in part materials: 1024 px over an 8-stud face = **128 px/stud**.
- Terrain materials: 512 px over 8 studs = **64 px/stud**.

So Roblox's own environment sits at roughly 50 to 130 px/stud. A UV layout uses perhaps 60 to 75% of the square after padding and multiple faces, so effective density on a real prop is lower than the face-width estimate. Texture streaming also lowers resolution on weaker devices and for small on-screen objects.

Calculation: density = texture size x sqrt(UV area used) / sqrt(surface area in studs²). Blender add-ons (Texel Density Checker) compute this, or a script can: sum each face's UV area and 3D area.

## Application to Smash Universe
Proposed SMASH targets (to check visually):
| Asset | Target px/stud | Example |
|---|---|---|
| Hero props seen in cutscene close-ups | 200 to 300 | Mjolnir surface about 4 studs² of focal area: a 512 map gives roughly 200 px/stud |
| Skin pieces | 150 to 250, or flat colour | Belt or emblem; often a palette atlas is better |
| Arena props near play | 64 to 128 | Matches built-in materials so props sit with parts |
| Arena walls and floors (tiling or trim) | 64 to 128 via StudsPerTile | Trim sheet at 1024 covering 8 studs of height |
| Distant backdrops | 16 to 32 | |

Rules:
- Match density to neighbours first, then to the camera. A prop placed on a built-in material floor should not be sharper than the floor by a factor of 4.
- Within one asset, keep density near uniform, scaling focal islands up only modestly (streaming best practice).
- Never upload above 1024 for a prop without a recorded reason (owner pipeline: 512 or 1024).
- Flat-colour skin pieces don't need density at all; the lantern method prefers flat comic colour.

## Failure checklist
- [ ] A 1024 map on a 0.3-stud rivet group.
- [ ] Prop far sharper or blurrier than the surrounding parts.
- [ ] Focal island scaled 4x, starving the rest.
- [ ] Density judged only in Blender's close-up viewport.

## Sources
- [official] Roblox, Texture specifications, https://create.roblox.com/docs/art/modeling/texture-specifications. Read: size-per-object recommendations, part and terrain material resolutions.
- [official] Roblox, Textures and decals (streaming, uniform texel density), https://create.roblox.com/docs/parts/textures-decals. Read.
- [lead] 80.lv, Shedu and Rodrigues (consistent texel density as part of UV practice), URLs in note 67. Read via fetch.
- [original] px/stud calculations derived for this note.

## Evidence limits
The derived 51 px/stud baseline comes from Roblox's examples, not a stated standard. SMASH targets are proposals; no captures yet.

## Next exercise
Write a 15-line Blender function that prints px/stud per object (UV area vs 3D area) and add it to the validation script (note 69); run it on three existing props.

Related: [Track O index](INDEX.md) · [UV unwrapping for stylised props](30%20UV%20unwrapping%20for%20stylised%20props.md) · [Texture resolution needs a visible purpose and a verified limit](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/10%20Texture%20resolution%20needs%20a%20visible%20purpose%20and%20a%20verified%20limit.md) · [Roblox mesh and texture limits](01%20Roblox%20mesh%20and%20texture%20limits.md)

---
title: Roughness and metalness for stylised metal
tags: [research, claude-campaign, track-o, pbr, roughness, metal, texturing]
date: 2026-10-25
---
# Roughness and metalness for stylised metal

## Purpose
Make SMASH's many metal props (Mjolnir, Cap's shields, gauntlets, buckles, Kahndaq gold) read as metal under Roblox lighting, without looking like grey plastic or a mirror.

## Mechanism
In Roblox's metalness workflow, **metalness** is usually 0 (non-metal) or 1 (metal); in-between values suit satin or silk. A metal's colour map holds its reflection tint (steel light grey, gold yellow); non-metals hold their diffuse colour. **Roughness** (0 glossy to 1 matte) controls how sharp reflections are. Studio's Fresnel can make surfaces look glossier than in Substance, so Roblox suggests adding about 0.1 roughness. Roblox reflections use a dynamic cubemap (Beyond the Dark notes chrome-like materials depend on it), so a metal prop's look depends on the environment it sits in.

Studio Mastery's lab found that roughness data alone can change the apparent finish ([08 Roughness data can change the apparent finish](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/08%20Roughness%20data%20can%20change%20the%20apparent%20finish.md)).

Stylised practice from the 80.lv interviews:
- Paauwe made roughness from a greyscale copy of his painted albedo, levelled: dark dirt became matte, dark areas on metal were inverted so they read as shiny.
- Rodrigues used roughness variation, not colour, to shape how surfaces respond to light.
- Paauwe gave metals sharp highlights and cloth dull ones, and hue-shifted highlights and shadows instead of using white and black.

## Application to Smash Universe
| Material | Metal | Roughness (base, with variation) | Notes |
|---|---|---|---|
| Mjolnir uru steel head | 1 | 0.35 to 0.5, worn edges 0.25, crevices 0.65 | Edges polished by use read as bright rims |
| Mjolnir leather grip | 0 | 0.7 to 0.85 | Dark, matte |
| Cap round shield (vibranium, painted rings) | 0 for painted rings; 1 if bare metal bands are shown | Paint 0.45 to 0.55; scratches lower | Mostly painted metal = non-metal paint layer |
| Heater shield steel body and rim | 1 | 0.4 to 0.55 | Rivets slightly glossier |
| Gold accents (Kahndaq, Prime) | 1 | 0.3 to 0.45 | Gold colour map saturated but not 255 |
| Batman gadgets (matte black) | 0 or 1 at very dark colour | 0.6 to 0.8 | Owner: matte on large dark pieces |
| GL ring metal band | 1 | 0.35 | The gem uses an emissive mask |

Rules:
- Never metalness 1 with a dark colour map unless it must look black chrome; it renders nearly black in dim arenas.
- Large flat metal faces need roughness variation (smudges, brushed direction) or they mirror the sky blankly.
- When using only TextureID (no SurfaceAppearance), set MeshPart Material to Metal or Foil for metals, SmoothPlastic or Fabric for others; check how the base material's own roughness looks.
- Superman-Prime's gold glare is a non-mesh VFX job (owner), not a texture job; the gold material should still be credible under it.

## Failure checklist
- [ ] Uniform roughness on a big metal face.
- [ ] Painted shield treated as bare metal.
- [ ] Dark metals that go black in arena lighting.
- [ ] Roughness values copied from Substance with no +0.1 check in Studio.
- [ ] Metal look judged only in Blender with a different environment.

## Sources
- [official] Roblox, PBR textures (metalness, roughness, Fresnel note), https://create.roblox.com/docs/art/modeling/surface-appearance. Read.
- [official] Roblox, Beyond the Dark building architecture (dynamic cubemap reflections), https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read.
- [lead] 80.lv, Paauwe Warhammer sword, https://80.lv/articles/recreating-a-warhammer-weapon-in-hand-painted-style-001agt-002mrs-004adk; Rodrigues coffin, https://80.lv/articles/how-to-turn-the-concept-of-a-coffin-into-a-stylized-and-detailed-3d-prop. Read via fetch.
- [vault] E 18 (matte on large dark pieces); Owner preferences 2026-10-25 (Prime gold effect is VFX). Read.

## Evidence limits
Roughness numbers are original starting points; not calibrated in Studio.

## Next exercise
Make a roughness test strip (0.2 to 0.8 in steps) on a steel-coloured mesh and capture it in two SMASH arenas' lighting to calibrate the table.

Related: [Track O index](INDEX.md) · [SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md) · [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md) · [Recipe - round vibranium shield](46%20Recipe%20-%20round%20vibranium%20shield.md)

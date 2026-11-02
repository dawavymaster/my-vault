---
title: Hand-painted versus PBR on Roblox
tags: [research, claude-campaign, track-o, texturing, pbr, hand-painted, decision]
date: 2026-10-25
---
# Hand-painted versus PBR on Roblox

## Purpose
Decide, per asset, between a hand-painted look (lighting painted into the colour map) and physically based maps (colour without lighting, plus roughness and metal), given Roblox's lighting and SMASH's comic-superhero style.

## Mechanism
**Hand-painted**: the colour texture contains form shading, highlights, gradients and ambient occlusion. It looks the same under any light and needs only one map. Blizzard's Overwatch hand-painted textures to feel "made by people"; Diablo III's style is described as painterly; Valve's Dota bakes and paints light into colour because its in-game lighting is subtle and loses sculpted detail. Weakness: painted highlights don't move when the light does; metal can't reflect the environment.

**PBR**: the colour map holds only surface colour; roughness, metalness and normal maps let the engine light it. Roblox's docs ask for colour maps with little or no baked lighting. Strength: correct reactions to Roblox's Future lighting, reflections on metal. Weakness: can look generic and "realistic-plastic" in a stylised game, and costs up to four maps.

**Stylised PBR / hybrid**: the dominant modern approach in the 80.lv interviews read. Artists paint colour variation and gradients into the base colour, then use roughness and metal maps with masks; Hoscan hand-painted about 90% of a PBR texture set; Paauwe built his roughness from a greyscale copy of his painted albedo; Melo mixed hand-painting into a PBR workflow to match a concept.

## Application to Smash Universe
| Asset | Approach | Reason |
|---|---|---|
| Skin pieces and costume parts | Flat comic colour, light painting at most | Must match Figma-printed classic clothing (lantern method) |
| Hero weapons (Mjolnir, shields, swords) | Hybrid: painted gradients and edge highlights in colour + roughness map + metalness where metal | Holds up in cutscene lighting and in arenas |
| Green Lantern constructs | Mesh with emissive; not textured realism | GL-only mesh exception for constructs |
| Arena stone, wood, sand, cloth | Stylised PBR via MaterialVariants and trim sheets, low-contrast detail | Shared maps; owner wants believable, dusty, worn surfaces (Kahndaq notes) |
| Small clutter | Palette atlas, no lighting | Cheap; reused |

Rules for the hybrid:
- Paint the value gradient and broad form light into the colour map softly (Valve uses AO multiply around 80% and a soft-light point-light pass); keep cast shadows out, because Roblox lighting will add its own ([Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md)).
- Drive "material read" with roughness differences more than colour: polished metal versus worn leather.
- Test under the arena's actual Lighting (lighting style, ambient, ColorShift; Track N notes the 2025 change from Technology to LightingStyle) before signing off.

## Failure checklist
- [ ] Heavy painted shadows that fight Roblox shadows (double shading).
- [ ] Pure PBR colour maps that look flat grey in stylised scenes.
- [ ] Skin pieces with realistic textures next to flat comic clothing.
- [ ] Four maps on a prop where colour + roughness would do.
- [ ] Judged only in Blender's render, not in the arena's lighting.

## Sources
- [official] Roblox, PBR textures, https://create.roblox.com/docs/art/modeling/surface-appearance. Read: colour map with little baked lighting.
- [official] Valve, Dota 2 Color Texture Light Baking, https://help.steampowered.com/en/faqs/view/60E5-5E13-712C-5315. Read in full (embedded page data).
- [secondary] Cook and Becker, Designing Overwatch, https://www.cookandbecker.com/en/article/378/designing-overwatch.html, and 80.lv Diablo III philosophy, https://80.lv/articles/blizzard-art-philosophy-in-diablo-iii/. Read via fetch.
- [lead] 80.lv interviews (Melo, Hoscan, Paauwe and others), search summary and fetched articles listed in note 67.

## Evidence limits
No side-by-side test in SMASH lighting. The table is a proposal.

## Next exercise
Texture the same hammer head two ways (painted only; hybrid with roughness) and capture both in a SMASH arena's lighting at gameplay and cutscene distance.

Related: [Track O index](INDEX.md) · [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) · [Roughness and metalness for stylised metal](42%20Roughness%20and%20metalness%20for%20stylised%20metal.md) · [Studio lessons - Blizzard and Overwatch](62%20Studio%20lessons%20-%20Blizzard%20and%20Overwatch.md)

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
updated: 2026-10-16
tags: [ufo-for-eggs, reference, look, lighting, textures]
---
# Owner look assets (place 119930753740257) - READ-ONLY inventory 2026-10-16
Read in Studio Edit (execute_luau, nothing changed). VERIFIED = read from the live place.

## Stud texture (MaterialService)
| Variant | ColorMap / NormalMap | StudsPerTile | Who made it | Use |
|---|---|---|---|---|
| **Studs** | `rbxassetid://10509831729` / `rbxassetid://10509831753` | 1 | **OWNER** (VERIFIED: the builder never creates these ids; they are the owner's textures in `Asset IDs.md` "Owner textures (came with the tree/grass models)", same as Build a Nest) | **every map part** (V3) |
| StudsChecker | `83150340861959` / `132659495784868` | 8 | OUR v2 builder (from Asset IDs.md row 1) | removed 2026-10-16 (unused after V3 rebuild) |
- Owner-textured parts: Workspace held only our `World` folder (no owner parts besides the variant). ReplicatedStorage/ServerStorage parts use no other variant.
- Checker tiles (dark/light alternating, owner asked "like Build a Nest"): the Build a Nest see-through 2x2 overlay `Texture` `rbxassetid://134161170868987` on floor tops (16 studs/tile = 8-stud squares, Transparency 0.55, world-aligned) and wall sides (0.6). No new MaterialVariant made.

## Lighting preset (owner's - NEVER change; no code sets Lighting)
`Lighting.LightingPreset` (StringValue) marks it.
| Object | Values |
|---|---|
| Lighting | Ambient (165,118,212) purple; OutdoorAmbient (123,201,225) cyan; Brightness 1.5; ColorShift_Top (255,254,206); ColorShift_Bottom white; EnvironmentDiffuse/Specular 0; GlobalShadows on; ShadowSoftness 0.5; ClockTime 7.8; Latitude 41.7; Exposure 0; Fog (105,255,255) 150..1250 |
| Sky | SkyboxBk/Dn/Ft/Lf/Rt/Up 6295671271 / 6295671382 / 6295671136 / 6295670996 / 6295671509 / 6295671667 (cartoon clouds); sun.jpg, SunAngularSize 10; no moon/stars, CelestialBodiesShown false |
| Atmosphere | Density 0.263, Offset 0, Color (162,255,255), Decay (54,90,102), Glare 1.28, Haze 1.19 |
| ColorCorrection | Brightness 0.08, Contrast 0.08, **Saturation 0.7**, Tint white |
| Bloom | Intensity 2, Size 21, Threshold 1.744 |

## What it means for colours (V3 rule)
- Saturation +0.7 multiplies colour distance from grey by ~1.7: pick base colours DE-saturated (render ~= grey + 1.7 x (base - grey)). Old v2 lime #86E82A rendered neon green (85,255,16).
- Morning sun (7.8) + cyan outdoor ambient: shaded walls go dull brown and yellow sand goes green - push walls warmer/lighter, sand toward orange.
- V3 palette (UfoWorldBuilder COL): floor #ADDC5E, strip #B0DA62, strip band #BEDD6A, sand #F5C584, walls #FA9A74 (+checker), wall lip #A6DE62, rails #8A4A32 / braces #9C5A3C, posts #45464C, navy #2A3446, safe red #B8463F, hedges #6FAE52, water #6CBAD2, pads #6FA2D4, outer skirt #8DBF5E. Renders close to SAEV_03 / TAEV frames (VERIFIED by Studio capture: `Screenshots/V3_*`).

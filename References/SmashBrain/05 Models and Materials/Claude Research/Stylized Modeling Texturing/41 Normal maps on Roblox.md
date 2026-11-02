---
title: Normal maps on Roblox
tags: [research, claude-campaign, track-o, normal-map, pbr, roblox]
date: 2026-10-25
---
# Normal maps on Roblox

## Purpose
Get normal maps right the first time on Roblox, and know when a stylised prop should skip them.

## Mechanism
A tangent-space normal map stores, per pixel, a direction relative to the surface's own frame (built from the mesh's normals, tangents and UVs). Red is left-right, green up-down, blue out. "OpenGL" and "DirectX" conventions differ only in the green channel's direction. Roblox supports only **OpenGL tangent-space** maps; a flat (no-change) pixel is RGB 127, 127, 255. Blender bakes OpenGL by default; Substance and some other tools default to DirectX and must be switched.

Because the map is relative to the mesh's vertex normals, normals and the map must agree. Polycount notes engines may need extra geometry near sharp angle changes or the vertex normals "fight" the map. Hard edges need UV splits for clean tangent-space results. Roblox's PBR page warns that normal map seams can show, so hide them.

The Studio Mastery campaign's material lab already showed a related failure: a "neutral" normal map that is not truly neutral injects false surface direction ([07 Neutral normal maps can become false surface direction](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md)).

## Application to Smash Universe
**Use a normal map when** a detail is too fine to model within budget but must catch light in close-ups: carved knots on Mjolnir, rivet rings, chainmail, stone carving, fabric weave on a cape seen in a cutscene.

**Skip it when**: the prop is flat-colour comic style (lantern-method skin pieces), the detail is visible only at gameplay distance, or a bevel can do the job.

Checklist for each map:
1. Bake in Blender (OpenGL). If another tool made it, confirm convention: bumps lit from above should appear lit from above in Studio.
2. Image node set to Non-Color; saved 8-bit PNG RGB.
3. Neutral areas exactly 127/127/255 (or 128); verify with an eyedropper.
4. UVs split at hard edges; seams placed where hidden.
5. Map size no bigger than the colour map.
6. In Studio: SurfaceAppearance NormalMap slot; test under a grazing light.

Hand-painted alternative: paint the "light" of small details directly into the colour map (Valve's method) and skip the normal map entirely. For a comic look this is often better ([Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md)).

## Failure checklist
- [ ] DirectX map: bumps look dented.
- [ ] Normal map treated as sRGB colour.
- [ ] Neutral not neutral (tints the lighting).
- [ ] Seam across a focal face.
- [ ] Normal map on a prop where the detail can't be seen at play distance.

## Sources
- [official] Roblox, Texture specifications (OpenGL tangent space only), https://create.roblox.com/docs/art/modeling/texture-specifications. Read.
- [official] Roblox, PBR textures (flat 127,127,255; seams), https://create.roblox.com/docs/art/modeling/surface-appearance. Read.
- [community wiki] Polycount, VertexNormal (normals fight the map), http://wiki.polycount.com/wiki/VertexNormal, and Texture Baking (split UVs at hard edges), http://wiki.polycount.com/wiki/Texture_Baking. Read.
- [official] Blender manual, Render Baking (Tangent space default), https://docs.blender.org/manual/en/latest/render/cycles/baking.html (bundled copy). Read.

## Evidence limits
The statement that Blender bakes OpenGL by default is from general knowledge and consistent with Blender's glTF docs describing +Y-up normal maps; not separately verified in the bake page.

## Next exercise
Import one knotwork normal map onto a test hammer head in a scratch place and capture under a low sun angle, comparing against the same head with the detail painted into colour.

Related: [Track O index](INDEX.md) · [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md) · [SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md) · [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md)

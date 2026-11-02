---
title: Normal and AO baking in Blender
tags: [research, claude-campaign, track-o, baking, blender, normal-map, ao]
date: 2026-10-25
---
# Normal and AO baking in Blender

## Purpose
A reliable Blender (Cycles) bake procedure for SMASH props: ambient occlusion for hand-painted colour, and normal maps when a high-poly detail pass is worth it.

## Mechanism
Baking transfers surface information into a texture through the low-poly model's UVs. Blender bakes with Cycles using the render settings (samples). Requirements: a UV map, and an Image Texture node selected as active in the material (the bake target).

**Bake types** useful here: Ambient Occlusion, Normal (Object or Tangent space; Tangent is the default and right for animated or moving objects), Diffuse/Glossy with Direct/Indirect/Color toggles, Combined, Emit, Roughness, Position.

**Selected to Active**: bake from one or more selected high-poly objects onto the active low-poly. Rays are cast inward from the low-poly; use **Extrusion** and **Max Ray Distance**, or a **Cage** (an inflated copy with identical topology) for control. Without a cage rays follow normals, causing glitches at hard edges. Join many high-poly pieces first to avoid memory crashes. **Bake from Multires** bakes normals or displacement between multires levels.

Polycount's workflow adds: block out and test in game first; triangulate the low-poly before baking so the triangulation matches the engine; split UVs at hard edges; use enough padding; explode overlapping parts apart (same offset on high and low) to avoid parts capturing each other, then move them back; test bakes at low settings first.

## Application to Smash Universe
**When to bake normals**: rarely. Most SMASH props are low-poly hard surface with bevels; normal maps add memory and seam risk for little gain at gameplay distance. Worth it for: carved knotwork on Mjolnir's faces, chainmail on OG Thor's pieces, stone carving on arena landmarks seen close in cutscenes.

**AO**: almost always, for the hand-painted colour composite ([Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md)).

**Procedure**
1. Low-poly finished, UV'd with padding, triangulated (Triangulate modifier applied or set to keep custom normals).
2. High-poly (if any) aligned on top; same pivot.
3. Explode overlapping parts by a fixed offset (keyframe or script it so it reverses).
4. Image: 512 or 1024, 32-bit float for normals if possible, non-colour data for normal maps.
5. Bake AO (samples 64 to 128), margin per padding table.
6. Bake Normal, Tangent space, Selected to Active, cage or extrusion tuned on a test bake.
7. Save as PNG. Roblox needs OpenGL convention (green up), which is Blender's default ([Normal maps on Roblox](41%20Normal%20maps%20on%20Roblox.md)).
8. Check in a viewport with a matcap and in a Studio scratch import.

## Failure checklist
- [ ] Bake target image node not active, so the bake writes to the wrong image.
- [ ] Normal map saved as sRGB colour data.
- [ ] Low-poly not triangulated before baking.
- [ ] Overlapping parts baked unexploded (shadows of neighbours captured).
- [ ] Margin zero.
- [ ] Baked cast shadows into a moving prop's colour map.

## Sources
- [official] Blender manual, Render Baking, https://docs.blender.org/manual/en/latest/render/cycles/baking.html (bundled copy). Read in full: setup, types, normal space, selected-to-active, cage.
- [community wiki] Polycount, Texture Baking, http://wiki.polycount.com/wiki/Texture_Baking. Read the workflow section in full.
- [community wiki] Polycount, Polygon Count (triangulate before baking), http://wiki.polycount.com/wiki/Polygon_Count. Read.
- [lead] 80.lv, Paauwe and Rodrigues baked in Marmoset with cages; Shedu baked AO and curvature in 3D Coat. URLs in note 67. Read via fetch.

## Evidence limits
No bake was run for this note. Sample counts are typical values, not tuned.

## Next exercise
Bake AO for the Mjolnir blockout at 512 with 8 px margin and inspect seams at gameplay distance in a scratch Studio import.

Related: [Track O index](INDEX.md) · [Normal maps on Roblox](41%20Normal%20maps%20on%20Roblox.md) · [Automated bake and composite pipeline](71%20Automated%20bake%20and%20composite%20pipeline.md) · [A normal-map handoff needs UV and orientation evidence](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/09%20A%20normal-map%20handoff%20needs%20UV%20and%20orientation%20evidence.md)

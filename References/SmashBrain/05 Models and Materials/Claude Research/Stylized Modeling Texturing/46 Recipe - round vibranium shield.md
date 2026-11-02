---
title: Recipe - round vibranium shield
tags: [research, claude-campaign, track-o, recipe, shield, captain-america, blender]
date: 2026-10-25
---
# Recipe - round vibranium shield

## Purpose
Build a stylised round shield (Captain America's, or any concentric-ring shield) that reads as concentric rings and a star from gameplay distance, spins cleanly when thrown, and avoids the "blank shield face" failure the owner flagged on 2026-10-25.

## Mechanism
The shield is a shallow dish (convex front, concave back) with concentric bands (red, white, red, blue centre disc) and a five-pointed star. Its identity read is the ring pattern plus the star; the silhouette from 3/4 is an ellipse with a thin rim. The two construction choices:
1. **Raised geometry bands** (each ring a slightly proud mesh piece): strong light catch on ring edges, more triangles, possibly one mesh per colour.
2. **One dish mesh with a painted or palette texture**: cheapest, one draw call; ring edges need painted highlight lines or tiny bevel steps in geometry to catch light.

A good stylised compromise: one mesh with small geometric steps at ring boundaries (0.01 to 0.02 stud) plus palette-atlas colours. The steps give real edge highlights; the atlas gives one draw call.

The owner rejected a "blank shield face" on the heater shield (2026-10-25). The lesson applies here: the front pattern is the identity; never leave it to a flat colour.

## Application to Smash Universe
**Reference**: front view (ring proportions as fractions of the radius), side view (dish depth, rim thickness).

**Build**:
1. Profile curve in the XZ plane: rim lip, ring steps, centre; revolve with `lathe()` at 48 segments (large silhouette curve). Diameter about 2.3 to 2.7 studs, dish depth about 8 to 12% of the diameter, rim lip 0.06 to 0.1 stud thick.
2. Back: concave, with a strap mesh (two leather straps, buckles) as a separate leather-material object or atlas cell.
3. Star: 2D star outline (`star()` helper), extruded 0.02 to 0.03 stud, conformed to the dish curve (project or shrinkwrap), lightly beveled. Join into the dish if using an atlas.
4. Origin at the geometric centre (thrown prop) ([Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md)).
5. Bevel ring steps (1 segment), smooth by angle 30°, weighted normals.
6. Budget about 2,000 to 3,500 tris.
7. UV: planar projection from the front for the face (rings become concentric circles in UV, easy to paint), separate island for the back. Or palette atlas cells per band.
8. Texture: paint metal is non-metal paint (metalness 0, roughness 0.45 to 0.55) with scratches and worn edges showing metal (metalness 1, lower roughness) in a roughness/metal map if using SurfaceAppearance. Keep saturation highest on the star and centre.
9. Validate: front view must show rings and star at 64 px; 3/4 shows rim thickness; spinning test (rotate 360° in Blender at 12 fps) shows no wobble from an off-centre origin.

**Skins**: one greyscale ring/star map with TintMask lets colourways (stealth, gold, WWII) come from `SurfaceAppearance.Color` ([SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md)).

## Failure checklist
- [ ] Rings painted only, no edge catch, looks like a sticker.
- [ ] Origin off-centre, so throws wobble.
- [ ] Star flat on a curved dish (floats at edges).
- [ ] Blank or under-detailed face.
- [ ] Single-sided dish with no back.

## Sources
- [vault] Owner preferences 2026-10-25 (blank shield face rejected; OG Cap uses only the heater shield). Read.
- [vault] Blender/props_lib.py (`lathe`, `star`). Read signatures.
- Method sources per linked notes.

## Evidence limits
Recipe values are proposals; no shield was built for this note. The base VibraniumShield116Held was not measured.

## Next exercise
Lathe the profile and render front/3/4 silhouettes alongside the existing shield captured from Studio.

Related: [Track O index](INDEX.md) · [Recipe - heater shield](47%20Recipe%20-%20heater%20shield.md) · [Palette atlas texturing](37%20Palette%20atlas%20texturing.md) · [Symmetry and mirroring workflow](27%20Symmetry%20and%20mirroring%20workflow.md)

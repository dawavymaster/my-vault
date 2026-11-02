---
title: Smoothing and custom normals through import
tags: [research, claude-campaign, track-o, blender, normals, shading, experiment]
date: 2026-10-25
---
# Smoothing and custom normals through import

## Purpose
Know which shading information survives the trip from Blender to Studio, so the owner's "smooth, never faceted" rule and crisp hard edges both hold in game.

## Mechanism
A mesh's lighting depends on vertex normals. Blender can store three kinds of shading intent:
- **Face smooth/flat flags** (Shade Smooth, Shade Flat).
- **Sharp edges**, usually from Smooth by Angle (a geometry-nodes modifier in recent Blender, added by `bpy.ops.object.shade_auto_smooth`) or marked by hand.
- **Custom split normals**, written by Weighted Normal, Bevel's Harden Normals, or Normal Edit modifiers.

FBX can carry these as face flags, edge flags, smoothing groups, or the final per-corner normals ("Normals Only"). Polycount's VertexNormal page warns that some engines don't import edited vertex normals, and the only way to know is a quick test. A DevForum lead claims Roblox "ignores custom normals a lot of the time" unless transforms are clean; treat that as unverified.

What the vault knows: SMASH exports with `mesh_smooth_type='FACE'` in almost every job, and the owner's 2026-10-11 rule asks for that, after faceted Kahndaq props were rejected. The shared `props_lib.smooth()` applies Smooth by Angle and then applies modifiers, so the sharp edges become real split vertices in the exported geometry. Split vertices survive any importer because they are geometry, not metadata. That is the safest way to keep hard edges.

## Application to Smash Universe
Rules until the test below is done:
1. **Curved organics** (jars, leaves, capes, hammer handles): Shade Smooth with enough segments. No sharp edges.
2. **Hard surface** (hammer head, shield rim, crate edges): bevel the edge (1 to 3 segments), then smooth by angle around 30 to 35°, then apply. The bevel catches light; the smoothing keeps faces flat. See [Bevels for stylised hard surface](22%20Bevels%20for%20stylised%20hard%20surface.md).
3. **Weighted normals**: useful, but only if Studio keeps them. Until proven, don't rely on them as the sole fix for shading gradients across large flat faces; also add supporting bevels.
4. Apply all transforms before export. Negative scale flips normals.

**Test (scratch place)**: one beveled cube exported four ways: Face smoothing; Normals Only; Normals Only with a Weighted Normal modifier applied; Smooth by Angle applied with Face. Import all; light them with a single directional light at a grazing angle; capture. If the weighted version shows flat, evenly lit faces and the plain Face version shows a gradient across the large faces, Studio honours custom normals.

## Failure checklist
- [ ] Faceted curves: Shade Flat left on, or too few segments.
- [ ] Smudged dark gradients across a flat face (normals averaged across a hard corner with no bevel).
- [ ] Hard edges defined only as metadata that the importer dropped.
- [ ] Negative scale or unapplied rotation flipping normals.
- [ ] Judged shading in Blender's Solid view instead of a Studio capture.

## Sources
- [official] Blender manual, FBX add-on smoothing options, https://docs.blender.org/manual/en/latest/addons/import_export/scene_fbx.html (bundled copy). Read.
- [official] Blender manual, Smooth by Angle modifier, https://docs.blender.org/manual/en/latest/modeling/modifiers/normals/smooth_by_angle.html, and Weighted Normal modifier, https://docs.blender.org/manual/en/latest/modeling/modifiers/normals/weighted_normal.html (bundled copies). Read in full.
- [community wiki] Polycount, VertexNormal, http://wiki.polycount.com/wiki/VertexNormal. Read: engines may ignore edited normals; seams between separate meshes.
- [lead] DevForum, "Animation Inverting Mesh Normals", https://devforum.roblox.com/t/animation-inverting-mesh-normals/4059835. Seen as a search summary only.
- [vault] Owner preferences 2026-10-11 (smooth rule), Blender/props_lib.py `smooth()`, export survey in note 13. Read.

## Evidence limits
Whether Studio preserves custom normals is untested here. All advice is conservative until the four-way test is run.

## Next exercise
Run the four-way cube test and record the result in this note and in Workflows/Blender pipeline.md.

Related: [Track O index](INDEX.md) · [Weighted and hardened normals](23%20Weighted%20and%20hardened%20normals.md) · [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md) · [Segment counts and curvature budget](25%20Segment%20counts%20and%20curvature%20budget.md)

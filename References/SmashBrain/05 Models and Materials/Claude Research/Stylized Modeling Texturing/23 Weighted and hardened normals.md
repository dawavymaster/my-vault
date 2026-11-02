---
title: Weighted and hardened normals
tags: [research, claude-campaign, track-o, modeling, normals, shading, blender]
date: 2026-10-25
---
# Weighted and hardened normals

## Purpose
Explain face-weighted normals (FWN), the main trick for clean low-poly hard-surface shading without normal maps, and how to use it safely given the open question about Roblox import.

## Mechanism
A vertex normal is normally the average of its surrounding face normals. On a beveled box, the big flat faces and the thin bevel faces get averaged together, so the shading gradient smears across the big faces and they look bent or dirty.

Face-weighted normals fix this by weighting the average by face area (or corner angle, or both). The large faces dominate, so their vertex normals point straight out and they shade flat; the small bevel faces absorb all the curvature. Polycount describes the result: shading blended across the small bevel faces rather than the whole model.

Blender's Weighted Normal modifier:
- **Weighting Mode**: Face Area, Corner Angle, or both.
- **Weight**: 50 weights all faces equally; above 50 favours large faces more strongly.
- **Threshold**: treats nearly equal areas as equal.
- **Keep Sharp**: respects sharp edges.
- **Face Influence**: uses face strengths set by the Bevel modifier's Face Strength option (weak, medium, strong), so bevel faces can be marked weak and main faces strong.

The Bevel modifier's **Harden Normals** option does a similar job directly on the bevel: neighbouring faces stay flat and the bevel shades into them.

Both write **custom split normals**. They are stored data, not geometry. If an engine ignores custom normals, the effect disappears.

## Application to Smash Universe
- `props_lib.weighted()` applies a Weighted Normal modifier (weight 50, keep sharp) and `hard()` chains bevel, smooth-by-angle and weighted. Note weight 50 means uniform weighting, which is the mildest setting; for FWN behaviour try Face Area with weight 70 to 100 plus Face Influence.
- Most SMASH exports use `mesh_smooth_type='FACE'`. Whether Face-mode FBX carries the custom normals, and whether Studio keeps them, is untested ([Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md)).
- Safe default until tested: bevel (gives split geometry) + smooth by angle + weighted normals. If Studio drops the custom normals, the bevel alone still gives an acceptable result.
- Apply modifiers before export (the exporter can also use evaluated meshes with `use_mesh_modifiers=True`).
- Don't join meshes after applying weighted normals without checking: joining can reset or skew custom normals in some tools (Polycount notes this for 3ds Max; check in Blender).

## Failure checklist
- [ ] FWN used with no bevels, so big faces flatten but corners look razor-faceted.
- [ ] Weight left at 50 and assumed to be "face weighted".
- [ ] Custom normals relied on without the import test.
- [ ] Transforms applied after the normals were set, rotating them wrongly.
- [ ] Mesh edited (vertices moved) after applying, invalidating the normals.

## Sources
- [community wiki] Polycount, Face weighted normals, http://wiki.polycount.com/wiki/Face_weighted_normals. Read in full.
- [community wiki] Polycount, VertexNormal, http://wiki.polycount.com/wiki/VertexNormal. Read: engine support caveat, fragile normals.
- [official] Blender manual, Weighted Normal modifier, https://docs.blender.org/manual/en/latest/modeling/modifiers/normals/weighted_normal.html, and Bevel modifier Shading section (bundled copies). Read in full.
- [vault] Blender/props_lib.py `weighted()`, `hard()`. Read.

## Evidence limits
No Studio test of custom normals. Recommended weight values are starting points.

## Next exercise
As part of the four-way cube test in note 17, add a fifth export with Face Area weighting at weight 100 and Face Influence on.

Related: [Track O index](INDEX.md) · [Bevels for stylised hard surface](22%20Bevels%20for%20stylised%20hard%20surface.md) · [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md) · [Topology for static MeshParts](24%20Topology%20for%20static%20MeshParts.md)

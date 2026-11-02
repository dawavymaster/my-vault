---
title: Bevels for stylised hard surface
tags: [research, claude-campaign, track-o, modeling, bevel, hard-surface, blender]
date: 2026-10-25
---
# Bevels for stylised hard surface

## Purpose
Use bevels deliberately: sized to the object and camera, limited to the edges that need them, and cheap in triangles.

## Mechanism
Real objects have no perfectly sharp edges. A bevel adds a narrow face along an edge that catches light, which makes the form readable and expensive-looking. Rodrigues (80.lv) avoids perfectly sharp edges and varies them slightly so surfaces catch light naturally. Polycount notes the cost side: bevels plus face-weighted normals give clean shading, but long thin bevel triangles can hurt rendering performance.

Blender's Bevel modifier controls:
- **Width** and **Width Type** (Offset, Width, Depth, Percent, Absolute).
- **Segments**: 1 is a chamfer, 2 or 3 give a rounded edge.
- **Limit Method**: Angle (bevel only edges sharper than the threshold), Weight (per-edge bevel weight attribute), Vertex Group, or None.
- **Profile** (superellipse shape, or custom).
- **Clamp Overlap**: stops bevels crossing each other.
- **Miter Outer/Inner**: Sharp, Patch or Arc, for where beveled edges meet.
- **Harden Normals**: keeps neighbouring flat faces flat while the bevel shades smoothly (creates custom normals).
- **Face Strength**: tags faces for a following Weighted Normal modifier.

The project's `props_lib.hard()` already chains an angle-limited bevel (Arc miters) with smooth-by-angle and weighted normals, and applies them.

## Application to Smash Universe
**Bevel width rules** (original guidelines):
- Width about 2 to 4% of the object's smallest major dimension. Mjolnir's head (about 0.7 stud tall): 0.015 to 0.03 stud. A 12-stud wall block: 0.08 to 0.15 stud.
- At the gameplay camera, a bevel narrower than about one screen pixel does nothing. Wider, softer bevels suit the chunky stylised look and SMASH's "smooth, never faceted" rule better than razor edges.
- Segments: 1 for distant or small props, 2 for hero props, 3 only on large curved edges seen close in cutscenes.
- Limit by Angle at 30 to 35° for most props. Use bevel weights when only specific edges should soften (a sword's spine but not its edge).

**Triangle cost**: a beveled box with 2 segments on all 12 edges goes from 12 to roughly 100 triangles. Fine for a hero prop; multiply by hundreds for clutter and it adds up. The community optimisation guide used an 80-tri beveled cube reused everywhere; reuse is what made it cheap.

**Order**: blockout, secondary shapes, apply scale, then bevel. Unapplied scale distorts bevel widths.

## Failure checklist
- [ ] Bevel applied before scale was applied.
- [ ] Every edge beveled, including edges between coplanar faces.
- [ ] Overlapping bevels creating spikes (Clamp Overlap off).
- [ ] Hairline bevels invisible in game but costing triangles.
- [ ] Long thin sliver triangles on large faces after beveling.

## Sources
- [official] Blender manual, Bevel modifier, https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html (bundled copy). Read in full.
- [community wiki] Polycount, Face weighted normals, http://wiki.polycount.com/wiki/Face_weighted_normals. Read.
- [official] Roblox, Box modeling (bevel 6 segments, Clamp Overlap), https://create.roblox.com/docs/art/accessories/creating-rigid/modeling-setup. Read.
- [lead] 80.lv, Rodrigues coffin interview, https://80.lv/articles/how-to-turn-the-concept-of-a-coffin-into-a-stylized-and-detailed-3d-prop. Read via fetch.
- [lead] DevForum, Real World Building and Scripting Optimization, https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146. Read via fetch summary.
- [vault] Blender/props_lib.py `bevel()` and `hard()`. Read.

## Evidence limits
Width percentages are heuristics; they were not validated with Studio captures.

## Next exercise
Render one hammer head with bevel widths of 1%, 3% and 6% of its height from the gameplay camera and pick the one that reads best.

Related: [Track O index](INDEX.md) · [Weighted and hardened normals](23%20Weighted%20and%20hardened%20normals.md) · [Topology for static MeshParts](24%20Topology%20for%20static%20MeshParts.md) · [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md)

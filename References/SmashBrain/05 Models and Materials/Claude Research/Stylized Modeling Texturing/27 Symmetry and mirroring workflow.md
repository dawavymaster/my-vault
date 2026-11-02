---
title: Symmetry and mirroring workflow
tags: [research, claude-campaign, track-o, modeling, mirror, uv, blender]
date: 2026-10-25
---
# Symmetry and mirroring workflow

## Purpose
Use symmetry to halve modelling and texturing work without creating mirror artefacts, seams or the wrong handedness in Studio.

## Mechanism
**Mirror modifier**: model one half; the modifier generates the other across an axis, with Clipping (vertices at the centre can't cross) and Merge (centre vertices weld). Roblox's box-modelling staff article finishes its chest with a Mirror modifier on X using Bisect and Flip, then applies it.

**Mirrored UVs**: overlapping UVs are allowed on Roblox, so both halves can share the same texture space, doubling texel density. The costs:
- Text, emblems and any asymmetric marks appear reversed on one side. SMASH uses no text in textures (moderation rule), but asymmetric emblems still matter.
- For baking, Polycount's workflow says to triangulate before mirroring, duplicate parts that reuse UVs so the overlap is exact, and offset mirrored UV shells out of the 0 to 1 square by a whole unit during the bake so they don't double-bake, then move them back. On Roblox they must be back inside 0 to 1 before export.
- Normal maps on mirrored halves can show a seam at the centre line; keep it where it is hidden (the underside, a groove).

**Mirroring versus rotation in Studio**: a mirrored export (one axis negated) flips handedness and normals; a 180° turn does not. Track F's checklist covers telling them apart.

Paauwe (80.lv) mirrored only non-focal parts of his sword (hilt and grip) and kept focal parts unique. Good rule.

## Application to Smash Universe
- Symmetric props (Mjolnir head, round shield, batarang, belt): model half or a quarter with Mirror, apply before export.
- Mirror UVs on plain symmetric regions (shield rings, hammer faces). Keep focal or asymmetric details unique: OG Cap's heater-shield star, the GL lantern emblem, any wear story (a dent on one side only looks deliberate; the same dent on both sides looks copied).
- R6 limbs: left and right arms are separate parts, so skin pieces for both sides are usually mirrored copies. Mirror the object data, then recalc normals, then check handedness on an asymmetric marker.
- Never leave a negative scale on an object to "mirror" it. Apply scale, recalculate normals outside.

## Failure checklist
- [ ] Negative scale left on a mirrored copy, so faces vanish in Studio.
- [ ] Mirrored UVs on an emblem with a direction (arrow, lightning bolt), so one side points the wrong way.
- [ ] Mirror seam running across a visible face with a normal map.
- [ ] Symmetric wear details that look copy-pasted.
- [ ] Mirror modifier not applied, so the exporter writes only half (if modifiers are not evaluated).

## Sources
- [official] Roblox DevForum staff article, Modeling 101 in Blender: Box Modeling, https://devforum.roblox.com/t/modeling-101-in-blender-box-modeling/2963814. Read via fetch: Mirror modifier with Bisect and Flip.
- [official] Roblox, Texture specifications (overlapping UVs allowed), https://create.roblox.com/docs/art/modeling/texture-specifications. Read.
- [community wiki] Polycount, Texture Baking (triangulate before mirroring, offset mirrored UVs), http://wiki.polycount.com/wiki/Texture_Baking. Read.
- [lead] 80.lv, Paauwe Warhammer sword, https://80.lv/articles/recreating-a-warhammer-weapon-in-hand-painted-style-001agt-002mrs-004adk. Read via fetch.
- [vault] F 32 Import and orientation sanity checks (rotation versus mirror). Read.

## Evidence limits
Standard practice; no SMASH-specific test performed.

## Next exercise
Model the round shield as a quarter with two Mirror modifiers and stacked UVs, bake an AO map, and check the seams at gameplay and cutscene distance.

Related: [Track O index](INDEX.md) · [UV unwrapping for stylised props](30%20UV%20unwrapping%20for%20stylised%20props.md) · [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md) · [Recipe - round vibranium shield](46%20Recipe%20-%20round%20vibranium%20shield.md)

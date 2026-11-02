---
title: Pivots and origins by asset type
tags: [research, claude-campaign, track-o, blender, pivots, modular, props]
date: 2026-10-25
---
# Pivots and origins by asset type

## Purpose
Choose where each asset's origin goes in Blender so it snaps, welds and rotates correctly in Studio without manual offset fixes.

## Mechanism
Every object in Studio moves and rotates around its pivot. Roblox's modular guide shows the failure: two 10 x 10 x 1 panels with centre pivots snap edge to edge at 5-stud steps until one is rotated, after which its effective width is 1 stud and every step overlaps by half a stud. Consistent, deliberate pivots fix this.

Roblox's curriculum rules:
- **Modular pieces**: one consistent pivot per kit, usually the forward-most lower corner, or a logical attach point (balconies, cornices).
- **Props**: a logical pivot for where they get placed: a fire extinguisher's pivot on its back so it sits on walls, a crate's on its bottom so it sits on floors.
- Moving several pieces at once averages their pivots, which breaks snapping; move one at a time.

In the importer, Use Imported Pivot keeps the Blender origin; Set Pivot to Scene Origin moves the Model's pivot to the scene origin. Reimport can also anchor on a chosen MeshPart's pivot.

The Studio Mastery campaign already makes the general point that pivots are part of the model contract ([04 Import pivots are part of the model contract](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md)). This note gives per-type positions for SMASH.

## Application to Smash Universe
| Asset | Origin | Why |
|---|---|---|
| Held weapon (Mjolnir, sword, gadget) | Centre of the grip, where the R6 hand's closed fist would be; +Y along the handle toward the head/blade | Weld C0 becomes simple; spins in cutscenes rotate around the hand |
| Thrown weapon (Cap's round shield, batarang) | Geometric centre of mass | Spins and ricochets rotate around the centre |
| Arm-mounted shield (heater) | Strap centre on the back | Matches the forearm weld; the Skins327 build uses a mount matrix instead, which works but hides the intent |
| Skin piece (belt, boot cuff, emblem) | Centre of the R6 bone it welds to, or record the offset in the manifest | The Skin module applies per-bone offsets |
| Cape | Top centre of the cape where it meets the shoulders | Hinges correctly for any cape sway |
| Floor prop (crate, barrel, statue) | Bottom centre | Sits on any floor height |
| Wall prop (lamp, sign frame, vent) | Back centre | Sits on any wall |
| Modular wall/floor | Forward-most lower corner, kit-wide | Grid snapping |
| Map pieces exported in world space | World origin, exported in place | Pipeline convention for maps |

In Blender: set the 3D cursor to the intended point, then Object > Set Origin > Origin to 3D Cursor (`bpy.ops.object.origin_set(type='ORIGIN_CURSOR')`). Apply rotation and scale afterwards so the mesh data, not the transform, carries orientation.

## Failure checklist
- [ ] Hammer pivot at the head centre, so it orbits the hand when swung.
- [ ] Modular pieces with mixed pivot conventions.
- [ ] Pivot set, then rotation left unapplied.
- [ ] Offsets measured before the per-mesh yaw fix (see F 32).
- [ ] Moved a multi-select of kit pieces and broke snapping.

## Sources
- [official] Roblox, Assemble modular environments, https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments. Read in full.
- [official] Roblox, Develop polished assets, https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets. Read: prop pivots (extinguisher, crate), kit pivots.
- [official] Roblox, Importer and Reimport pages (pivot options). Read.
- [official] Blender API, `bpy.ops.object.origin_set`, `transform_apply` (bundled copy). Read signatures.

## Evidence limits
The grip-centre convention is proposed; existing SMASH weapons may use other conventions that their code depends on. Check before changing any shipped asset.

## Next exercise
List the pivot of each existing held weapon (MjolnirHeld133, VibraniumShield116Held) in a read-only Studio pass and record it in each hero note.

Related: [Track O index](INDEX.md) · [Units scale and stud anchors](15%20Units%20scale%20and%20stud%20anchors.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md) · [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md)

---
title: Axis and yaw test matrix
tags: [research, claude-campaign, track-o, blender, fbx, orientation, experiment]
date: 2026-10-25
---
# Axis and yaw test matrix

## Purpose
Turn the long-standing "imports arrive 100x big and turned 180°" workaround into a one-session experiment with a clear outcome. Track F's [Import and orientation sanity checks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/32%20Import%20and%20orientation%20sanity%20checks.md) states the hypothesis; this note adds the full matrix, the witness asset spec and how to read results.

## Mechanism
Four variables can each rotate or scale an import:
1. **Forward axis**: `-Z` (project) versus `Z` (Roblox docs). Differ by 180° about up.
2. **bake_space_transform**: True bakes the axis change into vertices; False leaves it on object rotation. The project uses both (82 True, 14 False in current scripts). If Studio ignores object-level rotation from the FBX root, the two produce different facings.
3. **apply_scale_options**: All Local versus FBX Units Scale. Changes what the FBX header says about units, which is a plausible cause of the 100x factor (centimetre versus metre interpretation).
4. **Format**: FBX versus glTF.

Plus one Studio variable: Set Pivot to Scene Origin and Use Imported Pivot, which change where rotation happens.

## Application to Smash Universe
**Witness asset** (build once, keep in `Blender/Common/witness/`):
- An L-shaped block 4 studs tall, 2 wide, 1 deep, with a 1-stud cube stub on +X at the top.
- Separate material colours per face direction: +X red, -X dark red, +Y (Blender forward) green, -Y dark green, +Z blue, -Z dark blue.
- A raised arrow on the Blender -Y face (the face the front camera sees in Blender's Front view).
- No text in the texture (moderation rule); use shapes only.
- Origin at the base centre. Exact size known: 4 x 2 x 1 studs including the stub.

**Matrix** (8 FBX exports + 1 glTF):
| # | forward | bake_space_transform | apply_scale_options |
|---|---|---|---|
| 1 | -Z | True | FBX_SCALE_NONE |
| 2 | -Z | False | FBX_SCALE_NONE |
| 3 | -Z | True | FBX_SCALE_UNITS |
| 4 | -Z | False | FBX_SCALE_UNITS |
| 5 | Z | True | FBX_SCALE_NONE |
| 6 | Z | False | FBX_SCALE_NONE |
| 7 | Z | True | FBX_SCALE_UNITS |
| 8 | Z | False | FBX_SCALE_UNITS |
| 9 | .glb, Y Up | n/a | n/a |

**Procedure**: one importer preset for all; import each into a scratch place; for each, record Size (expect 2 x 4 x 1 in Roblox X, Y, Z order once axes are mapped), which colour faces the Studio front camera (the -Z look direction in Roblox), whether the arrow is visible from the front, and whether red is on the character's left or right (mirror check).

**Reading results**:
- The row with correct size, arrow toward the front and red on the expected side is the canonical setting. If one exists, the yaw fix and truth.json become checks rather than corrections.
- If every row is 180° off, the yaw is a Studio importer behaviour; keep the fix and document it as such.
- If sizes are 100x in some rows only, the unit header is the cause.

## Failure checklist
- [ ] Used a symmetric test object.
- [ ] Changed importer settings between rows.
- [ ] Concluded from a single row.
- [ ] Changed existing job scripts before the matrix was complete.
- [ ] Forgot the mirror check.

## Sources
- [vault] F 32 Import and orientation sanity checks (hypothesis); 13 Tools and Plugins/Production Guides/Importing into Studio.md (100x, per-mesh yaw). Read.
- [official] Blender API export_scene.fbx parameters, https://docs.blender.org/api/current/bpy.ops.export_scene.html (bundled copy). Read.
- [official] Roblox, Blender, https://create.roblox.com/docs/art/blender. Read: Z Forward, Y Up, FBX Unit Scale, importer World Forward Front.
- [vault] Grep of export calls under `Blender/` (counts recorded in note 13). Performed.

## Evidence limits
This is a test design; nothing has been run. Roblox axis naming (which face is "front" for a MeshPart) should be confirmed by the first row's capture rather than assumed.

## Next exercise
Run the matrix (about 30 minutes with the owner's Studio) and paste the table of results here and into Workflows/Importing into Studio.md.

Related: [Track O index](INDEX.md) · [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md) · [glTF as an FBX alternative](12%20glTF%20as%20an%20FBX%20alternative.md) · [Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md)

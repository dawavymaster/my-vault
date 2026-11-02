---
title: "Import and orientation sanity checks"
tags: [research, claude-campaign, track-f, import, blender, fbx, orientation, checklist]
date: 2026-10-25
---
# Import and orientation sanity checks

Related: [Track F index](INDEX.md) · [Session failure case studies](00%20Session%20failure%20case%20studies%202026-10-25.md) · [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md)

## Purpose

To catch scale, axis, facing and mirroring errors on every Blender-to-Studio import, before the owner does. It was written after the Skins327 shield faced inward even though the 180° yaw gotcha had been in the vault since 2026-10-11.

## Mechanism

**Coordinate systems differ.** Blender is Z-up. Studio is Y-up. Roblox's own Blender guide gives **Z Forward, Y Up** and **Apply Scalings: FBX Unit Scale** for export, with World Forward Front and World Up Top in the Studio importer ([Roblox Blender docs](https://create.roblox.com/docs/art/blender)). This project's pipeline exports with `axis_forward='-Z'`, `axis_up='Y'` ([Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)). Forward -Z and forward Z differ by exactly a 180° turn about the up axis. That is a plausible explanation for the per-mesh 180° yaw the importer applies in this project. The explanation is unverified: it should be tested once with a labelled test asset. Until then, the empirical rule in [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) stands: rotate every MeshPart `CFrame * CFrame.Angles(0, math.pi, 0)` about its own centre.

**Rotation and mirroring are different errors.** A 180° yaw is a rotation. The piece is intact but faces the wrong way, which is what happened to the shield. A real mirror (one axis negated) flips handedness: text reads backwards, a left glove becomes a right glove, and normals may invert so faces vanish under Roblox's backface culling. The fix differs. A rotation needs a yaw. A mirror needs the export axes or a negative scale corrected, and the normals recalculated. Name which one you see before you fix it.

**Symmetric pieces hide both errors.** A helmet or a belt looks the same either way. Only an asymmetric piece shows the problem.

**Scale.** FBX often imports far too large unless FBX Unit Scale is applied. This project's importer brings models in at 100x and then applies `truth.json` sizes.

## The checks (READ-DO after every import)

1. **Witness asset.** Include or pick one asset that is obviously asymmetric on all three axes: an emblem with an arrow, a shield with a front pattern, or an "L" shaped test block coloured differently on +X, +Y and +Z. Never rely on symmetric pieces.
2. **Front view in Studio.** Put a camera in front of the rig and capture. The front pattern must be visible from the front. Text-free decals and emblems must not read backwards.
3. **Handedness.** The left-side part is on the character's left. A mirror swaps them, a rotation does not.
4. **Up.** The top of the piece is up. A 90° error means the Forward or Up axis is wrong in export.
5. **Scale.** Compare with a 1-stud cube and the R6 head (about 1.19 studs across, measured 2026-10-25). Sizes must match `truth.json`.
6. **Normals and culling.** Inspect from inside and outside. Missing faces mean flipped normals or single-sided sheets.
7. **Pivot and offset.** Rotating about the wrong centre moves the piece. Check that the yaw was applied per MeshPart about its own centre, and that offsets (HeadOffsets and so on) were measured after the yaw.
8. **Rig attachment.** For skin pieces, check on a fresh RosterWardrobe rig from the front, both three-quarter views and the side. This was the GL mask method that worked.
9. **Record.** Write the axis settings, the yaw used and the witness capture path in the asset note.

## Application to SMASH

- Every installer that places FBX meshes (`install_327s`, `install_326s` and future ones) should expose `YAW` as a named constant with a comment pointing to this note. The 2026-10-25 Skins327 fix did that.
- Add the witness capture to the [Helper brief](33%20Helper%20brief%20template%20for%20visual%20tasks.md) output contract for any import task.
- If the viewport is not rendering, steps 2 to 8 are not done. Report the import as unverified.
- One-time experiment (no live game needed): export the L-block with -Z forward and with Z forward, import both into a scratch place, and record which one needs the yaw. This settles the mechanism above.

## Failure checklist

- [ ] I only looked at symmetric parts.
- [ ] I called a rotation a "mirror" (or the reverse) and applied the wrong fix.
- [ ] I applied the yaw around the model's centre instead of each MeshPart's centre.
- [ ] I measured offsets before the yaw.
- [ ] I checked in Blender only.
- [ ] I did not search the vault for "yaw", "mirror" or "import" before starting.

## Sources

- [official] Roblox Creator Docs, "Blender" art guide, https://create.roblox.com/docs/art/blender. Read via a fetched summary (axes, units, FBX Unit Scale, importer World Forward and Up).
- [official] Blender manual, FBX add-on, https://docs.blender.org/manual/en/latest/addons/import_export/scene_fbx.html. Read via a search excerpt (Blender default Y forward, Z up; -Z forward, Y up for Y-up apps).
- [vault] Importing into Studio (importer quirks), Blender pipeline (export settings, normals), Timeline 2026-10-25 (GL mask yaw, Skins327 YAW=180). Read.

## Evidence limits

The -Z versus Z explanation is a hypothesis built from comparing two documented settings. It has not been tested. Current Studio importer defaults were not checked in the live dialog.

## Next exercise

Run the L-block experiment above in a scratch place and update [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) with the result, which axis setting needs the yaw and which does not.

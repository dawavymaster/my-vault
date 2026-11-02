---
title: Studio 3D Importer settings
tags: [research, claude-campaign, track-o, roblox, importer, fbx, pipeline]
date: 2026-10-25
---
# Studio 3D Importer settings

## Purpose
A reference for every Importer option that affects a Blender asset, with the setting SMASH should use and the vault's known quirks beside it.

## Mechanism
File > Import in Studio queues one or more files. Each item has a preset, creator and settings, and a preview with an object hierarchy and inspector that flags warnings (missing textures, cage mismatches). FBX creates a top-level Model with MeshParts; glTF creates a Model per glTF mesh with one MeshPart per primitive.

| Setting | Default | SMASH choice | Notes |
|---|---|---|---|
| Import Only As Model | On | On | Off imports children as separate assets |
| Upload to Roblox | On | On for final, Off for quick iteration | Off skips Toolbox and inventory upload |
| Import as Package | Off | On for shared props and kit pieces | Prevents duplicate IDs later |
| Add to Workspace | On | On | Also grants the place permission to use the asset |
| Insert Using Scene Position | Off | On for map pieces exported in world position; Off for props | Matches the pipeline's two export modes |
| Set Pivot to Scene Origin | On | Depends: Off when each prop's own pivot matters | See [Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md) |
| Use Imported Pivot (per object) | On | On | Keeps the Blender origin as the MeshPart pivot |
| Anchored | Off | On for static props and maps | Not applicable to rigs |
| World Forward / World Up | Front / Top | Front / Top | Roblox's Blender page pairs these with Z Forward, Y Up export |
| Scale Unit | Studs | Studs | Treat 1 Blender unit as 1 stud |
| Merge Meshes | Off | Off | On fuses everything into one MeshPart and one material |
| Invert Negative Faces | Off | Off; fix in Blender instead | Inverts negatively scaled faces |
| Make Double Sided (per object) | Off | Off | Costs performance |
| Ignore Vertex Colors | Off | On unless vertex colour is deliberately used | Stray vertex colours tint meshes |
| Uses Cage | Auto | Auto | Cages become WrapLayer/WrapTarget |

Presets: Studio Default, Last Imported, or saved custom presets. Saving a "SMASH prop" and a "SMASH map" preset prevents settings drift between sessions.

**Vault quirks that the docs don't mention** ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)):
- The project's imports arrive at 100x scale and with a 180° yaw per mesh; `truth.json` and a per-MeshPart yaw fix are mandatory.
- Imports fail during a playtest; use Edit mode.
- After long sessions the preview window can go blank white; save and restart, or use the second-Studio workaround.
- Embedded textures upload even when the import fails, so check textures for moderation first.

## Application to Smash Universe
Save two presets on the owner's machine (in a future session, with permission): "SMASH Prop" (Anchored on, scene position off, pivot per object, vertex colours ignored) and "SMASH Map" (scene position on). Record their exact values in the job's CONTRACT.md. The 100x scale may itself be a settings artefact; [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md) proposes the test.

## Failure checklist
- [ ] Merge Meshes on by accident, so a multi-material prop becomes one grey mesh.
- [ ] Upload on for throwaway test imports, cluttering inventory.
- [ ] Insert Using Scene Position off for a map piece, so it lands at the origin.
- [ ] Vertex colours from a Blender bake tinting the mesh.
- [ ] Importing during a playtest.

## Sources
- [official] Roblox, Importer, https://create.roblox.com/docs/studio/importer. Read in full via fetch: every setting and default, what FBX and glTF create.
- [official] Roblox, Blender, https://create.roblox.com/docs/art/blender. Read: importer World Forward Front, World Up Top, Scale Unit Stud.
- [vault] Workflows/Importing into Studio.md. Read: 100x, yaw, blank window, texture upload quirks.

## Evidence limits
Defaults were read from documentation, not from the owner's Studio build. Settings may differ by Studio version.

## Next exercise
During the next import task, screenshot the importer settings panel and add the actual defaults to this note.

Related: [Track O index](INDEX.md) · [Reimport and stable mesh names](11%20Reimport%20and%20stable%20mesh%20names.md) · [Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md) · [Export checklist](72%20Export%20checklist.md)

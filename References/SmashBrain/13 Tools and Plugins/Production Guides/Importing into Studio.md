---
title: Importing into Studio
tags: [workflow, studio, import]
date: 2026-10-10
---
# Importing into Studio

## Steps
1. Studio must be in Edit mode (no playtest running; imports fail during a playtest).
2. File > Import 3D, pick the FBX, tick Anchored. Files go into the Import Queue; press Start Import. Several files can be queued at once. Meshes and embedded textures upload to the owner's account.
3. Fix size and position with truth.json (below).
4. Move the MeshParts to where the code expects them (e.g. `ReplicatedStorage.SpiderCombat.<Hero>189Assets`, `ServerStorage.Monorail188Assets`).

## Importer quirks
- Brings models in at **100x scale** and turned **180° in yaw**.
- **The 180° yaw is per mesh, around each MeshPart's own centre (2026-10-11).** After setting Size/Position from truth.json you MUST also rotate every MeshPart `CFrame * CFrame.Angles(0, math.pi, 0)`. Skipping it mirrors every asymmetric piece in place: wall bodies swap ends with their battlements, beams/jars/door frames end up outside houses, statues face backwards (Kahndaq196 'floating, misaligned' bug). Symmetric pieces hide the error, so always eyeball an asymmetric piece. Prop instances built from a library need the same rotation per part.
- Fix: run `fbx_truth.py` in Blender to write `import/truth.json`, then a Luau snippet fetches it from the [local file server](Local%20file%20servers.md) and sets every MeshPart's true Size and Position. Skipping this made the monorail 7.6x too big (2026-10-10).
- Many cutscene and monorail scripts set `MeshPart.Size` themselves, so import scale does not matter for those.
- **SurfaceAppearance:** the importer sometimes puts the texture in a SurfaceAppearance child instead of `TextureID`. Set `TextureID` to its ColorMap and delete the child (do not delete it before copying).
- **Merge first:** use `merge_fbx.py` to bundle many files into one import. Use `split_fbx.py` when a file is too big.
- **Blank white window:** after long sessions (around 7 GB memory) the Import Preview opens blank white and never loads, even for small files. Only Ctrl+S and a full Studio restart fixes it. Grey buildings and missing textures are the same symptom.
- FBX imports upload embedded textures even when the import itself fails, so check textures for moderation before importing.
- Uploaded assets can land in "pending review" and draw black; re-upload fresh copies and swap them in.

Related: [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md), [Local file servers](Local%20file%20servers.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)
- 2026-10-13: Owner reported Batman V/G "not reworked at all" while Studio held the 238-241 code (verified: no other system intercepts Batman). Cause is almost certainly testing on a server running the old build. Before debugging "my change is missing" reports, ask the owner to Publish, then Shut Down All Servers (Creator Dashboard) or test with Play in Studio.
- 2026-10-22 (Batcave 322): **workaround for the blank Import Preview without saving or restarting.**
  1. Open a second Studio on an empty place (a minimal `.rbxlx`, launched with `RobloxStudioBeta.exe "<file>"`) and import the FBX there. The meshes and SurfaceAppearance maps upload to the owner's account.
  2. Dump each MeshPart's `MeshId` and SA map ids.
  3. In the real place, rebuild each part with `AssetService:CreateMeshPartAsync(Content.fromUri(meshId), {CollisionFidelity=Box, RenderFidelity=Automatic})` from Edit mode, then set the truth Size/CFrame (the 180° yaw still applies) and recreate the SurfaceAppearance.
  - `loadstring` works in the MCP Edit context, so build scripts can be served from localhost and run directly. Scripts: [Integration 322](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Batcave/Integration%20322.md).
  - Set `Attachment.WorldCFrame` only *after* parenting the attachment.
  - Roblox maps a Beam texture's image **Y** along the beam, so author beam strips vertically.

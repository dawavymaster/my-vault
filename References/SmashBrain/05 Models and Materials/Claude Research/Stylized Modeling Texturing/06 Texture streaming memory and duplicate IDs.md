---
title: Texture streaming, memory and duplicate asset IDs
tags: [research, claude-campaign, track-o, roblox, performance, textures, memory]
date: 2026-10-25
---
# Texture streaming, memory and duplicate asset IDs

## Purpose
Explain how Roblox loads textures and why identical-looking assets can cost twice, so imports stay cheap on phones.

## Mechanism
**Texture streaming** is automatic. The engine loads a baseline quality first, then raises each texture's resolution according to its importance (screen size, distance) within the device's memory budget. It covers MeshParts, SurfaceAppearance, Texture, Decal, MaterialVariant, Beam and ParticleEmitter textures. Two best practices from the docs matter for modelling:
- Keep texel density near uniform inside a mesh, so the engine picks a sensible resolution for the whole texture.
- Prefer separate textures over atlases unless the atlas is used by batchable parts. Asking for high resolution for one corner of an atlas streams the whole atlas at that resolution.

**Duplicate IDs.** Two imports of the same mesh or image get two asset IDs, and the engine treats them as different assets: two memory entries, no batching between them. The environmental-art curriculum shows two identical fire hydrants imported separately costing double. Packages solve this: reuse one packaged asset everywhere, and update the package when the mesh changes instead of importing a new ID. Studio also keeps a known-asset cache during a session so a repeated import can reuse an existing ID (see [Reimport and stable mesh names](11%20Reimport%20and%20stable%20mesh%20names.md)).

**Memory targets.** A community optimisation guide proposes keeping client memory under about 1.3 GB so 2 GB phones can run. Studio's emulator does not show real device memory, because Studio runs server and client together.

## Application to Smash Universe
- The project's importer path uploads embedded textures on every FBX import, even failed ones ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)). Use `strip_tex.py` and upload each texture once, then assign the shared ID in the install script. That avoids both duplicate memory and repeated moderation exposure.
- Hero props reused across skins and cutscenes (Mjolnir, Cap's shield) should be one asset, referenced everywhere. Cutscene scripts that clone from a stored template already do this. Keep it that way rather than importing a "cutscene version".
- When a palette atlas is used ([Palette atlas texturing](37%20Palette%20atlas%20texturing.md)), it is worth it only if many props share it. A small atlas (256 or smaller) keeps the streaming penalty negligible.
- Keep texel density consistent within a prop: don't give a sword's pommel four times the pixels of its blade.

## Failure checklist
- [ ] Re-imported a fixed mesh as a new asset and left the old one in other places.
- [ ] The same texture uploaded once per FBX.
- [ ] A large shared atlas where one prop needs the high-resolution corner.
- [ ] Wildly different texel density inside one UV layout.
- [ ] Judged memory from Studio's emulator.

## Sources
- [official] Roblox, Textures and decals (texture streaming section), https://create.roblox.com/docs/parts/textures-decals. Read: covered instance types, uniform texel density, atlas warning.
- [official] Roblox, Optimize your game (environmental art), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience. Read in full: duplicate textures, combining meshes, overdraw.
- [official] Roblox, Design for performance, https://create.roblox.com/docs/performance-optimization/design. Read: emulator memory caveat, packages, reuse.
- [lead] DevForum, Real World Building and Scripting Optimization, https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146. Read via fetch summary: memory target figures.

## Evidence limits
No memory measurement in SMASH. The 1.3 GB figure is from a community guide, and a reply in the thread revised the target device.

## Next exercise
On a test server with the owner, read the Developer Console memory for one arena and one cutscene, then list the ten biggest texture users.

Related: [Track O index](INDEX.md) · [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md) · [Texel density for Roblox](31%20Texel%20density%20for%20Roblox.md) · [TextureID SurfaceAppearance or MaterialVariant](05%20TextureID%20SurfaceAppearance%20or%20MaterialVariant.md)

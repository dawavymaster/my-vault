---
title: Palette atlas texturing
tags: [research, claude-campaign, track-o, texturing, atlas, draw-calls, low-poly]
date: 2026-10-25
---
# Palette atlas texturing

## Purpose
Colour a multi-colour stylised prop with one tiny texture and one MeshPart, instead of splitting it into one mesh per colour. Useful for skin pieces, gadgets and clutter.

## Mechanism
A palette atlas (also called a swatch or gradient atlas) is a small image of flat colour cells, sometimes with short gradients. Each face's UVs are scaled down and placed inside the cell of the colour it should have. The whole prop then uses one material and one texture, so it is one draw call, and recolouring means editing the swatch image.

Community tools and packs (Blender add-ons, Godot shaders, KayKit-style asset packs, Babylon and Unity forum posts) describe the same benefit: one material for many colours, versus one material and one draw call per colour in the naive approach. A small Unity student study reported fewer draw calls and steadier frame rates with an atlas. These are leads, not official engine guidance.

Roblox specifics that shape the technique:
- A MeshPart has one TextureID or one SurfaceAppearance: an atlas is the only way to get several flat colours on one MeshPart without vertex colour.
- Roblox's streaming guidance warns that a large atlas streams all at once at the resolution its most important user needs, so atlases are good only for small images or batchable parts ([Texture streaming memory and duplicate IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md)). A 64 to 256 px palette makes this negligible.
- Mipmapping blends neighbouring cells at distance, so keep each face's UVs shrunk toward the cell centre and make cells several pixels wide ([Edge padding and mip bleeding](32%20Edge%20padding%20and%20mip%20bleeding.md)).
- Vertex colours also exist in the Importer (with an Ignore Vertex Colors option). They were not tested in SMASH; the atlas is the more predictable route.

## Application to Smash Universe
**Build** (scriptable):
1. Make a 64 x 64 or 128 x 128 PNG with 8 x 8 px cells: the hero's palette plus 2 or 3 value steps per colour (shadow, base, light). No text, no shapes.
2. Assign each face group a palette index (material slots in Blender are convenient labels).
3. For each group: scale its UVs to about 40% of a cell and move them to the cell centre (bmesh loop UV edit).
4. Collapse the material slots to one material that uses the palette image. Export.

**Where it fits**
- OG Cap's heater shield: one mesh (body, stripes, chief, stars, rim) with a 5-colour palette instead of the current five-plus separate meshes ([Recipe - heater shield](47%20Recipe%20-%20heater%20shield.md)). Saves draw calls per player; costs per-piece recolour flexibility.
- Belts, pouches, boot tops, cuffs for lantern-method skins.
- Kahndaq coins, jewellery, pots: one shared palette across all clutter means everything batches.

**Where it doesn't**: props that need painted gradients, wear or baked light (use a real UV layout), or pieces the code recolours individually at runtime.

## Failure checklist
- [ ] UVs touching cell borders, so colours bleed at distance.
- [ ] Palette larger than 256 px with no reason.
- [ ] Cells too small (under 4 px).
- [ ] Code expects to recolour one sub-piece, but it's now part of a single mesh.
- [ ] Palette colours outside the hero's palette.

## Sources
- [lead] Search summary of community sources on palette atlases, including: Texture Gradient Palette, https://tenebra23.itch.io/texture-gradient-palette; Dynamic Color Palette, https://fwdotcom.itch.io/dynamic-color-palette; Babylon.js forum, https://forum.babylonjs.com/t/advice-on-using-uv-sets-for-saving-textures/37856; a student study, https://repository.polibatam.ac.id//bitstreams/1d72dc31-c5c5-4d0d-ba41-48295b2d392f/download. Read as search summaries only; pages not opened.
- [official] Roblox, Textures and decals (streaming and atlases), https://create.roblox.com/docs/parts/textures-decals. Read.
- [official] Roblox, Importer (vertex colours option), https://create.roblox.com/docs/studio/importer. Read.
- [vault] Blender/Skins327/OGCaptainAmerica/src/build.py (separate stripe meshes). Read lines 75 to 141.

## Evidence limits
The draw-call benefit on Roblox is inferred from documented batching rules and community guides; not measured in SMASH.

## Next exercise
Rebuild the heater shield as a single palette-atlas mesh in a copy of the build script, render both versions side by side, and count MeshParts.

Related: [Track O index](INDEX.md) · [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md) · [Colour palettes and saturation control](36%20Colour%20palettes%20and%20saturation%20control.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md)

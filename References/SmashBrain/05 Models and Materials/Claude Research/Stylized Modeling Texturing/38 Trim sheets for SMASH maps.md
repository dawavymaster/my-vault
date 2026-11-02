---
title: Trim sheets for SMASH maps
tags: [research, claude-campaign, track-o, texturing, trim-sheet, environment, modular]
date: 2026-10-25
---
# Trim sheets for SMASH maps

## Purpose
Use trim sheets to texture most arena architecture with a few shared texture sets, giving detail and consistency at low memory cost.

## Mechanism
A trim sheet is a texture laid out in horizontal (or vertical) strips. Each strip tiles along one axis and has its own treatment: a moulding, a plank edge, a rivet band, a worn stone lip. Models are unwrapped so their long faces line up with the right strip, and repeat along it. One texture set then serves walls, doors, frames, furniture and props.

Roblox's own showcases rely on them:
- **Beyond the Dark**: about 90% of the station's architecture used a handful of swappable trim sets. Start with an inventory of objects and materials, make a trim template first so sets can be swapped (clean metal for rusted metal), include varied treatments in one sheet so a mesh doesn't need splitting, and package the SurfaceAppearance as a material library.
- **Duvall Drive**: one wood trim set reused from picture frames to architecture; keep trims clean, because recognisable stains repeat obviously. Heavy unique wear needs a one-to-one map instead.
- **Environmental-art curriculum**: trim sheets tile on one axis; must be equal length on both axes (square); up to 1024; avoid details that only suit one object; the laser-tag kit uses six rows on one sheet across all its modular pieces and props.

Polycount groups trim sheets with multi-texturing and channel packing; it links a four-part trim tutorial series by Tim Simpson (not opened).

## Application to Smash Universe
Proposed per-arena trim sets (one 1024 SurfaceAppearance, colour + normal + roughness):
| Arena | Rows (top to bottom) |
|---|---|
| Kahndaq | Carved sandstone moulding, plain worn block edge, gold inlay band, cracked plaster, wooden beam, rope/cloth edge |
| Metropolis Crossroads | Concrete cornice, steel I-beam, window frame, brick soldier course, painted metal trim, kerb |
| Hall of Justice | Polished marble moulding, gold rail, column flute strip, panel seam, metal grille |

Rules:
- One trim per arena, plus tiling materials (MaterialVariants) for big surfaces and terrain for walkable sand.
- Keep rows generic and low in recognisable features (Duvall's stain lesson; owner asked for less patterned Kahndaq floors on 2026-10-11).
- No text, no signage, no logos in trims (moderation rule). Signs are separate decals checked individually.
- UV technique: straighten the strip-facing faces and scale them to the row height; move them along the row freely; edges of the row are where bevels land.
- Package each trim SurfaceAppearance and delete importer TextureIDs on meshes that use it, to avoid duplicate uploads.

## Failure checklist
- [ ] A distinctive crack or stain repeating every 4 studs.
- [ ] Trim rows of different widths that don't match the kit's bevel sizes.
- [ ] Text or a symbol in a trim row.
- [ ] Each wall with its own unique texture instead of the trim.
- [ ] Trim used for a hero prop that needed unique wear.

## Sources
- [official] Roblox, Beyond the Dark building architecture (Create trim sheets), https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read in full.
- [official] Roblox, Materialize the world (Duvall Drive), https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world. Read in full.
- [official] Roblox, Develop polished assets, https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets. Read in full.
- [community wiki] Polycount, MultiTexture (Trim Sheets), http://wiki.polycount.com/wiki/MultiTexture. Read.
- [vault] Owner preferences 2026-10-11 (Kahndaq ground too patterned; floors blend organically). Read.

## Evidence limits
Row lists are proposals; no trim sheet has been made for SMASH. The Simpson tutorial was not opened.

## Next exercise
Make a greybox Kahndaq trim (flat colours per row, no detail) and UV two wall pieces to it in Blender to test the layout before painting.

Related: [Track O index](INDEX.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md) · [Tileable textures and MaterialVariants](39%20Tileable%20textures%20and%20MaterialVariants.md) · [TextureID SurfaceAppearance or MaterialVariant](05%20TextureID%20SurfaceAppearance%20or%20MaterialVariant.md)

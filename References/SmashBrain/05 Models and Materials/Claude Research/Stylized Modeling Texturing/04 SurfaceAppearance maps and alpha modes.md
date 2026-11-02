---
title: SurfaceAppearance maps and alpha modes
tags: [research, claude-campaign, track-o, roblox, pbr, surfaceappearance, textures]
date: 2026-10-25
---
# SurfaceAppearance maps and alpha modes

## Purpose
Know what each SurfaceAppearance slot does and which alpha mode to pick, so stylised textures land in Studio looking the way they did in Blender.

## Mechanism
A `SurfaceAppearance` child on a MeshPart overrides its texture with up to four PBR maps plus an emissive mask. It changes shading only, never geometry, and it needs real UVs, so it does nothing on ordinary Parts.

- **ColorMap**: albedo. The docs say it should carry little or no baked lighting. That is PBR advice; a hand-painted style deliberately breaks it (see [Hand-painted versus PBR on Roblox](33%20Hand-painted%20versus%20PBR%20on%20Roblox.md)).
- **NormalMap**: OpenGL tangent space only. Flat is RGB 127, 127, 255. Seams can show, so hide them.
- **RoughnessMap**: 0 glossy, 1 matte. Studio's Fresnel can make surfaces look shinier than in Substance; the docs suggest adding about 0.1 roughness.
- **MetalnessMap**: usually 0 or 1. Studio uses the metalness workflow only. Leaving it blank means non-metal.
- **EmissiveMaskContent** with `EmissiveTint` and `EmissiveStrength`: a greyscale mask for glow. Marketplace items must keep strength between 0 and 40.

**AlphaMode** decides what the ColorMap's alpha does:
- **Overlay** (default): transparent texels show `MeshPart.Color` underneath. Good for tintable regions.
- **Transparency**: cuts holes. With `MeshPart.Transparency = 0` the cut is hard-edged and depth-correct. At 0.02 or more a soft blend is used, with weaker depth support. A value of 0.01 can behave like 0.
- **TintMask**: `SurfaceAppearance.Color` tints only where alpha is opaque. Keep colour in transparent areas and don't premultiply.
- **Opaque**: ignores alpha. Was beta when read.

**Color** multiplies the ColorMap. Near-white greyscale maps tint most strongly. Tinting costs nothing, so one greyscale map can serve many colour variants. The docs say SurfaceAppearance generally can't be changed by script at runtime, except Color tinting.

The vault records an importer quirk: textures sometimes arrive as a SurfaceAppearance instead of TextureID. The project copies the ColorMap into TextureID and removes the child ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)). That choice suits flat stylised colour. Keep the SurfaceAppearance when a normal or roughness map matters.

## Application to Smash Universe
- Skin variants: model one shield or helmet, paint a greyscale ColorMap with TintMask alpha on the recolourable panels, and make colourways with `Color`. One map, many skins.
- Lantern rings and power batteries: an emissive mask on the gem or lens is a cleaner glow than a separate Neon part. See [Emissive masks versus Neon](43%20Emissive%20masks%20versus%20Neon.md). Mesh glow is allowed for Green Lantern constructs only; other characters' glows are VFX.
- Cap's shield metal: a roughness map with scratches matters more than a normal map at gameplay distance. See [Roughness and metalness for stylised metal](42%20Roughness%20and%20metalness%20for%20stylised%20metal.md).

## Failure checklist
- [ ] DirectX normal map imported, so lighting looks inverted.
- [ ] Alpha present but mode left on Overlay, so holes show the part colour.
- [ ] Soft transparency used where a hard cut-out would do.
- [ ] Tried to swap maps from a script during a match.
- [ ] Deleted the importer's SurfaceAppearance before copying its ColorMap.

## Sources
- [official] Roblox, PBR textures, https://create.roblox.com/docs/art/modeling/surface-appearance. Read in full via fetch: map meanings, alpha modes, tinting, limits.
- [official] Roblox, SurfaceAppearance API (markdown), https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance. Read: AlphaMode transparency thresholds, Color.
- [official] Roblox, Beyond the Dark building architecture, https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read: SurfaceAppearance needs UVs, Transparency mode for alpha trims, the `_SA` naming suffix.

## Evidence limits
No SMASH asset was imported for this note. The Opaque beta status may have changed since it was read.

## Next exercise
Make a 2-colour TintMask test map for the round shield and show three colourways from one upload in a scratch place.

Related: [Track O index](INDEX.md) · [TextureID SurfaceAppearance or MaterialVariant](05%20TextureID%20SurfaceAppearance%20or%20MaterialVariant.md) · [Normal maps on Roblox](41%20Normal%20maps%20on%20Roblox.md) · [Neutral normal maps can become false surface direction](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md)

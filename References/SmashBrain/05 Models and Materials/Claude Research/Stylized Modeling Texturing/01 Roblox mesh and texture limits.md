---
title: Roblox mesh and texture limits
tags: [research, claude-campaign, track-o, roblox, meshpart, budgets, textures]
date: 2026-10-25
---
# Roblox mesh and texture limits

## Purpose
One page with the hard numbers a Blender asset must respect before it reaches Studio, separated into official platform limits and SMASH's own, stricter house budgets. Read this before any modelling job.

## Mechanism
Roblox enforces limits at import time and again at Marketplace validation. They come in three groups.

**Geometry (official, read 2026-10-25)**
- General meshes: at most 20,000 triangles per individual mesh.
- Rigid and layered avatar accessories: at most 4,000 triangles, as a single mesh.
- Geometry should be watertight, with no exposed holes or backfaces, no zero-thickness sheets, and quads preferred over n-gons while modelling. The engine only sees triangles, so count triangles, not faces.
- One material per mesh. Studio imports each Blender object as its own MeshPart, and each MeshPart carries one texture set.
- One UV set per mesh, all UVs inside the 0 to 1 square. Overlapping UVs are allowed, which is what makes mirroring and stacked trim usage legal.

**Textures (official)**
- Uploaded images: .png, .jpg, .tga or .bmp, up to 4096 x 4096.
- Recommended sizes by object scale: 256 for a 5 x 5 stud object, 512 for 10 x 10, 1024 for 20 x 20. Built-in part materials show 1024 px across an 8-stud face. The same page also says texture maps should use at most 1024 x 1024 in its UV section, which contradicts the 4K line; treat 1024 as the working ceiling unless a test proves a larger map is visibly worth it.
- Marketplace accessory textures are capped at 2048.
- PBR maps: colour RGB, normal RGB in OpenGL tangent space, roughness, metalness and emissive mask as single-channel greyscale.

**SMASH house budgets (stricter, from the vault)**
- Under 10,000 triangles per object, hero landmarks up to 20,000 ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). Skin pieces at most 10,000 each (Skins327 contract).
- 512 or 1024 px baked textures, or flat colour.
- Every curved surface reads round: 24+ segments on spheres and cylinders (owner, 2026-10-11).

The house 10k figure is not the platform limit. It is a performance and consistency budget. Keep it: a combat arena with 12 players, effects and cutscene props benefits from headroom, and Roblox's own performance guide asks teams to set a device-based triangle budget ([Design for performance](https://create.roblox.com/docs/performance-optimization/design)).

## Application to Smash Universe
- Props and weapons (Mjolnir, shields, gadgets): budget 300 to 3,000 tris. See [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md).
- Skin pieces welded to an R6 body: follow accessory-like thinking even though they are not uploaded as UGC. 4,000 tris is a sensible per-piece ceiling. The owner's lantern method keeps pieces few and thin anyway ([What earns a 3D piece](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/18%20What%20earns%20a%203D%20piece.md)).
- Map landmarks may split into several MeshParts by material. That is also how they stay under the per-mesh cap.

## Failure checklist
- [ ] Counted Blender faces instead of triangles.
- [ ] One object uses two materials, so Studio splits or drops one.
- [ ] UVs outside 0 to 1, or a second UV map left on the mesh.
- [ ] A texture larger than 1024 with no reason recorded.
- [ ] A normal map baked in DirectX (green-down) convention.
- [ ] Assumed the 10k house budget is the platform cap, or the reverse.

## Sources
- [official] Roblox, General mesh specifications, https://create.roblox.com/docs/art/modeling/specifications. Read in full via fetch: 20k triangle cap, watertight, rigging limits, cage naming.
- [official] Roblox, Texture specifications, https://create.roblox.com/docs/art/modeling/texture-specifications. Read: formats, 4096 max, size recommendations, PBR channel formats, single UV set, 0 to 1, overlapping allowed, the 1024 contradiction.
- [official] Roblox, Rigid accessory specifications, https://create.roblox.com/docs/avatar/rigid-accessories/specifications, and Layered accessory specifications, https://create.roblox.com/docs/avatar/layered-accessories/specifications. Read: 4k tris, 2048 textures.
- [lead] DevForum feature request "Increase the max triangle limit", https://devforum.roblox.com/t/increase-the-max-triangle-limit/4650221, and a 2022 thread reporting a 10k import limit, https://devforum.roblox.com/t/exceed-10000-triangle-limit/1760555. Seen as search results only; they show the cap was raised from 10k to 20k at some point. No staff announcement found.

## Evidence limits
Limits were read from documentation on 2026-10-25; none were tested by importing an oversized mesh. The 1024 versus 4096 contradiction is unresolved in the docs.

## Next exercise
Import a 19,000-tri and a 21,000-tri test mesh into a scratch place (owner present) and record the importer's message, then delete both. Update this note with the observed behaviour.

Related: [Track O index](INDEX.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md) · [Texel density for Roblox](31%20Texel%20density%20for%20Roblox.md) · [Export checklist](72%20Export%20checklist.md)

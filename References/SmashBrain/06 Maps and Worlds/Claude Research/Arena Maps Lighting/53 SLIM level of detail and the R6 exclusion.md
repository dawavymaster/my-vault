---
title: SLIM level of detail and the R6 exclusion
tags: [roblox, performance, lod, slim, streaming, r6, research, track-n]
date: 2026-10-25
---
# SLIM level of detail and the R6 exclusion

## Purpose
Explain Roblox's SLIM system, the 2025–26 replacement for legacy model LOD: what it could do for SMASH backdrops, and why SLIM *avatars* don't apply to SMASH's R6 heroes.

## Mechanism (own words)
**What SLIM is.** SLIM (Scalable Lightweight Interactive Models) cloud-transcodes Models and avatars into composite meshes with several detail levels.

**Claimed benefits**
- Distant models look more detailed than with legacy LOD.
- All parts of a model switch level together, so there's no per-part popping.
- Far fewer draw calls, triangles and less memory. The docs' avatar example drops from about 2.6 million to about 170 thousand triangles.

**Requirements**
- `StreamingEnabled`.
- The place saved to Roblox (cloud transcoding).
- Team Create enabled.

**Model SLIM**
- Set `Model.LevelOfDetail = SLIM` on **static** models: buildings, props, terrain features.
- Supported contents: Parts, MeshParts, Decals, Textures, SurfaceAppearances, unions and SpecialMeshes.
- Models changed at runtime, animated, or containing a Humanoid are excluded.
- It replaces legacy `StreamingMesh` LOD; the docs provide a batch-convert snippet.

**Rendering zones by distance**
1. Full parts.
2. Full parts, but the composite is rendered when it's more efficient.
3. Parts streamed out, composite rendered from a minimal placeholder.
4. Not rendered.

**Known issues**
- Unions may render wrongly.
- Coplanar overlapping parts can z-fight; separating them by 0.01 studs fixes it.
- UVs are regenerated, so default-material tiling can shift; SurfaceAppearance is more stable.
- First generation takes 1 to 2 minutes, and you may need to rejoin.
- Debug tint modes (LOD, DataModelState, TranscoderStatus) are available in Studio and the Developer Console.

**SLIM avatars (`Workspace.EnableSLIMAvatars`)**
- Only **R15** player characters.
- **R6 avatars, NPCs, custom proportions** and post-load changes such as Highlights or tools are excluded.

## Application to Smash Universe
1. **SLIM avatars: not applicable.** SMASH heroes are R6 rigs with game-applied costumes, which are excluded. Don't enable it expecting gains for fighters. It could help lobby crowds only if those were standard R15 avatars, and SMASH uses R6, so it's irrelevant.
2. **Model SLIM for backdrops (proposal, needs owner approval):**
   - Metropolis skyline ring, Kahndaq pyramids, rock spires and backdrop ruins, Gotham far buildings.
   - These are static, far away, and seen mostly at distance. That's the ideal SLIM case.
   - It needs streaming on, which conflicts with today's all-Persistent setup ([52](52%20Streaming%20versus%20Persistent%20under%20the%20complete-world%20rule.md)). Only the backdrop models would be non-persistent with SLIM.
3. **Risks to check visually:**
   - The owner rejected "blurry buildings". SLIM claims better far fidelity than legacy LOD, but this needs side-by-side screenshots at 200, 500 and 1000 studs before adoption.
   - Z-fighting on coplanar facade parts. The owner has already flagged Z-fighting as unacceptable (Kahndaq brief).
   - UV shifts on default materials. SMASH Blender meshes mostly use SurfaceAppearance or textures, which is safer.
4. **Destructible maps** (Kahndaq, Safehouse, Watchtower) change at runtime. Exclude their playable parts; SLIM only the static backdrop.
5. **Model size:** the streaming guide suggests keeping each model's extent small so it streams together, and splitting huge containers.

## Failure checklist
- [ ] Expecting SLIM avatar gains for R6 heroes.
- [ ] SLIM on destructible or animated models.
- [ ] Adoption without distance screenshots and owner approval.
- [ ] Coplanar overlaps left in, causing SLIM z-fighting.
- [ ] Testing in an unpublished local file (SLIM won't generate).

## Sources (what was read)
- Roblox, [SLIM](https://create.roblox.com/docs/workspace/streaming/slim): read in full (prerequisites, behaviour, model and avatar SLIM, limitations, debugging, troubleshooting).
- Roblox, [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques): model LOD guidance, SLIM avatar exclusions.
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): LOD mitigation.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (LOD disabled, owner's pop-in rejection), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md).

## Evidence limits
- SLIM wasn't tested on any SMASH asset.
- Availability across platforms is per the docs: unsupported platforms fall back to no LOD.

## Next exercise
In a published test place (not the live game), apply SLIM to a copy of the Metropolis skyline ring. Capture distance screenshots and Render Stats with and without it.

Related: [52 Streaming versus Persistent](52%20Streaming%20versus%20Persistent%20under%20the%20complete-world%20rule.md) · [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [INDEX](INDEX.md)

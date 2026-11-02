---
title: "Asset acceptance when documentation and previews disagree"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Asset acceptance when documentation and previews disagree

Roblox provides separate general, texture and importer documentation. These pages must be read in the context of the asset type. [General specifications](https://create.roblox.com/docs/art/modeling/specifications), [texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications) and [importer](https://create.roblox.com/docs/studio/importer).

During this research, official pages contained differing texture-resolution and PBR-map-count statements. SMASH should record such conflicts instead of converting one sentence into an unquestioned production limit. Use the most relevant current asset-specific guidance, then verify the actual intended import path before committing a large batch. A research note is not a substitute for an importer result.

Build an acceptance record with source version, dimensions, hierarchy, material inputs, visible-face inspection, collision intention and tested viewing distances. Keep capability, project budget and artistic preference separate. An engine-supported asset can still be unsuitable for the game's performance or style; a visually attractive Blender render can still fail the receiving pipeline.

The failure case is producing a large kit to a misunderstood limit, then discovering late that textures, rig data or pivots need a different export organization. For future validation, send one representative asset through the entire authorized pipeline before scaling production. Capture warnings and compare source versus imported appearance under controlled conditions. Record unresolved issues honestly, including checks not yet executed. This approach turns uncertainty into a small testable question and protects finished art from broad rework caused by assumptions that could have been checked early.

Related: [Discipline index](INDEX.md) · [Smooth shading cannot repair a faceted silhouette](Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md) · [Collision proxies that respect visible openings](Collision%20proxies%20that%20respect%20visible%20openings.md) · [Distance simplification that protects the silhouette](Distance%20simplification%20that%20protects%20the%20silhouette.md)

## Sources and evidence scope

- [Roblox - General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Roblox - Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Roblox - Importer](https://create.roblox.com/docs/studio/importer)

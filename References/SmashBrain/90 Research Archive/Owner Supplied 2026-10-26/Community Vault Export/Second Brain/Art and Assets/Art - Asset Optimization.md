> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, reference]
created: 2026-10-23
---
# Art - Asset Optimization

**Use this for:** keeping art cheap: triangles, textures, LOD, collisions, shadows and draw calls.

Back to [[Art and Assets Home]] · Related: Skill - Performance · Reference - Performance Checklist · e_mesh_import_fidelity_lod · j_perf_fixes_by_subsystem · Extras - Optimization

## Budgets
- **20,000 triangles max per mesh** (avatar items have their own budgets).
- Textures up to 4096² in general. Suggested sizes: 256² (about 5×5 studs), 512² (10×10), 1024² (20×20). **PBR maps max 1024²** (see the conflict note in [[Art - UV Unwrapping and PBR Texturing]]).
- Roblox may lower texture quality (downsample) when many textures render at once.

## Level of detail: RenderFidelity
| Distance from camera (Automatic) | Detail |
|---|---|
| under 250 studs | Highest |
| 250–500 studs | Medium |
| 500+ studs | Lowest |
- Don't set `RenderFidelity = Precise` on lots of meshes. It's a common cause of slow rendering.
- For whole models: turn on **instance streaming** and set `Model.LevelOfDetail = SLIM` for lightweight far-away versions. `Workspace.EnableSLIMAvatars` does the same for avatars.

## CollisionFidelity (cheapest → most expensive)
- **Box** (lowest memory) → **Hull** → **Default** (allows concave shapes) → **PreciseConvexDecomposition** (most expensive, slowest to calculate). **Tunable** adds a `CollisionPrecision` slider.
- Small anchored props → Box is generally safe. Walls → Box. Trim you might jump near → Hull. Doorways players must walk through → keep it precise enough.
- Props nobody touches: set `CanCollide`, `CanTouch` and `CanQuery` to false **and** use Box or Hull, because the collision shape is still stored in memory.
- To check: Visualization Options → **Collision fidelity**. Explorer filter `CollisionFidelity=PreciseConvexDecomposition` lists the precise ones.

## Shadows and double-sided
- `CastShadow` costs more on complex meshes. Turn it off where nobody will notice.
- `DoubleSided` renders the faces twice. Use it only where needed (e.g. foliage cards).

## Draw calls and instancing
- Copies of the same mesh with the **same mesh asset** (and the same SurfaceAppearance or texture) are drawn in **one draw call**.
- Upload each mesh **once** and duplicate it in Studio. Don't re-import a whole map, which can create duplicate mesh IDs.
- Decals, textures and particles don't batch well.
- Skinned MeshParts moving in a Model without a Humanoid force costly spatial cluster rebuilds. Roblox suggests adding a Humanoid only for meshes that need to move, then profiling.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/art/modeling/texture-specifications
- https://create.roblox.com/docs/parts/meshes
- https://create.roblox.com/docs/performance-optimization/improve
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library

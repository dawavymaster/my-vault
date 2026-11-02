> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Unions and CSG

Constructive Solid Geometry (CSG) combines parts into a single UnionOperation: union (add), negate (subtract) and intersect. Good for holes, arches and windows without leaving Studio.

- **Studio:** Model tab. Union (Ctrl+Shift+G), Negate (Ctrl+Shift+N), Intersect, Separate (Ctrl+Shift+U).
- **Runtime:** `UnionAsync` and `SubtractAsync` return a `UnionOperation`. `IntersectAsync` returns an `IntersectOperation`. Each takes the other parts, then optional collision fidelity and render fidelity. They yield. Checked 2026-10-22 on [UnionOperation](https://create.roblox.com/docs/reference/engine/classes/UnionOperation).
- **UsePartColor:** true colors the whole union from `Color` or `BrickColor`. False keeps each source part's color from before the operation. Checked 2026-10-22 on [PartOperation](https://create.roblox.com/docs/reference/engine/classes/PartOperation).
- **Fidelity:** set [[RenderFidelity and CollisionFidelity]]; default collision can be blocky or wrong for holes. Use PreciseConvexDecomposition for doorways.
- **Gotcha:** many unions with lots of triangles hurt memory and load time. For complex art, a [[MeshParts|MeshPart]] from Blender is usually better.

## Links
[[Building and Physics]] · [[BaseParts]] · [[MeshParts]] · [[RenderFidelity and CollisionFidelity]] · [[Part Count Performance]] · [[Wedges Corner Wedges and Trusses]] · [[Roblox Studio]] · [[Roblox Wiki]]

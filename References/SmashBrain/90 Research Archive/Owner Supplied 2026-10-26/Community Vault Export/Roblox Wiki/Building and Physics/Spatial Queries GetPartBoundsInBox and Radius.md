> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Spatial Queries GetPartBoundsInBox and Radius

Spatial queries return all parts inside a region. They replace old Region3 functions and are more reliable than `Touched` for hitboxes and zones.

- **GetPartBoundsInBox(cframe, size, overlapParams):** parts whose bounding boxes overlap a box. Fast, approximate.
- **GetPartBoundsInRadius(position, radius, overlapParams):** parts whose bounding boxes overlap a sphere.
- **GetPartsInPart(part, overlapParams):** exact geometry overlap with a part's real shape. Slower, precise. Prefer it over [[GetTouchingParts]].
- **OverlapParams:** `FilterDescendantsInstances` and `FilterType` still select descendants. `MaxParts` defaults to 0, which means no limit. `Tolerance` slightly grows the volume and is clamped to 0–0.05 studs. `RespectCanCollide` defaults to false. When it is true, the query uses `CanCollide` instead of `CanQuery`. `BruteForceAllSlow` ignores collision properties and checks every part. Do not use it in a live game. Checked 2026-10-22 on [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams) and [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot).
- **CanQuery:** a part with `CanQuery` false is never returned. `CanCollide` has to be false before `CanQuery` can exclude a part. See [[CanCollide CanTouch and CanQuery]].
- **Uses:** melee hitboxes, AoE damage, "which players are in this zone", placement overlap checks.
- **Tip:** dedupe hits per character: collect `part.Parent` with a Humanoid into a set.
- **Gotcha:** "Bounds" means bounding box, so rotated or thin parts can be reported when not truly touching.

```lua
local parts = workspace:GetPartBoundsInRadius(blast.Position, 12, overlap)
```

## Links
[[Building and Physics]] · [[GetTouchingParts]] · [[Raycasting with WorldRoot Raycast]] · [[RaycastParams and Filtering]] · [[Shapecasting Blockcast and Spherecast]] · [[CanCollide CanTouch and CanQuery]] · [[Humanoid Basics]] · [[Server Authority]] · [[Roblox Wiki]]

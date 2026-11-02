> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RaycastParams and Filtering

RaycastParams controls what a raycast or shapecast can hit. Build one, reuse it, and pass it as the last argument.

- **FilterDescendantsInstances:** a list of instances (and all their descendants) to filter.
- **FilterType:** `Enum.RaycastFilterType.Exclude` (ignore the list) or `Include` (only hit the list).
- **AddToFilter(inst):** append without rebuilding the table.
- **IgnoreWater:** pass through terrain water.
- **CollisionGroup:** respect a [[Collision Groups|collision group]]'s rules.
- **RespectCanCollide:** true = skip parts with CanCollide off.
- **OverlapParams** is the matching object for spatial queries (adds `MaxParts`).
- **Gotcha:** the filter list is copied when assigned; editing your Lua table afterwards does nothing. Reassign or use AddToFilter.
- **Gotcha:** parts with `CanQuery = false` are always skipped.

```lua
local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
params.FilterDescendantsInstances = {player.Character, workspace.Effects}
```

## Links
[[Building and Physics]] · [[Raycasting with WorldRoot Raycast]] · [[Shapecasting Blockcast and Spherecast]] · [[Spatial Queries GetPartBoundsInBox and Radius]] · [[Collision Groups]] · [[CanCollide CanTouch and CanQuery]] · [[Roblox Wiki]]

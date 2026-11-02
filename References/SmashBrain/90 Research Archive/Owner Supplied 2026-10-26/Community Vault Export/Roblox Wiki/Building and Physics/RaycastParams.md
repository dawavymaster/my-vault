> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RaycastParams

> [!success] Checked 2026-10-22
> [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams). `FilterType` and `FilterDescendantsInstances` are superseded. The page does not say which `IgnoreWater` value ignores water.

`RaycastParams` stores parameters for a `WorldRoot:Raycast`. Its members can be changed without creating a new object. Direction length is on [[Raycasting with WorldRoot Raycast]].

- `FilterDescendantsInstances` is an array of objects whose descendants filter candidates. The page says this property is superseded by `ExcludeInstances` and `IncludeInstances`. It publishes no maximum length for the array.
- `FilterType` decides whether that array is an exclude list or an include list. The page says this property is superseded by the same two properties. It does not name the enum items on this page.
- Those replacement lists can be used together. If an instance matches both, exclusions take priority. `IncludeInstances = nil` includes everything. `IncludeInstances = {}` includes nothing.
- `RespectCanCollide` true makes the raycast use the intersected part's `CanCollide` value in favor of its `CanQuery` value when deciding whether that part is in the result. See [[CanCollide CanTouch and CanQuery]].
- `IgnoreWater` determines whether the water material is considered when raycasting against `Terrain`. The page does not say which value ignores water.
- `CollisionGroup` is the collision group used for the raycast. Parts in groups that are set not to collide with this group are ignored. If the property is omitted, the raycast assumes the `Default` group. See [[Collision Groups]].

## Links
[[Raycasting with WorldRoot Raycast]] · [[CanCollide CanTouch and CanQuery]] · [[Collision Groups]] · [[Building and Physics]]

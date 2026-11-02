> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Raycast Params

> [!success] Checked 2026-10-22
> [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams). This page publishes no default for `FilterType`, `RespectCanCollide`, or `IgnoreWater`.

`RaycastParams` stores the parameters for a raycast. The constructor takes no arguments. A script sets the members afterward, and those members can be changed on the same object.

`FilterType` is a `RaycastFilterType`. It decides whether `FilterDescendantsInstances` is used as an exclude list or an include list. The page does not name the enum items, and it does not publish a default. The page says this property has been superseded by `ExcludeInstances` and `IncludeInstances`, which should be used for new work.

`RespectCanCollide` is a bool. If it is `true`, the raycast uses an intersected part's `CanCollide` value in favor of its `CanQuery` value when deciding whether that part is included. This page does not publish a default.

`IgnoreWater` is a bool. It determines whether the water material is considered when raycasting against `Terrain`. The page does not say which value ignores water, and it does not publish a default.

## Links

[[Overlap Params]]

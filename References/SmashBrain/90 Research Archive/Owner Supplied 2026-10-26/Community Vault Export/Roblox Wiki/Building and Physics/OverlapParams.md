> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# OverlapParams

> [!success] Checked 2026-10-22
> [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams). `FilterType` is superseded. The page publishes no default for `RespectCanCollide`, `BruteForceAllSlow`, or `Tolerance`.

`OverlapParams` stores parameters for `WorldRoot:GetPartBoundsInBox`, `WorldRoot:GetPartBoundsInRadius`, and `WorldRoot:GetPartsInPart`. Its members can be changed without creating a new object. See [[Spatial Queries GetPartBoundsInBox and Radius]].

- `MaxParts` is the maximum amount of parts the query returns. The default is `0`, which means no limit.
- `FilterType` is a `RaycastFilterType`. It decides whether `FilterDescendantsInstances` is an exclude list or an include list. The page says this property is superseded by `ExcludeInstances` and `IncludeInstances`. It does not name the enum items.
- `RespectCanCollide` true makes the query use the intersected part's `CanCollide` value in favor of its `CanQuery` value when deciding whether that part is in the result. See [[CanCollide CanTouch and CanQuery]].
- `BruteForceAllSlow`, when enabled, ignores all part collision properties and checks every part. The page says this hurts performance and should not be used in a live experience.
- `Tolerance` slightly increases the query volume. It is clamped between `0` and `0.05` studs.

## Links
[[Spatial Queries GetPartBoundsInBox and Radius]] · [[GetTouchingParts]] · [[CanCollide CanTouch and CanQuery]] · RaycastParams · [[Building and Physics]]

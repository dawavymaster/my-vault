> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Overlap Params

> [!warning] Checked 2026-10-22
> [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams). This page publishes a default only for `MaxParts`. It publishes no default for `RespectCanCollide` or `BruteForceAllSlow`. [[Spatial Queries GetPartBoundsInBox and Radius]] says `RespectCanCollide` defaults to false.

`OverlapParams` stores the parameters for a boundary query. The constructor takes no arguments. A script sets the members afterward, and those members can be changed on the same object.

`MaxParts` is a number. It is the maximum amount of parts the query returns. The page says the default value of zero (`0`) represents no limit.

`RespectCanCollide` is a bool. If it is `true`, the query uses an intersected part's `CanCollide` value in favor of its `CanQuery` value when deciding whether that part is included. This page does not publish a default. [[Spatial Queries GetPartBoundsInBox and Radius]] says the default is false. Both stay.

`BruteForceAllSlow` is a bool. This page does not publish a default. When it is enabled, the query ignores all part collision properties and checks every part. The page says that hurts performance and should not be used in a live experience.

## Links

[[Spatial Queries GetPartBoundsInBox and Radius]]

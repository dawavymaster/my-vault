> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Region3

> [!warning] Checked 2026-10-22
> [Region3](https://create.roblox.com/docs/reference/engine/datatypes/Region3) and [Region3int16](https://create.roblox.com/docs/reference/engine/datatypes/Region3int16) are not marked deprecated, and neither page names a replacement. The [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) page still marks the old region part queries deprecated.

Neither datatype page carries a Deprecated tag. `Region3` describes an axis-aligned box. `Region3.new` takes two `Vector3` corners. Swapping those corners flips the sign of the size, and a negative volume is allowed. `CFrame` is the midpoint, `(min + max) / 2`, and its rotation is always the identity. `Size` is `max - min`. Both properties are read-only. `ExpandToGrid` returns a new region aligned to a positive resolution in studs. That volume can stay the same or grow. It cannot shrink. The page says the type is commonly used with Terrain functions and with `WorldRoot:FindPartsInRegion3`. It does not name which Terrain functions, and it does not name `GetPartBoundsInBox`.

`Region3int16` is a different type. It stores `Min` and `Max` as `Vector3int16` and has no methods. The page says not to confuse it with `Region3`. A sample on that page converts the two integer corners into a `Region3`. That sample is not a replacement, and the page does not say one type supersedes the other.

The `WorldRoot` page marks `FindPartsInRegion3`, `FindPartsInRegion3WithIgnoreList`, `FindPartsInRegion3WithWhiteList`, `IsRegion3Empty`, and `IsRegion3EmptyWithIgnoreList` deprecated. Those lines say to use `GetPartBoundsInBox` with `OverlapParams` for new work. The lowercase `findPartsInRegion3` line instead says to use `FindPartsInRegion3`, which that same page has already marked deprecated. Neither datatype page publishes a size limit.

## Links
[[Spatial Queries GetPartBoundsInBox and Radius]] · [[OverlapParams]] · [[Roblox Terrain]] · [[Vector3 Math]] · [[CFrame Basics]] · [[Building and Physics]]

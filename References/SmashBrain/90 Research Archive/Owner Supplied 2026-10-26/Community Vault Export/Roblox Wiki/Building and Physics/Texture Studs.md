> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Texture Studs

> [!success] Checked 2026-10-22
> [Texture](https://create.roblox.com/docs/reference/engine/classes/Texture), [Decal](https://create.roblox.com/docs/reference/engine/classes/Decal), and [FaceInstance](https://create.roblox.com/docs/reference/engine/classes/FaceInstance). None of these pages publishes a default stud size or a default `Face`.

A `Texture` repeats an image on one face of its parent part. A `Decal` does not. The `Decal` class page has no `StudsPerTileU`, `StudsPerTileV`, `OffsetStudsU`, or `OffsetStudsV`. Those four properties are only on `Texture`. `Texture` inherits `Decal`, so it still has `Face`.

`Face` is a `NormalId` inherited from `FaceInstance`. It chooses which face of the parent `BasePart` the image uses. It saves. The pages do not name a default face.

`StudsPerTileU` is the horizontal size of one tile, in studs. `StudsPerTileV` is the vertical size. A larger value makes each tile bigger and makes it repeat less often. Resizing the part does not change that tile size. It only changes how many times the image repeats. The horizontal and vertical axes follow the parent part, so the texture turns when the part turns. The value can be very small, and it cannot be `0`. Both properties save. The page does not publish a default.

`OffsetStudsU` shifts the image along the horizontal axis, in studs. `OffsetStudsV` shifts it along the vertical axis. Both save. The page does not publish a default.

## Links
[[Textures and Decals]] · [[BaseParts]] · [[Building and Physics]]

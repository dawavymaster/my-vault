> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Model Bounds

> [!warning] Checked 2026-10-22
> [Model](https://create.roblox.com/docs/reference/engine/classes/Model). The orientation sentences do not say the same thing, and the page never says whether `CanCollide` false parts are included.

`GetBoundingBox` returns a `CFrame` for the center of a volume and a `Vector3` for its size. The page says that volume contains all `BasePart` children within the model, and that the returned pair matches what `Terrain:FillBlock` uses. The size may be inaccurate at runtime if physics constraints are acting on the parts.

`GetExtentsSize` returns only the `Vector3` size of the smallest bounding box that contains all of the `BaseParts` in the model. It does not return the position. The page says to find that position yourself. `GetModelSize` is deprecated. The page names `GetExtentsSize` as the replacement.

The page does not say whether a part with `CanCollide` false is inside either box. Do not add that filter.

## Orientation

The `GetBoundingBox` opening says the volume's orientation is the `PrimaryPart` orientation, and that it matches the selection box Studio draws when the model is selected.

The next sentence on that method, and the `GetExtentsSize` description, say the orientation matches the pivot: the pivot of the `PrimaryPart` when one is set, otherwise the model's `WorldPivot`.

Those are not the same sentence. A `PrimaryPart` pivot can differ from that part's orientation. See [[PivotTo and Model Pivots]].

`GetBoundingBox` says the parts are `BasePart` children. `GetExtentsSize` says all `BaseParts` in the model. The page does not say whether those sets are the same.

## Links
[[PivotTo and Model Pivots]] · [[Models and PrimaryPart]] · [[BaseParts]] · [[Terrain WriteVoxels and FillBlock]] · [[Building and Physics]]

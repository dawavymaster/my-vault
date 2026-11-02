> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BulkMoveTo

> [!success] Checked 2026-10-22
> [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) and [BulkMoveMode](https://create.roblox.com/docs/reference/engine/enums/BulkMoveMode).

`Workspace:BulkMoveTo(partList, cframeList, eventMode)` moves many parts in one call. Both lists are sequential arrays and must be the same length. Index `i` in the part list goes to index `i` in the CFrame list. [[WorldModel]] has the same method.

The default mode is `FireAllEvents`. `FireCFrameChanged` still fires the `CFrame` changed signal and skips `Position`, `Orientation`, and `Rotation`.

The page says to use this only when moving parts one by one is a measured bottleneck. Setting `CFrame` on a part or a welded model is fast enough for most cases.

## Links
[[WorldModel]] · [[PivotTo and Model Pivots]] · [[Weld and WeldConstraint]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# World Pivot

> [!warning] Checked 2026-10-22
> [Model.WorldPivot](https://create.roblox.com/docs/reference/engine/classes/Model#WorldPivot) and [PVInstance:GetPivot](https://create.roblox.com/docs/reference/engine/classes/PVInstance#GetPivot). The property text describes a script write as the pivot location. [PivotTo](https://create.roblox.com/docs/reference/engine/classes/PVInstance#PivotTo) says a model move transforms `WorldPivot`, and the property text says `WorldPivot` is ignored when a `PrimaryPart` is set.

`WorldPivot` is a `CFrame`. It is ReadWrite. Read and write security are both None. It does not load and it does not save. Thread safety is ReadSafe.

It is where the pivot sits when the model has no `PrimaryPart`. When a `PrimaryPart` is set, the model's pivot equals that part's pivot, and `WorldPivot` is ignored. What an unset primary part does stays on [[Primary Part]].

A new model's pivot is treated as the center of the bounding box of its contents until `WorldPivot` is set the first time. After that first set, the page says that initial behavior cannot be restored. Studio tools, `PivotTo`, and `MoveTo` set the world pivot and end the new-model behavior.

The property text does not describe a script assignment of `WorldPivot` as a move of the descendant parts. The reset sample writes `WorldPivot` to the bounding-box `CFrame` when there is no primary part, and it calls that a reset of the pivot.

`GetPivot` returns the world-space `CFrame` of the pivot. Security is None. Thread safety is Safe. The method text does not name `PrimaryPart`. The editor pivot-offset sentence says that when a model has a `PrimaryPart`, `GetPivot` aliases that part's pivot. Bounding-box orientation stays on [[Model Bounds]].

`PivotTo` moves a model by transforming `WorldPivot` by the offset the move needs. That sentence does not name the primary-part case. The property text says `WorldPivot` is ignored when a `PrimaryPart` is set. Both stay.

## Links
[[Primary Part]] · [[Model Bounds]] · [[PivotTo and Model Pivots]] · [[Building and Physics]]

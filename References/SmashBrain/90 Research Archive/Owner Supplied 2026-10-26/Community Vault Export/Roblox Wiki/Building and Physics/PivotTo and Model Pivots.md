> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PivotTo and Model Pivots

Pivots are the modern way to move Models and parts. Every PVInstance (BasePart or Model) has a pivot point, read with `GetPivot()` and moved with `PivotTo(cframe)`.

- **PivotTo:** moves the instance and its descendant PVInstances so the pivot lands on the given CFrame. A part is moved by its `CFrame`. A model is moved by `WorldPivot`. Checked 2026-10-22 on [PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance).
- **Changed:** `Position` and `Orientation` do not fire. `CFrame` does.
- **Drift:** the first `PivotTo` on a model caches the descendant offsets. Later calls on that same model do not accumulate drift between the parts.
- **Joints:** `PivotTo` does not modify joints. Editing the editor-only Origin property temporarily disables `WeldConstraints` for that move. Origin does not save, and scripts cannot use it.
- **Pivot offset:** a part's offset defaults to identity, so the pivot is the part's center. On a model, the editor Pivot Offset property appears only when a `PrimaryPart` is set, and then `GetPivot` matches that part's pivot. Scripts write `BasePart.PivotOffset`.

```lua
local clone = template:Clone()
clone:PivotTo(spawnPad.CFrame * CFrame.new(0, 3, 0))
clone.Parent = workspace
```

## Links
[[Building and Physics]] · [[Models and PrimaryPart]] · [[CFrame Basics]] · [[CFrame ToObjectSpace and ToWorldSpace]] · [[Studio Building Tools and Grid Snap]] · [[Roblox Wiki]]

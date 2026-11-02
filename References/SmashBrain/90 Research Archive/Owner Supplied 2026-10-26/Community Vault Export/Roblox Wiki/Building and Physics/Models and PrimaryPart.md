> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Models and PrimaryPart

A Model groups parts (and other instances) into one object you can move, clone and stream as a unit. `PrimaryPart` names the part that defines the model's main position.

- **Create:** select parts in Studio and press Ctrl+G; ungroup with Ctrl+U.
- **PrimaryPart:** set it to a central part (characters use HumanoidRootPart). It becomes the default pivot.
- **Useful methods:** `GetPivot()`, `PivotTo()`, `GetBoundingBox()`, `GetExtentsSize()`, `ScaleTo(n)` / `GetScale()`.
- **Streaming:** `ModelStreamingMode` (Default, Atomic, Persistent, PersistentPerPlayer) controls how it loads with StreamingEnabled.
- **Gotcha:** `SetPrimaryPartCFrame` is deprecated; use `PivotTo`.
- **Gotcha:** a Model has no physics of its own; parts still need welds to move together.

## Links
[[Building and Physics]] · [[PivotTo and Model Pivots]] · [[BaseParts]] · [[Weld and WeldConstraint]] · [[Physics Assemblies]] · StreamingEnabled · [[Roblox Wiki]]

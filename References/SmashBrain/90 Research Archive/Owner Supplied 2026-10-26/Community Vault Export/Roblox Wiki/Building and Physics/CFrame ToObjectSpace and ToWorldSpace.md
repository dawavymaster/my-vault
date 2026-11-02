> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame ToObjectSpace and ToWorldSpace

These convert between world coordinates and a CFrame's local coordinates. Use them to save an offset relative to something and re-apply it later.

- **ToObjectSpace:** `a:ToObjectSpace(b)` = `a:Inverse() * b`, i.e. "where is b, seen from a".
- **ToWorldSpace:** `a:ToWorldSpace(rel)` = `a * rel`, the reverse.
- **Points and vectors:** `PointToObjectSpace`, `PointToWorldSpace`, `VectorToObjectSpace`, `VectorToWorldSpace` (vectors ignore position).
- **Use case:** store item offsets relative to a plot base, then rebuild on any plot: `plot.CFrame * savedOffset`.
- **Use case:** "is the player in front of me?" `npc.CFrame:PointToObjectSpace(pos).Z < 0`.
- **Gotcha:** offsets saved to a DataStore must be serialised (e.g. `cf:GetComponents()`), CFrames can't be stored directly.

```lua
local offset = plot.CFrame:ToObjectSpace(item:GetPivot())
item:PivotTo(newPlot.CFrame * offset)
```

## Links
[[Building and Physics]] · [[CFrame Basics]] · [[CFrame lookAt and Angles]] · [[PivotTo and Model Pivots]] · [[Vector3 Math]] · DataStoreService · [[Roblox Wiki]]

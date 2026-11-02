> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance.new and Parent

`Instance.new(className)` creates a Roblox object; setting its `Parent` puts it into the game tree, where it can render, simulate and replicate.

- **Create:** `local part = Instance.new("Part")`. Class names are exact strings.
- **Set Parent last:** configure properties first, then parent. Parenting first causes extra replication and change events for every property set afterwards.
- The two-argument form `Instance.new("Part", parent)` is discouraged for the same reason.
- **Parent = nil** removes it from the game but keeps it in memory (can be reparented). Use `Destroy` to remove permanently ([[Instance Destroy and Cleanup]]).
- **Clone:** `template:Clone()` copies an instance and its descendants, skips descendants with `Archivable` false, and returns nil if you clone an instance that itself is not archivable. See [[Clone and Archivable]].
- **Server-created** Instances replicate to clients (in replicated containers); **client-created** ones stay local ([[Replication]]).
- **Tree navigation:** `.Parent`, `:GetChildren()`, `:GetDescendants()`, `:IsDescendantOf()`.
- `Name` is not unique; two children can share a name.

```lua
local part = Instance.new("Part")
part.Size = Vector3.new(4, 1, 4)
part.Anchored = true
part.Position = Vector3.new(0, 5, 0)
part.Parent = workspace -- last
```

## Links
[[Luau Language]] - [[Clone and Archivable]] - [[Instance Destroy and Cleanup]] - [[FindFirstChild and WaitForChild]] - [[Instance Attributes]] - [[BaseParts]] - [[Replication]] - [[Roblox Wiki]]

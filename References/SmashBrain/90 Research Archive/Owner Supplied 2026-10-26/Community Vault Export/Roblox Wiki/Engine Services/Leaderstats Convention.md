> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Leaderstats Convention

A Folder named exactly `leaderstats` parented to a Player makes the default player list show its value objects as columns.

- Children must be value objects: `IntValue`, `NumberValue`, `StringValue`.
- The name must be lowercase `leaderstats`.
- Only the first few stats fit on screen; keep it to 1 to 3 (e.g. Coins, Rebirths).
- Create it on the server in `PlayerAdded` so it replicates and clients cannot fake it.
- It is display only. Keep the real data in a server table and mirror it, so exploiters editing their copy changes nothing.
- Big numbers: use a `StringValue` with abbreviations (1.2M) if values grow huge.

```lua
Players.PlayerAdded:Connect(function(p)
  local ls = Instance.new("Folder"); ls.Name = "leaderstats"; ls.Parent = p
  local coins = Instance.new("IntValue"); coins.Name = "Coins"; coins.Parent = ls
end)
```

## Links
[[Engine Services]] - [[Players Service]] - DataStoreService - [[Server Authority]] - [[Rebirth Systems]] - [[Ordered DataStores]] - [[Roblox Wiki]]

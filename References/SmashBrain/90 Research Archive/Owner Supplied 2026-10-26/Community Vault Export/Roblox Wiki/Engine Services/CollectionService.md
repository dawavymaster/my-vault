> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CollectionService

CollectionService puts string tags on instances so one script can handle every tagged object (kill bricks, coins, doors) instead of a script inside each one.

- `CollectionService:AddTag(inst, "Tag")`, `RemoveTag`, `HasTag`, `GetTags`; also `inst:AddTag("Tag")` / `inst:HasTag("Tag")`.
- `GetTagged("Tag")` returns tagged instances that are currently in the DataModel. No order. An instance with no parent is skipped.
- `GetInstanceAddedSignal` and `GetInstanceRemovedSignal` catch later changes. Removed also fires when the instance is reparented out or destroyed.
- Adding a tag that is already there does nothing. A new tag fires the added signal.
- Client tags are not safe. The server replicates the whole set at once and overwrites them. See [[Tag Replication]].

```lua
local CS = game:GetService("CollectionService")
local function setup(part) part.Touched:Connect(onKillTouch) end
for _, p in CS:GetTagged("KillBrick") do setup(p) end
CS:GetInstanceAddedSignal("KillBrick"):Connect(setup)
```

## Links
[[Engine Services]] - [[Tag Replication]] - [[ProximityPrompts]] - StreamingEnabled - [[BaseParts]] - [[ModuleScripts]] - [[PathfindingService]] - [[Roblox Wiki]]

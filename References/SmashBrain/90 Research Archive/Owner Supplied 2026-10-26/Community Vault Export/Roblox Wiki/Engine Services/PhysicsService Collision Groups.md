> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PhysicsService Collision Groups

Collision groups decide which parts physically collide. PhysicsService registers groups and sets which pairs collide.

- `PhysicsService:RegisterCollisionGroup("Players")`.
- `PhysicsService:CollisionGroupSetCollidable("Players", "Players", false)` makes players pass through each other.
- Assign with `part.CollisionGroup = "Players"` (a string property).
- Up to 32 collision groups, including `Default`.
- Older `CreateCollisionGroup` and `SetPartCollisionGroup` are deprecated.
- You can also edit groups in Studio's Collision Groups editor.
- Character parts must be set each spawn (`CharacterAdded`, and `DescendantAdded` for accessories).
- Collision groups do not affect raycasts unless you set `RaycastParams.CollisionGroup`.

```lua
local PS = game:GetService("PhysicsService")
PS:RegisterCollisionGroup("Pets")
PS:CollisionGroupSetCollidable("Pets", "Default", false)
for _, d in petModel:GetDescendants() do if d:IsA("BasePart") then d.CollisionGroup = "Pets" end end
```

## Links
[[Engine Services]] - [[Roblox Physics]] - [[BaseParts]] - Workspace - [[Players Service]] - [[Roblox Wiki]]

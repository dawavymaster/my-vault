> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Collision Groups

Collision groups decide which sets of parts physically collide with each other. Use them when CanCollide is too blunt, e.g. players walk through each other but not through walls.

- **Register:** `PhysicsService:RegisterCollisionGroup("Players")` on the server, before use. The name cannot be `"Default"`. `CreateCollisionGroup` is deprecated. Registering scans parts, so prefer the Studio editor and avoid renaming at runtime. Checked 2026-10-22 on [PhysicsService](https://create.roblox.com/docs/reference/engine/classes/PhysicsService).
- **Rules:** `PhysicsService:CollisionGroupSetCollidable(a, b, false)` throws if either name is not registered. `CollisionGroupsAreCollidable` returns true when either group is unregistered, because the default mask collides with everything.
- **Assign:** `part.CollisionGroup = "Players"`. A part is in one group. `SetPartCollisionGroup` is deprecated. All parts start in `Default`, which cannot be renamed or deleted.
- **Editor:** Window > 3D > Collision Groups. A `WorldModel` can keep its own groups, or use Workspace groups for queries. Checked 2026-10-22 on [collisions](https://create.roblox.com/docs/workspace/collisions).
- **Limit:** `PhysicsService:GetMaxCollisionGroups()` currently returns 32, including Default.
- **Guide sample:** the collisions guide calls `workspace:RegisterCollisionGroup` and `workspace:CollisionGroupSetCollidable`. The class page documents those calls on `PhysicsService`. Both pages were current on the check date. Confirm which object your Studio build accepts.
- **Queries:** `RaycastParams.CollisionGroup` and `OverlapParams.CollisionGroup` make queries respect groups. Plugins that should match Studio selection use the group name `StudioSelectable`.
- **Terrain:** `Terrain` is a `BasePart`, so it can be assigned a collision group.
- **Gotcha:** set the group on every character part, including ones added later (use `DescendantAdded`).

```lua
for _, p in character:GetDescendants() do
    if p:IsA("BasePart") then p.CollisionGroup = "Players" end
end
```

## Links
[[Building and Physics]] · [[CanCollide CanTouch and CanQuery]] · [[NoCollisionConstraint]] · [[Collision Summaries]] · [[Roblox Physics]] · [[RaycastParams and Filtering]] · [[Humanoid Basics]] · [[Players Service]] · [[Roblox Wiki]]

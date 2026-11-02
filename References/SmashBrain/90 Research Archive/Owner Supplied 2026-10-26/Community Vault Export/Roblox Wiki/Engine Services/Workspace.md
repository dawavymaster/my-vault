> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Workspace

Workspace holds everything that exists in the 3D world: parts, models, terrain, characters and the camera. Only objects under Workspace are simulated and rendered.

- Access with the global `workspace` or `game:GetService("Workspace")`.
- Key properties: `Gravity` (default 196.2 studs/s^2), `FallenPartsDestroyHeight`, `CurrentCamera` (client), `StreamingEnabled`.
- Spatial queries: `workspace:Raycast(origin, direction, params)`, `Spherecast`, `Blockcast`, `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart`.
- `workspace:GetServerTimeNow()` gives a synced clock on server and clients.
- Gotcha: with StreamingEnabled on, clients may not have far parts; use `WaitForChild` or `Model.ModelStreamingMode`.
- Keep spare maps and templates in ServerStorage or ReplicatedStorage, not Workspace, to save memory.

```lua
local params = RaycastParams.new()
params.FilterDescendantsInstances = {character}
local hit = workspace:Raycast(origin, Vector3.new(0, -50, 0), params)
```

## Links
[[Engine Services]] - [[BaseParts]] - [[Roblox Physics]] - ServerStorage - [[PhysicsService Collision Groups]] - [[Lighting Service]] - [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Raycasting with WorldRoot Raycast

`workspace:Raycast(origin, direction, params?)` shoots an invisible line and returns the first thing it hits. It is the core of guns, ground checks, placement systems and line-of-sight.

- **Direction = length:** the ray only travels as far as the direction vector's magnitude. The class page caps that length at **15,000 studs**.
- **Result:** a `RaycastResult` with `Instance`, `Position`, `Normal`, `Material`, `Distance`, or `nil` if nothing was hit.
- **Filter:** pass [[RaycastParams and Filtering|RaycastParams]] to ignore the shooter's character, effects, etc. `CanQuery = false` skips a part.
- **Streaming:** a client ray cannot hit a part that has not streamed in. Low-detail impostor terrain and models are visual only and are not targets. See StreamingEnabled.
- **Mouse aim:** `camera:ViewportPointToRay(x, y)` gives an origin and unit direction from the screen.
- **Security:** clients can lie about hits. Re-check important rays on the server (origin near the player, target plausible).
- **Gotcha:** rays starting inside a part do not hit that part.
- A [[Shapecasting Blockcast and Spherecast|shapecast]] is capped at 1,024 studs, not 15,000.

```lua
local r = workspace:Raycast(gun.Position, gun.CFrame.LookVector * 300, params)
if r then print(r.Instance:GetFullName(), r.Position) end
```

## Links
[[Building and Physics]] · [[RaycastParams and Filtering]] · [[Shapecasting Blockcast and Spherecast]] · [[Spatial Queries GetPartBoundsInBox and Radius]] · [[Vector3 Math]] · [[Server Authority]] · [[Roblox Wiki]]

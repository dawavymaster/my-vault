> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CanCollide CanTouch and CanQuery

Three BasePart flags that control how a part interacts with physics, touch events and spatial queries. Turning off what you don't need saves performance.

- **CanCollide:** whether other parts physically bump into it. Off = things pass through.
- **CanTouch:** whether `Touched` and `TouchEnded` fire. They still fire when `CanCollide` is off, as long as `CanTouch` is on. They fire from physical movement. Setting `Position` or `CFrame` so two parts overlap does not fire them. Checked 2026-10-22 on [collisions](https://create.roblox.com/docs/workspace/collisions).
- **CanQuery:** whether raycasts and spatial queries see it. Only editable when `CanCollide = false` (colliding parts are always queryable).
- **Invisible trigger zone:** `Transparency = 1, CanCollide = false, CanTouch = true, Anchored = true`.
- **Pure decoration:** CanCollide, CanTouch and CanQuery all false. Fewer physics and query checks.
- **Gotcha:** to block players but not projectiles (or vice versa), use [[Collision Groups]] instead of toggling CanCollide.

## Links
[[Building and Physics]] · [[BaseParts]] · [[Collision Groups]] · [[NoCollisionConstraint]] · [[Raycasting with WorldRoot Raycast]] · [[Spatial Queries GetPartBoundsInBox and Radius]] · [[Part Count Performance]] · [[Roblox Wiki]]

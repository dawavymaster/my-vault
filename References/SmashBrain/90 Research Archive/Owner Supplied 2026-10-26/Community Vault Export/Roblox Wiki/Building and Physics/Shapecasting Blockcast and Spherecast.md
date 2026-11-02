> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Shapecasting Blockcast and Spherecast

Shapecasts are fat raycasts: they sweep a block, sphere or whole part along a direction and report the first hit. Good for thick projectiles and character-sized checks.

- **Blockcast(cframe, size, direction, params):** sweeps a box.
- **Spherecast(position, radius, direction, params):** sweeps a ball. Great for bullets that should not slip through gaps.
- **Shapecast(part, direction, params):** sweeps an existing part's shape.
- **Result:** same `RaycastResult` as [[Raycasting with WorldRoot Raycast|Raycast]] (`Instance`, `Position`, `Normal`, `Distance`).
- **Uses:** ground checks under wide characters, sword sweeps, "will this crate fit if I slide it".
- **Gotcha:** parts already overlapping the shape at the start are not detected. `GetPartsInPart` is the overlap test. See [[Spatial Queries GetPartBoundsInBox and Radius]].
- **Distance:** `Blockcast`, `Spherecast`, and `Shapecast` stop at **1,024 studs**. A line [[Raycasting with WorldRoot Raycast|Raycast]] can go **15,000**. The 1,024 figure is the travel distance, not a documented cap on the box size or the sphere radius.

```lua
local hit = workspace:Spherecast(muzzle.Position, 1, dir * 200, params)
```

## Links
[[Building and Physics]] · [[Raycasting with WorldRoot Raycast]] · [[RaycastParams and Filtering]] · [[Spatial Queries GetPartBoundsInBox and Radius]] · [[Vector3 Math]] · [[Roblox Wiki]]

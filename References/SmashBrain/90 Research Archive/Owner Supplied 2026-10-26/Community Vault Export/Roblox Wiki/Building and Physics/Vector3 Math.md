> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Vector3 Math

Vector3 is an immutable 3D vector used for positions, sizes, directions and velocities. Luau optimises it as a native value type, so it is cheap.

- **Create:** `Vector3.new(x, y, z)`, constants `Vector3.zero`, `Vector3.one`, `Vector3.xAxis/yAxis/zAxis`.
- **Length:** `.Magnitude`; direction: `.Unit` (gives NaN on a zero vector, so check first).
- **Distance:** `(a - b).Magnitude`.
- **Dot:** `a:Dot(b)` tells facing (positive = same side). **Cross:** `a:Cross(b)` gives a perpendicular.
- **Other:** `Lerp`, `Min`, `Max`, `Abs`, `Floor`, `Ceil`, `FuzzyEq`.
- **Gotcha:** you can't set `part.Position.X = 5`; build a new vector.
- **Tip:** Magnitude is fast enough for most loops; for big range checks prefer [[Spatial Queries GetPartBoundsInBox and Radius]].

```lua
local dir = (target - origin)
if dir.Magnitude > 0 then dir = dir.Unit end
```

## Links
[[Building and Physics]] · [[CFrame Basics]] · [[CFrame lookAt and Angles]] · [[Raycasting with WorldRoot Raycast]] · [[LinearVelocity and AngularVelocity]] · [[Luau]] · [[Roblox Wiki]]

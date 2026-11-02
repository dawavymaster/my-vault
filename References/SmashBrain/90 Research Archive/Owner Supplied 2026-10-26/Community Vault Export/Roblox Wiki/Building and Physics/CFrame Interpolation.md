> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Interpolation

> [!success] Checked 2026-10-22
> [CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame).

`cf:Lerp(goal, alpha)` returns a frame between `cf` and `goal`. Position moves in a straight line. Rotation uses spherical interpolation, so the turn keeps a constant speed along the shortest arc. `alpha` 0 returns the original frame. `alpha` 1 returns `goal`.

The page does not say what happens when `alpha` is outside 0 to 1. Do not treat values past that range as a documented overshoot.

For a one-shot turn toward a point, build the goal with [[CFrame lookAt and Angles]] and lerp toward it. For a property animation over time, TweenService already interpolates a `CFrame` property.

## Links
[[CFrame Basics]] · [[CFrame lookAt and Angles]] · TweenService · [[Building and Physics]]

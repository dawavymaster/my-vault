> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Lerp

> [!success] Checked 2026-10-22
> [CFrame:Lerp](https://create.roblox.com/docs/reference/engine/datatypes/CFrame#Lerp). `alpha` 0 returns the original `CFrame`. `alpha` 1 returns `goal`. The page does not say a value outside 0 to 1 is clamped. World space and object space stay on [[CFrame Space]].

`Lerp(goal, alpha)` returns a `CFrame` interpolated between the calling frame and `goal` by the fraction `alpha`. The position is interpolated linearly. The rotation is interpolated with spherical linear interpolation, which the page calls slerp: a constant-speed rotation along the shortest arc.

The parameter table says `alpha` is the interpolation fraction, where 0 is the original and 1 is `goal`. That matches the method text. The page does not say what a value below 0 or above 1 returns.

## Links
[[CFrame Space]] · [[CFrame Basics]] · [[Building and Physics]] · [[Roblox Wiki]]

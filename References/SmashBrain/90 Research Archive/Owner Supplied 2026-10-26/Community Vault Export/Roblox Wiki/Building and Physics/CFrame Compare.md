> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Compare

> [!success] Checked 2026-10-22
> [CFrame:FuzzyEq](https://create.roblox.com/docs/reference/engine/datatypes/CFrame#FuzzyEq). `epsilon` defaults to `0.00001` (`1e-5`). The opening requires both position and rotation to be close. The parameter table calls that a component comparison, and the same section says rotation uses an angle approximation. Lerp endpoints stay on [[CFrame Lerp]].

`FuzzyEq(other, epsilon)` returns a boolean. `other` is the `CFrame` to compare against. `epsilon` is optional. The page says a provided value should be a small positive number. It does not say what a negative value does. The default is `0.00001` (`1e-5`).

The opening says the method returns `true` when the other `CFrame` is sufficiently close in both position and rotation. `epsilon` is the tolerance for that similarity. Position is compared component by component. Rotation uses a fast approximation of the angle difference. The return line says `true` when the two `CFrame` values are within `epsilon` of each other.

The parameter table calls `epsilon` the tolerance for comparing position and rotation components. The body says the rotation test is an angle approximation, not a component comparison. Both stay.

## Links
[[CFrame Lerp]] · [[CFrame Basics]] · [[Building and Physics]] · [[Roblox Wiki]]

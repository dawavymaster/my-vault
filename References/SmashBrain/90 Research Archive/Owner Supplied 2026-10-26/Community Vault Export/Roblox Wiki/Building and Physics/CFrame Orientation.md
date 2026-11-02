> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Orientation

> [!warning] Gimbal wording is missing on two methods
> Checked 2026-10-22. [CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame). Each method below returns three numbers. The returns line names them the X-axis angle, the Y-axis angle, and the Z-axis angle, in radians. The lookAt pitch warning stays on [[CFrame lookAt and Angles]].

- `CFrame:ToOrientation()` uses `RotationOrder.YXZ`. The page says it is equivalent to `CFrame:ToEulerAnglesYXZ()`.
- `CFrame:ToEulerAngles(order?)` uses the optional `RotationOrder`. If `order` is omitted, the method uses `RotationOrder.XYZ`. The parameter default is `Enum.RotationOrder.XYZ`.
- `CFrame:ToEulerAnglesXYZ()` uses `RotationOrder.XYZ`. The page says those three values are rotations around the X, Y, and Z axes respectively.
- On the same page, `fromEulerAnglesXYZ` shows `RotationOrder.XYZ` as an X rotation, then a Y rotation, then a Z rotation. `fromEulerAnglesYXZ` shows `RotationOrder.YXZ` as Y, then X, then Z. The three To methods name the enum and do not repeat that multiplication.

`ToEulerAnglesXYZ` says the angles are approximate and subject to gimbal lock near pitch angles of ±90 degrees. `ToEulerAngles`, which defaults to the same `RotationOrder.XYZ`, does not say that. `ToEulerAnglesYXZ` repeats the gimbal sentence. `ToOrientation` says it is equivalent to that method and does not repeat the sentence.

## Links
[[CFrame lookAt and Angles]] · [[CFrame Basics]] · [[Building and Physics]] · [[Roblox Wiki]]

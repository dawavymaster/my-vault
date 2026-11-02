> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame lookAt and Angles

The two most common ways to rotate things: point at a target with `CFrame.lookAt`, or spin by angles with `CFrame.Angles`.

- **lookAt:** `CFrame.lookAt(at, lookAt, up?)` sits at `at` and faces `lookAt`. `up` defaults to `(0, 1, 0)`. `CFrame.lookAlong(at, direction, up?)` is `lookAt(at, at + direction)`. Checked 2026-10-22 on [CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame).
- **Old constructor:** `CFrame.new(pos, lookAt)` is the replaced overload. That entry says pitch near 82 degrees can be unstable, and a target straight above switches the up vector to the X axis. The `lookAt` entry does not repeat that warning. Use a different `up` or `CFrame.fromMatrix` when the target is nearly vertical.
- **Angles:** `CFrame.Angles(rx, ry, rz)` is `fromEulerAnglesXYZ`, in radians. The page equates that order to an X rotation times a Y rotation times a Z rotation. `fromOrientation` is `fromEulerAnglesYXZ`: Y, then X, then Z.
- **Other builders:** `CFrame.fromAxisAngle(axis, angle)` normalizes the axis and has no translation.
- **Spin in place:** `part.CFrame = part.CFrame * CFrame.Angles(0, math.rad(90), 0)`.
- **Flat facing:** zero out the Y difference first so NPCs don't tilt. See [[CFrame Interpolation]] for blending two frames.

```lua
local flat = Vector3.new(target.X, npc.Position.Y, target.Z)
root.CFrame = CFrame.lookAt(root.Position, flat)
```

## Links
[[Building and Physics]] · [[CFrame Basics]] · [[CFrame Interpolation]] · [[CFrame ToObjectSpace and ToWorldSpace]] · [[Vector3 Math]] · [[AlignPosition and AlignOrientation]] · [[Roblox Wiki]]

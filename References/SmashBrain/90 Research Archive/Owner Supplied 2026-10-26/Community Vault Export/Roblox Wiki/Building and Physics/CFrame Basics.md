> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CFrame Basics

A CFrame (coordinate frame) stores a position plus a rotation. Every BasePart and Attachment has one, and almost all placement code is CFrame math.

- **Create:** `CFrame.new(x, y, z)` or `CFrame.new(Vector3)`; `CFrame.identity` is no move, no turn.
- **Read:** `.Position`, `.LookVector` (front, -Z), `.RightVector`, `.UpVector`, `.Rotation` (rotation only).
- **Combine:** `a * b` applies `b` in `a`'s local space. `part.CFrame * CFrame.new(0, 0, -5)` is 5 studs in front of the part.
- **Add offset in world space:** `cf + Vector3.new(0, 5, 0)`.
- **Inverse:** `cf:Inverse()` undoes a CFrame.
- **Lerp:** `a:Lerp(b, alpha)` moves position in a straight line and rotates along the shortest arc at constant speed. `0` is `a` and `1` is `b`. See [[CFrame Interpolation]].
- **Gotcha:** order matters; `a * b ~= b * a`.

```lua
part.CFrame = other.CFrame * CFrame.new(0, 3, 0) -- 3 studs above, along its up axis
```

## Links
[[Building and Physics]] · [[CFrame lookAt and Angles]] · [[CFrame ToObjectSpace and ToWorldSpace]] · [[Vector3 Math]] · [[PivotTo and Model Pivots]] · [[Attachments]] · TweenService · [[Roblox Wiki]]

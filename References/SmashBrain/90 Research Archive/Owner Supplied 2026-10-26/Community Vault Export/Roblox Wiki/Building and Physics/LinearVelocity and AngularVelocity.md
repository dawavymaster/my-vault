> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LinearVelocity and AngularVelocity

LinearVelocity drives a part at a set speed; AngularVelocity spins it at a set rate. The body-mover class pages do not mark `BodyVelocity` or `BodyAngularVelocity` deprecated. See [[Body Movers]].

- **LinearVelocity:** `Attachment0`, `VectorVelocity`, `RelativeTo` (`World`, `Attachment0`, `Attachment1`). `ForceLimitsEnabled` false lets the solver use unlimited force to hit the velocity. While it is true, `ForceLimitMode = Magnitude` uses `MaxForce`, and `PerAxis` uses `MaxAxesForce` in Vector mode or `MaxPlanarAxesForce` in Plane mode. Those axes follow `RelativeTo`. Checked 2026-10-22 on [LinearVelocity](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity).
- **VelocityConstraintMode:** Vector (full 3D), Line (along one axis), Plane (2D, gravity still acts on the other).
- **AngularVelocity:** `AngularVelocity` (rad/s vector), `MaxTorque`, `RelativeTo`.
- **Uses:** dashes, knockback, conveyor belts, projectiles, spinning platforms.
- **One-off push:** `part:ApplyImpulse(vector)` is simpler than a temporary LinearVelocity.
- **Gotcha:** `ForceLimitsEnabled` false, or a huge `MaxForce`, ignores a wall's resistance and can fling a character. Set a sensible force.

```lua
lv.VelocityConstraintMode = Enum.VelocityConstraintMode.Vector
lv.VectorVelocity = root.CFrame.LookVector * 80
```

## Links
[[Building and Physics]] · [[Body Movers]] · [[AlignPosition and AlignOrientation]] · [[Roblox Constraints Overview]] · [[Part Mass and AssemblyMass]] · [[Vector3 Math]] · [[Network Ownership of Parts]] · [[Roblox Wiki]]

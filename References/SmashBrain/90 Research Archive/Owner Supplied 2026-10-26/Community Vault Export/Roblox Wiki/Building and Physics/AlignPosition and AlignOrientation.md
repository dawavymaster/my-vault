> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AlignPosition and AlignOrientation

These mover constraints push a part toward a target position or rotation using physics. The body-mover class pages do not mark `BodyPosition` or `BodyGyro` deprecated. See [[Body Movers]].

- **Modes:** `Mode = OneAttachment` aligns `Attachment0` to a world `Position`/`CFrame`; `TwoAttachment` aligns it to `Attachment1`.
- **AlignPosition force:** `RigidityEnabled` defaults to false. While it is false, `ForceLimitMode = Magnitude` caps the force at `MaxForce`, and `PerAxis` caps each axis with `MaxAxesForce` in the frame from `ForceRelativeTo`. `MaxForce` and `MaxVelocity` are caps. `Responsiveness` sets the actual scale. `RigidityEnabled` true tells the solver to align as fast as it can. Checked 2026-10-22 on [AlignPosition](https://create.roblox.com/docs/reference/engine/classes/AlignPosition).
- **AlignOrientation:** `CFrame` is the target. With `RigidityEnabled` false, torque comes from `MaxTorque`, `MaxAngularVelocity`, and `Responsiveness`. True tells the solver to align as fast as it can. `AlignType` can keep only one axis, such as upright.
- **Uses:** pets following players, floating platforms, held objects, hover vehicles, keeping a ball upright.
- **Gotcha:** the part must be unanchored, and the client that owns it simulates it; see [[Network Ownership of Parts]].
- **Tip:** pets often use AlignPosition + AlignOrientation on the client for smooth motion.

```lua
alignPos.Mode = Enum.PositionAlignmentMode.OneAttachment
alignPos.Position = root.Position + Vector3.new(3, 0, 3)
```

## Links
[[Building and Physics]] · [[Body Movers]] · [[Roblox Constraints Overview]] · [[LinearVelocity and AngularVelocity]] · [[Attachments]] · [[Network Ownership of Parts]] · [[CFrame lookAt and Angles]] · [[Roblox Wiki]]

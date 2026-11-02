> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Attachment and Bone

> [!warning] Rest pose is not the animated pose
> Checked 2026-10-22. [Attachment](https://create.roblox.com/docs/reference/engine/classes/Attachment) and [Bone](https://create.roblox.com/docs/reference/engine/classes/Bone). A Bone inherits Attachment. On a Bone, the inherited `WorldCFrame` is the un-transformed pose. `TransformedWorldCFrame` includes `Transform`. The Attachment page says `WorldCFrame` is independent of the parent and also equals the parent `CFrame` times the attachment `CFrame`.

An `Attachment` is a point and orientation relative to an ancestor `PVInstance`, `Bone`, or another `Attachment`. The stored offset is `CFrame`. If no ancestral `PVInstance` or `Attachment` exists, `CFrame` and `WorldCFrame` are the same. The page states no joint limit.

- `Axis` is the local X direction as a unit vector. The default is `(1, 0, 0)`. It does not save. Setting it re-projects `SecondaryAxis` onto the plane perpendicular to the new axis, so the two stay orthogonal.
- `SecondaryAxis` is the local Y direction as a unit vector. The default is `(0, 1, 0)`. It does not save. The value you assign is projected onto the plane perpendicular to `Axis`, so the stored vector can differ from the one you wrote.
- `WorldCFrame` is the attachment in world space. It does not save. The same page says it is independent of the parent, and that it equals the parent `CFrame` multiplied by the attachment `CFrame`.
- `WorldAxis` and `WorldSecondaryAxis` are those directions in world space. Writing either one updates the local axis. They do not save.

A `Bone` inherits `Attachment`. That includes `Axis`, `SecondaryAxis`, `CFrame`, `WorldCFrame`, `Visible`, `WorldAxis`, and `WorldSecondaryAxis`. It also inherits the hidden `Position` and `Orientation`, and the deprecated `Rotation` and `WorldRotation`. `GetConstraints` is inherited. `GetAxis`, `SetAxis`, `GetSecondaryAxis`, and `SetSecondaryAxis` are deprecated.

- A `Bone` is not rendered. It drives one or more parts for animation, clothing, or a character. You can parent a bone under a part or under another bone. A child bone's world position is relative to its parent bone.
- The class description says bones are not replicated or serialized. `Transform` can load and does not save. The page does not say which of those sentences covers the `Bone` instance itself.
- `Transform` is the animated offset from `CFrame`, the same role as [[Motor6D Joints|Motor6D.Transform]]. The inherited `WorldCFrame` and the other world properties return the initial un-transformed position. `TransformedCFrame` is the bone offset plus `Transform` in local space. `TransformedWorldCFrame` is that combination in world space. Neither transformed property loads or saves. `TransformedWorldCFrame` is marked thread-unsafe. `TransformedCFrame` is read-safe.

## Links
[[Motor6D Joints]] · [[AnimationConstraint]] · [[ParticleEmitters]] · [[Audio Emitter and Listener]] · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Building and Physics]] · [[Roblox Wiki]]

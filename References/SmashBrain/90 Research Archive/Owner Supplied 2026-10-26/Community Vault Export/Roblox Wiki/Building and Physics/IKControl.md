> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# IKControl

> [!success] Checked 2026-10-22
> [IKControl](https://create.roblox.com/docs/reference/engine/classes/IKControl). Parent it to a [[Humanoid Basics|Humanoid]] or an [[AnimationController]] that has an [[Animator and AnimationTrack|Animator]]. It does nothing until `Type`, `EndEffector`, `Target`, and `ChainRoot` are set.

`Type` changes how the end reaches the target. The page does not state a default. The setup sample uses `Position`.

- `Transform` is a full 6-DoF constraint. It aligns the end effector `CFrame` to the target.
- `Position` aligns position only.
- `Rotation` aligns rotation only.
- `LookAt` moves and orients the chain so an axis on the end effector points at the target position. The default axis is forward. `EndEffectorOffset` can change which axis.

`EndEffector` is the last part in the chain. It can be a `BasePart` that has a [[Motor6D Joints|Motor6D]] as its child, a `Motor6D` itself, a [[Attachment and Bone|Bone]], or an `Attachment`. The pivot of that selection moves to the target. An `Attachment` end effector reaches with the attachment point.

`Target` is an `Instance` the page calls a world `CFrame`. A target moved by physics or a script is satisfied again each frame. `ChainRoot` is the start. The solver may move and rotate every part between the root and the end effector. The page's example, `LeftHand` with `ChainRoot` `LeftUpperArm`, moves those two parts and `LeftLowerArm`. It says to avoid the character root as `ChainRoot`. The page publishes no maximum chain length. `GetChainLength` returns the sum of the world distances from the end effector up to the chain root, or `0` when the chain is not valid. A chain of three parts has a `GetChainCount` of `2`.

`Weight` defaults to `1`. Values should be in `0` to `1`. Values outside that range are truncated. `0` is no blend and `1` is the full pose. `0` still leaves `SmoothTime` and `Pole` able to change the pose. `Enabled` is the off switch, and it defaults to on.

`Pole` is optional and defaults to `nil`. It can be a `BasePart`, an `Attachment`, a `Bone`, or a `Motor6D`. A set pole bends the intermediate parts toward it. With no pole, the solver bends elbows and knees only for a hand whose chain root is the matching upper arm, or a foot whose chain root is the matching upper leg. Any other chain may not bend as expected.

`Offset` and `EndEffectorOffset` are both extra `CFrame` values. Both default to the identity, and both save. `SmoothTime` defaults to `0.05` seconds. `0` turns smoothing off. `Priority` defaults to `0`.

## Left flagged

The `Priority` text says higher values have higher priority and are solved later, so they can override earlier controls. The next sentence says a more important control should get a lower priority.

`EndEffectorOffset` says that, when the offset is identity, the end effector uses the target `CFrame`, and that this `CFrame` is specified in the local space of the end effector. The `Target` property says the target is a point in the world.

`Offset` and `EndEffectorOffset` both describe themselves as the extra `CFrame` on the target that places the end effector. `GetRawFinalTarget` says the raw target factors in `Weight`, `Offset`, and `EndEffectorOffset`. It does not say the order.

## Links
[[Humanoid Basics]] · [[AnimationController]] · [[Animator and AnimationTrack]] · [[Motor6D Joints]] · [[Attachment and Bone]] · [[Building and Physics]]

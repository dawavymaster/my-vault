> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Pose Easing

> [!success] Checked 2026-10-22
> [Pose](https://create.roblox.com/docs/reference/engine/classes/Pose). [PoseBase](https://create.roblox.com/docs/reference/engine/classes/PoseBase). [PoseEasingStyle](https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle). [PoseEasingDirection](https://create.roblox.com/docs/reference/engine/enums/PoseEasingDirection).

`EasingStyle` and `EasingDirection` are inherited from `PoseBase`. Both are `ReadWrite`, security `None`, and both load and save. Thread safety is `ReadSafe`. The capability is Animation. Each property text says the value is how the pose reaches the next pose.

`EasingStyle` is a `PoseEasingStyle`. The `PoseBase` dump does not publish a default. The style enum says the property defaults to `Linear`.

- `Linear` (0) interpolates linearly between keyframes.
- `Constant` (1) does not interpolate. It snaps to the keyframe indicated by `PoseEasingDirection`.
- `Elastic` (2) overshoots like an elastic curve.
- `Cubic` (3) is marked deprecated. The item says to use `CubicV2`. The description calls `Cubic` a legacy alias with a direction-reversal bug between the Animation Editor and runtime, and says to use `CubicV2` for new work.
- `Bounce` (4) produces a bounce between keyframes.
- `CubicV2` (5) is a cubic curve based on `PoseEasingDirection`.

The add-pose sample sets `Cubic` and `Out`. That is a sample write. These pages do not call that pair the default.

`EasingDirection` is a `PoseEasingDirection`. Neither the property dump nor the enum page publishes a default item. The page says `In` and `Out` are backwards from how those words are used by most other animation tools and by TweenService.

- `In` (0) reverses the curve. The easing becomes linear as it approaches the next keyframe.
- `Out` (1) applies the curve forward, from the current keyframe to the next.
- `InOut` (2) applies two curves back to back. The linear ends meet in the middle.

For `Linear` and `Constant`, the direction page says this property has no effect. The style page says asymmetric styles, and it names `Elastic`, `Bounce`, and `CubicV2`, are further controlled by `PoseEasingDirection`.

`Weight` stays on [[Pose Weight]].

Left flagged: `Constant` says the snap follows `PoseEasingDirection`. The direction page says `Constant` makes that property have no effect.

## Links
[[Pose Weight]] · [[Keyframe]] · [[Building and Physics]]

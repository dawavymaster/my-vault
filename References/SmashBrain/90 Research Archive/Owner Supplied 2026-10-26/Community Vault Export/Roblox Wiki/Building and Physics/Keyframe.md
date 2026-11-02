> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Keyframe

> [!success] Checked 2026-10-22
> [Keyframe](https://create.roblox.com/docs/reference/engine/classes/Keyframe). [Pose](https://create.roblox.com/docs/reference/engine/classes/Pose).

`Keyframe.Time` is the position of that keyframe in the animation, in seconds. It is a float, a script can read and write it, and it loads and saves. The keyframe with the highest `Time` in a `KeyframeSequence` sets the length of the animation. The page does not publish a default.

A child `Pose` is named after the `BasePart` it corresponds to. Poses follow the joint hierarchy: each pose is parented to the pose for the part it is attached to. Distinct part names are required for the animation to play correctly. The `Pose` page says the pose stores the `CFrame` applied to the `Motor6D` connected to that named part. Playback writes `Motor6D.Transform` and does not change `C0` or `C1`. `EasingStyle` and `EasingDirection` are inherited, and they describe how to reach the next pose. The add-pose sample sets Cubic and Out. Neither page calls those the default. `Weight` is listed and not described. `MaskWeight` is deprecated. The page says to use `AnimationTrack:AdjustWeight` when blending animations.

The `Keyframe` page publishes no pose cap. `AddPose` parents the pose. It is the same as setting `Parent`, and it does not error when the instance is not a `Pose`. `GetPoses` returns the poses that were added. `RemovePose` sets `Parent` to nil and does not destroy the pose.

Curve channels stay on [[Vector3Curve]].

The `Keyframe` description says a keyframe holds the poses applied to joints. The structure section says those poses correspond to the `BaseParts`. The `Pose` page says playback manipulates the `Motor6D`, and a pose named LowerTorso applies to the motor named Root, not to the LowerTorso. `GetPoses` says it returns an array of poses. The reset sample calls `GetPoses` equivalent to `GetChildren`. `GetSubPoses` says it also returns children that are not poses.

## Links
[[Vector3Curve]] · [[Motor6D Joints]] · [[R6 and R15 Rigs]] · [[Building and Physics]]

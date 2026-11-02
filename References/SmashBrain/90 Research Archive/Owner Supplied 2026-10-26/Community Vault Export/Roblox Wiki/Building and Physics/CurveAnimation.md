> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CurveAnimation

> [!success] Checked 2026-10-22
> [CurveAnimation](https://create.roblox.com/docs/reference/engine/classes/CurveAnimation).

`CurveAnimation` is an `AnimationClip`. The page groups it with `KeyframeSequence` as a clip you upload before the animation system can play it. It does not mark the class deprecated. It does not name an Animator. See [[Animator and AnimationTrack]].

- Each channel is its own curve. A position channel is a `Vector3Curve`. A rotation channel is an `EulerRotationCurve` or a `RotationCurve`.
- Curves sit in `Folder` children that follow the [[Motor6D Joints|Motor6D]] or [[Attachment and Bone|Bone]] hierarchy. A `Position` instance drives local translation. A `Rotation` instance drives local rotation.
- A partial hierarchy still applies. The first folder can be `UpperTorso`, and the system matches that to a sub-hierarchy on the model.
- A folder named for a [[FaceControls]] instance can hold a `FloatCurve` for each facial property.
- `AnimationClipProvider:RegisterAnimationClip()` makes a temporary hash for a local preview. `GetAnimationClipAsync()` downloads the uploaded clip. The page states no key limit.

It inherits `Length`, `Loop`, and `Priority` from `AnimationClip`. The fetched blurbs for those properties were cut off, so their full rules stay on the parent class.

## Links
[[Animator and AnimationTrack]] · [[AnimationClipProvider]] · [[KeyframeSequenceProvider]] · [[Motor6D Joints]] · [[Attachment and Bone]] · [[FaceControls]] · [[Animation Priority]] · [[Building and Physics]]

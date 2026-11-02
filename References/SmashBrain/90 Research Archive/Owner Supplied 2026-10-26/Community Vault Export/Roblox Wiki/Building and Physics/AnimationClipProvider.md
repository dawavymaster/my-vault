> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AnimationClipProvider

> [!success] Checked 2026-10-22
> [AnimationClipProvider](https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider).

`AnimationClipProvider` loads and previews an `AnimationClip`. The page says it replaces [[KeyframeSequenceProvider]] and can download either a `KeyframeSequence` or a `CurveAnimation`. The older class page does not mark itself deprecated. See that note.

- `GetAnimationClipAsync` yields and returns the clip for an animation content id. Wrap it in `pcall`.
- `GetClipEvaluatorAsync` loads through the same path, at the local player animation priority, and returns a `ClipEvaluator`. That evaluator samples the clip at a time so you can read the pose without playing it on an Animator. Wrap it in `pcall`.
- `GetAnimationsAsync` yields and returns `InventoryPages` of animations owned by that user id.
- `RegisterAnimationClip` returns a temporary hash. `RegisterActiveAnimationClip` returns a temporary `active://` id. Either is for a Studio test of `Animation.AnimationId`. Neither works outside Studio. Upload the clip to get an id that works online.
- `GetAnimationClip` and `GetAnimationClipById` are deprecated and `PluginSecurity`. They can freeze the game until the clip loads. Use `GetAnimationClipAsync`.
- `GetAnimations` is deprecated. Use `GetAnimationsAsync`, which the page says behaves the same. A `userId` that is not a positive number errors on `GetAnimations`. The async method's own text does not repeat that rule.

The page states no numeric cap and no content-id pattern beyond the hash and the `active://` id.

## Links
[[KeyframeSequenceProvider]] · [[Animator and AnimationTrack]] · [[Animation Markers]] · [[Building and Physics]]

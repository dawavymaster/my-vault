> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# KeyframeSequenceProvider

> [!warning] Doc conflict
> Checked 2026-10-22. [KeyframeSequenceProvider](https://create.roblox.com/docs/reference/engine/classes/KeyframeSequenceProvider). [[AnimationClipProvider]] says this service is deprecated. This class page does not.

`KeyframeSequenceProvider` loads and previews a `KeyframeSequence`. A sequence stores the poses for an animation. The playback data behind `Animation.AnimationId` can be built from one.

- `GetKeyframeSequenceAsync` yields and returns the sequence for an animation content id. Wrap it in `pcall`. It is not marked deprecated.
- `GetAnimationsAsync` yields and returns `InventoryPages` of animations owned by that user id. `GetAnimations` does the same and is not marked deprecated on this page.
- `GetKeyframeSequence` and `GetKeyframeSequenceById` are deprecated. Both are `PluginSecurity`. They can freeze the game until the animation loads. Use `GetKeyframeSequenceAsync`.
- `RegisterKeyframeSequence` returns a temporary hash. `RegisterActiveKeyframeSequence` returns a temporary `active://` id. Either can be assigned to `Animation.AnimationId` for a local test. Neither works outside Studio. Upload the sequence to get an id that works online.

The page states no numeric cap.

## Links
[[AnimationClipProvider]] · [[Animator and AnimationTrack]] · [[Building and Physics]]

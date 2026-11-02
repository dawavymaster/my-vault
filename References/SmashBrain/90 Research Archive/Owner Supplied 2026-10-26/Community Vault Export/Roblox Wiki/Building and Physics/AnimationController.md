> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AnimationController

> [!success] Checked 2026-10-22
> [AnimationController](https://create.roblox.com/docs/reference/engine/classes/AnimationController).

An `AnimationController` lets a model play animations without a `Humanoid`. The class page describes it as a shell. The child `Animator` does the work.

- `LoadAnimation` is deprecated. Call `Animator:LoadAnimation` on an Animator you create in Studio or at runtime. The deprecated call only creates that child Animator and forwards the load.
- `GetPlayingAnimationTracks` returns tracks that are playing. A loaded track that is not playing is absent. Keep your own list if you need those.
- `AnimationPlayed` fires when this controller starts a track, and the argument is that track. It does not fire for a different controller.

The description says the controller updates `Motor6D`s. It does not mention `AnimationConstraint`.

## Links
[[Animator and AnimationTrack]] · [[Animation Markers]] · [[AnimationConstraint]] · [[Building and Physics]]

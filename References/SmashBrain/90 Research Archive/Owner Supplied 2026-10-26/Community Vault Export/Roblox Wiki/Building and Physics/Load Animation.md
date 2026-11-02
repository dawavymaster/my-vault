> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Load Animation

> [!success] Checked 2026-10-22
> [Animator:LoadAnimation](https://create.roblox.com/docs/reference/engine/classes/Animator/LoadAnimation).

`LoadAnimation` takes one `Animation` and returns an `AnimationTrack` linked to that animation. The page does not say the call yields. The `Animator` must already be in `Workspace`. If it is not, the call cannot reach `AnimationClipProvider` and throws. The page publishes no track cap. It says calling the method too often can hurt performance.

A second load of the same `Animation` does not return the same track. The warning says every call creates a new `AnimationTrack`, and the return text calls that result a new track. `GetTrackByAnimationId` looks up a track that was already loaded and does not create one. If several tracks share an id, that lookup returns the first match.

When the client owns the model, such as the local character or a part given with `SetNetworkOwner`, the call also loads the animation on the server. A track started on the client replicates when the `Animator` sits under a `Humanoid` or an `AnimationController` in that player's character. An animator that is not in a player character must be loaded and started on the server to replicate. The `Animator` itself has to be created on the server first. Tracks loaded on an animator that was created only on the client do not replicate.

Playback settings are on [[Animation Track]]. The asset id is on [[Animation Id]].

The method is documented on `Animator`. The `StepAnimations` sample on the same page calls `LoadAnimation` on the `AnimationController`.

## Links
[[Animation Track]] · [[Animation Id]] · [[AnimationClipProvider]] · [[AnimationController]] · [[Animator and AnimationTrack]] · Workspace · [[Building and Physics]]

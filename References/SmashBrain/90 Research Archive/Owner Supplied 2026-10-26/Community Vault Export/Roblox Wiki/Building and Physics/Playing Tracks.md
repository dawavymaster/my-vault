> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playing Tracks

> [!success] Checked 2026-10-22
> [Animator:GetPlayingAnimationTracks](https://create.roblox.com/docs/reference/engine/classes/Animator).

`GetPlayingAnimationTracks` returns an array of the currently active `AnimationTrack`s on this `Animator`. The array includes tracks that are fading out. Inclusion does not depend on `AnimationTrack.IsPlaying` being true. A fading track is stopped and removed from the array once its blend weight reaches zero.

The page does not say a paused track is included. It does not say a stopped track remains after its blend weight reaches zero. The page publishes no track cap.

Security is `None`. Thread safety is `Unsafe`. The capability is `Animation`.

> [!warning] Doc conflict
> The methods list types the return as `{any}`. The method text types it as an array of currently active `AnimationTrack`s.

`AnimationPlayed` stays on [[Animation Played]].

## Links
[[Animation Played]] · [[Animation Track]] · [[Building and Physics]]

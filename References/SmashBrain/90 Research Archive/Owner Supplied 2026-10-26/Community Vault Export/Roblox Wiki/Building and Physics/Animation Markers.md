> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation Markers

> [!success] Checked 2026-10-22
> [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).

`GetMarkerReachedSignal("Hit")` fires only when playback reaches a `KeyframeMarker` with that name. Use it for a hitbox or a sound.

`KeyframeReached` is the older event. It fires for every keyframe whose name is not the default `Keyframe`. Names do not have to be unique, so three keyframes named `Particles` fire three times. A script cannot rename those keyframes on an animation that already exists. Set the names in the Animation Editor.

## Links
[[Animator and AnimationTrack]] · [[AnimationController]] · [[AnimationClipProvider]] · [[Motor6D Joints]] · [[Building and Physics]]

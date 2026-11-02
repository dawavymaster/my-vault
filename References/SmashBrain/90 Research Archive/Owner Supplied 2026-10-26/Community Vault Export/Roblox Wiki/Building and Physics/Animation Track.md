> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation Track

> [!success] Checked 2026-10-22
> [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).

`Looped` sets whether the track repeats after it finishes. A change made while it is playing takes effect after the current pass finishes. The property defaults to the setting from the [[Animation Editor]]. The page does not publish a true or false default. It does not load and it does not save. A negative `Speed` plays in reverse. After the first keyframe is reached, the loop restarts at the last keyframe.

`Speed` is the current playback speed. It is unitless. When it equals `1`, the time to finish equals `Length` in seconds. The page says the actual time is `Length` divided by that speed. The property text publishes no default and does not mention a sign. `Play` sets the initial speed, and that argument defaults to `1`. `AdjustSpeed` changes it during playback. That argument also defaults to `1`. A positive value plays forward, a negative value plays backward, and `0` pauses the track. The property does not load and it does not save.

`TimePosition` is how far through the source animation the track is, in seconds. It can be set to jump to a moment, and the track must already be playing. `Play` says to start the track before setting it. Setting the speed to `0` freezes the track at that point. The page publishes no default and no range. The property can load and it does not save.

`IsPlaying` is true while the track is playing. Playing a track that is already playing restarts it. The page publishes no default. The property does not load and it does not save.

The asset id is on [[Animation Id]]. Priority order is on [[Animation Priority]].

The `IsPlaying` and `Speed` sentences call those properties read-only. Their dumps say ReadWrite, with write security None.

## Links
[[Animation Id]] · [[Animation Priority]] · [[Animation Editor]] · [[Animator and AnimationTrack]] · [[Animation Markers]] · [[AnimationController]] · [[Building and Physics]]

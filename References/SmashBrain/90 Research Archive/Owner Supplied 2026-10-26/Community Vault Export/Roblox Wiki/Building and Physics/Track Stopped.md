> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Track Stopped

> [!success] Checked 2026-10-22
> [AnimationTrack.Stopped](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stopped) and [AnimationTrack.Ended](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Ended). Neither section says `Looped` true suppresses the event.

`Stopped` fires whenever the `AnimationTrack` finishes playing. The event passes no arguments. That section does not say the track finished on its own, and it does not mention `Stop`. Its sample calls `Play`, then `Stopped:Wait()`, and does not call `Stop`. The `Ended` sample on the same page says `Stopped` fires when the animation stops of its own accord, or when `Stop` is called.

`Ended` fires when the track is completely done moving anything in the world. The page says that means the animation has finished playing, the fade-out is finished, and the subject is in a neutral pose. The event passes no arguments. The sample calls `Stop(3)` and says `Ended` then fires 3 seconds later because of that fade. The page does not show `Ended` after a track that finishes with no `Stop` call.

Neither the `Stopped` section nor the `Ended` section mentions `Looped`. The page does not say that `Looped` true suppresses either event. The loop event on the same page is `DidLoop`. That section does not name `Stopped` or `Ended`.

Loop and speed stay on [[Animation Track]]. Sequence loop and priority stay on [[Keyframe Sequence]].

## Links
[[Animation Track]] · [[Keyframe Sequence]] · [[Building and Physics]]

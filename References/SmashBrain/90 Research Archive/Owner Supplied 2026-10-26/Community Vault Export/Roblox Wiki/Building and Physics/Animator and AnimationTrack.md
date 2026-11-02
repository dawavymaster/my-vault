> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animator and AnimationTrack

An Animator (inside a Humanoid or AnimationController) loads Animation assets into AnimationTracks, which you play, stop and blend.

- **Load:** `animator:LoadAnimation(animationInstance)` returns an AnimationTrack. `Humanoid:LoadAnimation` is deprecated. `AnimationController:LoadAnimation` is deprecated too. See [[AnimationController]].
- **Play:** `Play(fadeTime, weight, speed)` fades weight from 0 to the weight. Defaults are weight 1 and speed 1. `Stop(fadeTime)` fades weight to 0 over that time no matter the starting weight. After `Stop`, another `Stop` or `AdjustWeight` does not behave until you `Play` again. Checked 2026-10-22 on [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).
- **Speed:** `Speed` is read-only. `AdjustSpeed` sets it. Positive plays forward, negative plays backward, and 0 pauses. Seconds to finish is `Length / Speed`. `TimePosition` can jump only while the track is playing.
- **Weight:** weight eases from `WeightCurrent` to `WeightTarget`. Same-priority tracks blend by weight.
- **Priority:** Core, Idle, Movement, Action, Action2, Action3, Action4. Action4 wins.
- **Loop:** `Looped` starts as the Animation Editor set it. A change applies after the current pass finishes. `DidLoop` fires on the next update after a loop. It can also fire at the end of a track that is not looped. Do not rely on that.
- **Done:** `Stopped` fires when playback finishes. `Ended` fires later, after the fade-out, when the pose is neutral.
- **Markers:** see [[Animation Markers]]. `KeyframeReached` is the older name event.
- **Replication:** animations played by a client on its own character replicate to everyone.
- **Ownership:** the animation asset must be owned by the game's owner (user or group) or it won't load.
- **Gotcha:** load each track once and cache it; loading every time leaks tracks.

```lua
local track = animator:LoadAnimation(script.SwingAnim)
track.Priority = Enum.AnimationPriority.Action
track:Play()
```

## Links
[[Building and Physics]] · [[Animation Markers]] · [[AnimationController]] · [[AnimationClipProvider]] · [[KeyframeSequenceProvider]] · [[Motor6D Joints]] · [[Humanoid Basics]] · [[R6 and R15 Rigs]] · [[Sound Objects and 3D Audio]] · [[Replication]] · [[Roblox Wiki]]

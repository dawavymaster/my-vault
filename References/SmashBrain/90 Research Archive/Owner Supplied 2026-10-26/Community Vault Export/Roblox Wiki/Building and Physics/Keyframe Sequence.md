> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Keyframe Sequence

> [!success] Checked 2026-10-22
> [KeyframeSequence](https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence). [AnimationClip](https://create.roblox.com/docs/reference/engine/classes/AnimationClip).

`Loop` and `Priority` are inherited from `AnimationClip`. Both are `ReadWrite`. Read and write security are both `None`. Both load and save. The sequence page says they save the looped and priority settings for the sequence. It also says `AnimationTrack` properties can overwrite them at playback.

`Loop` true means the stored animation repeats each time it finishes. The page does not publish a true or false default. The instantiation sample sets `Loop` to `false`. That assignment is a sample write, not a stated default.

`Priority` is an `AnimationPriority`. When several animations play at once, the clips look at this property to decide which keyframe poses play over the others. The page does not publish a default item. The same sample sets `Enum.AnimationPriority.Action`. That assignment is a sample write, not a stated default.

The clip page says `AnimationTrack.Looped` and `AnimationTrack.Priority` start from these clip values, and that those track values can be overwritten. Track loop and speed stay on [[Animation Track]]. The sequence length stays on [[Keyframe]]. Enum order stays on [[Animation Priority]].

No two sentences disagree about a default. The sample writes are not described as defaults.

## Links
[[Keyframe]] · [[Animation Track]] · [[Animation Priority]]

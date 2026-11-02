> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation Editor

The built-in Animation Editor (Avatar tab > Animation Editor) creates keyframe animations for rigs, which you publish as Animation assets and play with an Animator.

- **Start**: select a rig (from [[Rig Builder and Dummy Rigs]]) > Animation Editor > name the animation.
- **Keyframes**: move/rotate parts on the timeline; set easing style per key. A curve editor gives fine control.
- **Extras**: IK (inverse kinematics) for limbs, face animation for FACS heads, animation events (markers) your code can listen to with `GetMarkerReachedSignal`.
- **Priority and looping**: set Animation Priority (Core, Idle, Movement, Action...) and Looping before publishing.
- **Save vs publish**: Save keeps a KeyframeSequence in the rig's `AnimSaves`. Publish to Roblox uploads it and gives an asset ID.
- **Gotchas**:
  - Animations only play in experiences owned by the same user/group that owns the animation. Publish group-game animations as the group.
  - Priority too low = default walk animation overrides it.
  - Load animations on the `Animator`, not the Humanoid (deprecated).
- For heavier work, see [[Moon Animator Workflow]] or animate in Blender and import.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rig Builder and Dummy Rigs]] | [[Moon Animator Workflow]] | [[Avatar Setup Tool]] | [[Asset Manager]] | TweenService

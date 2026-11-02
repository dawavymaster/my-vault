> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Motor6D Joints

> [!success] Not deprecated
> Checked 2026-10-22. [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D). [[AnimationConstraint]] supersedes it for avatar rigs. The class itself is still documented.

A Motor6D joins `Part0` and `Part1`. `AvatarJointUpgrade` is the default for new experiences, and those characters have no Motor6D. `FindFirstChildOfClass("Motor6D")` misses their joints. A door, turret, or vehicle that does not need physics can still use one.

- `Transform` is the animated offset. The page recommends it for a custom animation instead of `C0` and `C1`. It is not applied immediately. The batch runs after `PreSimulation`, just before physics.
- If an `Animator` is playing that model, it overwrites `Transform` after `PreAnimation` and before `PreSimulation`. A script that writes `Transform` has to run after that overwrite, or the animator wins.
- `C0` and `C1` still apply immediately. Changing them is the immediate offset, not the animated one.
- `ParentName` mirrors `Part0.Name` and `ChildName` mirrors `Part1.Name`. Writing them does nothing, and they do not save. Animation channels match those names.
- Removing or disconnecting the Neck `Motor6D`, even for a moment, kills a player character unless `RequiresNeck` is false. See [[Humanoid Neck and Death]].

## Links
[[Building and Physics]] · [[AnimationConstraint]] · [[Weld and WeldConstraint]] · [[Animator and AnimationTrack]] · [[R6 and R15 Rigs]] · [[Humanoid Basics]] · [[Humanoid Neck and Death]] · [[Roblox Constraints Overview]] · [[Roblox Wiki]]

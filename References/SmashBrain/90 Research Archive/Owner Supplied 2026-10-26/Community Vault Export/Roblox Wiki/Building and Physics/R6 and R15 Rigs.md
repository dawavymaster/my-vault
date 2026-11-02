> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# R6 and R15 Rigs

Roblox characters use one of two rig types: R6 (6 body parts) or R15 (15 body parts). The choice affects animation, accessories and avatar looks.

- **R6:** Head, Torso, Left/Right Arm, Left/Right Leg. Blocky, simple, classic look; popular in obbies and combat games.
- **R15:** splits limbs into upper/lower/hand/foot plus UpperTorso/LowerTorso. Bendy joints, supports body scaling, layered clothing and dynamic heads.
- **Set it:** Game Settings > Avatar (or `StarterPlayer` avatar settings). `Humanoid.RigType` tells you which one a character is.
- **Animations:** must match the rig; R6 animations don't play on R15 and vice versa.
- **Custom:** put a model named `StarterCharacter` in StarterPlayer to force your own rig. `CharacterAppearanceLoaded` does not dress that model. See [[Character Spawn Order]].
- **Gotcha:** code that finds `Torso` breaks on R15 (`UpperTorso`); use HumanoidRootPart when possible. The Humanoid page says an R6 `Head` must be attached to `Torso`, and an R15 `Head` to `UpperTorso`, or the humanoid dies immediately. Setting an R15 `RigType` to R6 also kills it. On R6, `PrimaryPart` is the `Head`. See [[Humanoid Neck and Death]].

## Links
[[Building and Physics]] · [[Humanoid Basics]] · [[Humanoid Neck and Death]] · [[Character Spawn Order]] · [[Motor6D Joints]] · [[Animator and AnimationTrack]] · [[Importing 3D Models from Blender]] · [[Players Service]] · [[Roblox Wiki]]

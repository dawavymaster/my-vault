> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Neck and Death

> [!success] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).

`RequiresNeck` defaults to true. A player character dies if the Neck `Motor6D` is removed or disconnected, even for a moment. Set it false to turn that off. The property saves.

`BreakJointsOnDeath` also defaults to true and saves. While it is true, the humanoid's joints break when the state is `Dead`. The page does not name which joint classes that includes. See [[BreakJoints and MakeJoints]].

The same class page has a separate head rule. An R6 `Head` must be attached to `Torso`, or the humanoid dies immediately. An R15 `Head` must be attached to `UpperTorso`, or it dies immediately. Setting an R15 humanoid's `RigType` to R6 also kills it, because there is no part named `Torso` connected to `Head`.

On R15, the character model's `PrimaryPart` is `HumanoidRootPart`. On R6, `PrimaryPart` is the `Head`. Both rigs still include a `HumanoidRootPart`.

## Links
[[Humanoid Basics]] · [[Motor6D Joints]] · [[BreakJoints and MakeJoints]] · [[R6 and R15 Rigs]] · [[ForceField]] · [[Building and Physics]]

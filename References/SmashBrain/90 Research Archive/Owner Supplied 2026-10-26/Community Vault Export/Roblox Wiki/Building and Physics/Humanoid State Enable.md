> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid State Enable

> [!success] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) and [HumanoidStateType](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType).

`SetStateEnabled(state, false)` means the humanoid can never enter that state, including from `ChangeState` and from the engine. `GetStateEnabled` reads it back. `StateEnabledChanged` fires when it changes.

The method page does not name any state as disabled by default. A call on the server does not replicate to the client, and a client call does not replicate to the server. Set it on the machine that owns the character.

`ChangeState` has to run in a LocalScript while the client owns the character, or in a server script while the server owns it. Setting `Swimming` while the humanoid is not in water becomes `GettingUp`. Setting `PlatformStanding` becomes `Running`. The enum marks `Ragdoll` and `RunningNoPhysics` deprecated. `Ragdoll` and `Physics` have to be entered and left with `ChangeState`. `StrafingNoPhysics` cannot be set that way. Changing the state to `Dead` kills the humanoid.

## Links
[[Humanoid Basics]] · [[Humanoid Performance]] · [[Network Ownership of Parts]] · [[Character Controller Library]] · [[Building and Physics]]

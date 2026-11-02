> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Get State

> [!success] Checked 2026-10-22
> [Humanoid:GetState](https://create.roblox.com/docs/reference/engine/classes/Humanoid#GetState). The call returns the current `HumanoidStateType`. The method line does not say it yields. The page does not say a script writes the current state through this method.

`GetState` returns the humanoid's current `HumanoidStateType`. The page says that type describes the activity the humanoid is currently doing, such as jumping or swimming.

The signature takes no argument and returns `HumanoidStateType`. The returns line calls that the current `HumanoidStateType` of the humanoid. Security is `None`. Thread safety is `Safe`. The capability is `AvatarBehavior`. The method line lists simulation access as true.

The method line does not say the call yields.

The page does not say a script can write the current state through this method. It points at `ChangeState` to change the current state, and at `SetStateEnabled` to enable or disable a particular state. The sample on this page reads `GetState` and writes with `ChangeState`.

The published items stay on [[Humanoid States]]. See [[Floor Material]] and [[Humanoid State Enable]].

## Links

[[Floor Material]] · [[Humanoid States]] · [[Humanoid State Enable]] · [[Building and Physics]]

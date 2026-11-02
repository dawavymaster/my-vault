> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Character Controller Library

> [!warning] Studio beta
> Checked 2026-10-22. [Character Controller Library](https://create.roblox.com/docs/en-us/characters/character-controller-library). Enable File > Beta Features > AvatarAbilities Character Controller Library. Do not ship a live game that requires this flag.

A Luau ability system for character movement that replaces the fixed `Humanoid` state machine. It is opt-in, and it is a pillar next to the [[Input Action System]] and [[Server Authority Model]], but it is not released.

Enable it:

1. Turn on the beta feature above.
2. Avatar tab > Avatar Settings > Movement > Abilities > Character Controller Library.
3. Running, Jumping, and Climbing start enabled. Leave Running on, or the character will not move along the ground. If Falling Down is on, leave Getting Up on too.

Abilities are tables. See [[CCL Abilities]] and [[CCL Inputs Sensors and Callbacks]].

Callbacks run on both the predicted client and the authoritative server. They must be deterministic and must not yield. `managerCtx.ControllerManager` is the physics controller, and it can be nil when no ability asked for physics. `abilityCtx.State` is what server authority rolls back. `abilityCtx.Local` is scratch that does not replicate.

This is not [[IAS Player Scripts]]. Those are the released default controls. CCL is the beta replacement for Humanoid states.

## Links
[[CCL Abilities]] · [[CCL Inputs Sensors and Callbacks]] · [[Humanoid Basics]] · [[Input Action System]] · [[Server Authority Model]] · [[Current Engine]]

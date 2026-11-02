> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Health

> [!success] Checked 2026-10-22
> [Humanoid.Health](https://create.roblox.com/docs/reference/engine/classes/Humanoid#Health), [Humanoid.MaxHealth](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MaxHealth), and [Humanoid.HealthChanged](https://create.roblox.com/docs/reference/engine/classes/Humanoid#HealthChanged).

> [!warning] The Health property says the value stays between 0 and MaxHealth. HealthChanged describes health increasing from a value equal to or greater than MaxHealth.

`Health` is the humanoid's current health. The class page does not publish a numeric default for `Health` or `MaxHealth`. Both are `ReadWrite` floats. Read and write security are both `None`. `Health` can load and does not save. `MaxHealth` can load and save.

The `Health` property says the value is restricted to the range from 0 through `MaxHealth`. `TakeDamage` can subtract from `Health` instead of writing the property. When the humanoid is dead, `Health` is continually set to 0 and is locked to 0. Setting a dead humanoid's `Health` to a positive nonzero value produces no error or warning. Reaching 0 moves the humanoid to `HumanoidStateType.Dead`.

A passive regeneration script is inserted into humanoids by default. It makes non-dead player characters regenerate 1% of `MaxHealth` each second. An empty `Script` named `Health` in `StarterCharacterScripts` disables that behavior.

`MaxHealth` is the maximum value of `Health`. The two properties size the default health bar. The `Health` section says a health bar is displayed when `Health` is less than `MaxHealth`. It also says that display depends on `HealthDisplayDistance` and `HealthDisplayType`. The lowercase `maxHealth` property is deprecated. The page says to use `MaxHealth`.

`HealthChanged` fires when `Health` changes. It passes one float, `health`, which is the new value of `Health`. It does not fire when health is increasing from a value equal to or greater than `MaxHealth`. When `Health` reaches zero, the event fires with 0 and `Died` also fires.

Name display stays on [[Humanoid DisplayName]].

## Links
[[Humanoid DisplayName]] · [[Humanoid Name Display]] · StarterCharacterScripts · [[Building and Physics]]

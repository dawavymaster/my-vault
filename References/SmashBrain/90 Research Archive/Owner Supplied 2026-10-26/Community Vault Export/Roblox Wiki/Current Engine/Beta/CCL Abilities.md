> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CCL Abilities

> [!warning] Studio beta
> Checked 2026-10-22. [Character Controller Library](https://create.roblox.com/docs/en-us/characters/character-controller-library).

An ability is a Luau table registered with `require("@rbx/AvatarAbilities")`. Registering two abilities with the same `Name` throws. The ModuleScript name is the config key. Similar moves should use different `Name`s and share a `Labels` entry.

| Field | Role |
|---|---|
| `Name` | Identity. Conditions and conflicts refer to it. |
| `Labels`, `TimedLabels` | Bits in a shared 64-bit mask. |
| `StartsWhen`, `RunsWhile` | When it may start, and when it keeps running. |
| `Blocks`, `Stops`, `Suspends`, `ExclusiveGroup` | Conflicts. |
| `Input` | How a button starts and stops it. See [[CCL Inputs Sensors and Callbacks]]. |
| `Config`, `State` | Defaults, and replicated state. |
| `OnSetup`, `OnStart`, `OnStop`, `OnUpdate`, `OnTeardown` | Callbacks. |

Labels are the bus. An active ability broadcasts its labels. Other abilities' conditions test the mask. `TimedLabels.OnStart` and `OnStop` map a label to a duration in seconds. `TimedLabels.Consumes` clears labels so a counter-attack cannot fire twice off one block.

Conditions compile to bit tests. `All`, `Any`, and `Not` come from `AvatarAbilities.Rule`. `Not` takes one label or sensor. Negate several with `All(Not(...), Not(...))`.

| Conflict | Effect |
|---|---|
| `Blocks` | While this ability is active, the listed ones cannot start. |
| `Stops` | When this starts, the listed ones stop and must be triggered again. |
| `Suspends` | When this starts, the listed ones pause and resume when this stops. |
| `ExclusiveGroup` | `{ Name, Priority }`. One ability in the group runs. Higher priority wins, unless the challenger `Stops` the holder. |

The docs' locomotion example: Sprinting priority 200, Crouching 100, Stagger 150. Stagger still beats Sprinting because it stops Sprinting by name.

## Links
[[Character Controller Library]] · [[CCL Inputs Sensors and Callbacks]] · [[Humanoid Basics]] · [[Current Engine]]

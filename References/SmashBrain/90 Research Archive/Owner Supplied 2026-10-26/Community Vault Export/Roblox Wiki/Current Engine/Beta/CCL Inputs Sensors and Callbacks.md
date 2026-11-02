> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CCL Inputs Sensors and Callbacks

> [!warning] Studio beta
> Checked 2026-10-22. [Character Controller Library](https://create.roblox.com/docs/en-us/characters/character-controller-library).

## Input

`Input` is a dictionary, not a key code. `InputName` is a logical name. The library ANDs that sensor into `StartsWhen`. Putting the input itself inside `StartsWhen` or `RunsWhile` throws. `RunsWhile` is world state only.

| Mode | Starts | Stops from the button |
|---|---|---|
| `Press` | On press | Never. End it with a conflict, `RunsWhile`, or `Stop()`. |
| `Hold` | On press | On release. |
| `Hold` plus `Repeats` | On press | Release stops the next cycle, not the one already running. |
| `Toggle` | On toggle-on | On toggle-off. |

`OutlivesInputWhile` lets a Hold or Toggle keep running after release while a world condition is true. The docs' crouch uses `Sensor.Ceiling` so you stay crouched under a low beam.

`ActionSlot` picks a slot of [[Input Action System]] bindings. `0` takes the next free slot. Slots 1–7 are on-screen buttons on touch.

| Slot | Key | Gamepad | Default |
|---|---|---|---|
| 1 | Space | ButtonA | Jump |
| 2 | LeftShift | ButtonL1 | Sprint |
| 3 | LeftControl | ButtonB | Crouch |
| 4 | R | ButtonX | |
| 5 | MouseLeftButton | ButtonR2 | |
| 6 | Q | ButtonY | |
| 7 | X | ButtonR1 | |
| 8 | C | ButtonL2 | |
| 9 | F | DPadLeft | |
| 10 | G | DPadRight | |
| 11 | V | DPadDown | |

`CustomIcon`, `CustomIconActive`, and `CustomIconInvalid` are asset ids for the touch button.

## Sensors

Read these. Do not write them unless you are defining a new one. Built-ins include `Ground`, `IsMoving`, `MoveInput`, `Ceiling`, `Climb`, `Water`, `WaterSurface`, `Sit`, `Tipped`, `Tool`, `LookDirectionInput`, and `RotateToLookDirectionInput`.

## Callbacks

Register custom abilities on the server. The callbacks still run in both simulations. No yields: no `task.wait`, no `WaitForChild`. `Destroy` is restricted. Set an attribute in the callback and let a normal script do instance lifecycle.

`OnUpdate` does not run in parallel yet. `managerCtx.TaskSynchronize()` currently does nothing. Parallel callback support is planned and not shipping.

`abilityCtx.State` replicates and rolls back with [[Server Authority Model]]. `abilityCtx.Local` does not. Writing extra fields onto `abilityCtx` itself errors.

| Callback | When |
|---|---|
| `OnSetup` | Once, at registration. |
| `OnStart` | Each activation. `hadLabel` reports labels from before conflict resolution. |
| `OnUpdate` | Each active frame. |
| `OnStop` | Each deactivation, including a forced stop. |
| `OnTeardown` | When the ability is removed. |

`managerCtx` carries `AbilityOwner` (the character model), `AbilityManager`, `BodyParts`, `ControllerManager`, `RootCFrame`, `RootLookVector`, and `RootUpVectorY`. Root pose is snapshotted once per frame.

## Links
[[Character Controller Library]] · [[CCL Abilities]] · [[Input Action System]] · [[Server Authority Model]] · [[Current Engine]]

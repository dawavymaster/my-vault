> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VehicleSeat Controls

> [!warning] Checked 2026-10-22
> [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat). `MaxSpeed`, `Torque`, and `TurnSpeed` publish no unit, no default, and no numeric cap. `Occupant` is described as the sitting humanoid, and the dump says ReadWrite.

`MaxSpeed` is the maximum speed that can be attained. `Torque` is how fast the vehicle can attain that speed. A greater number reaches it faster. `TurnSpeed` is the speed at which the vehicle turns. The page says higher numbers can cause problems and are not necessarily better. All three are floats, and all three save.

`Steer` is the left and right direction: `1` is right, `0` is straight, and `-1` is left. `Throttle` is the forward and backward direction: `1` is forward, `0` is null, and `-1` is reverse. Both are integers. Both save. Each one refreshes back to `0` unless it is constantly set. The page does not publish a default for either.

`Occupant` is the `Humanoid` sitting in the seat. It does not load and it does not save. The description does not say what a script write does.

## Links
[[VehicleSeat]] · [[Seat]] · [[Humanoid Basics]] · [[Building and Physics]]

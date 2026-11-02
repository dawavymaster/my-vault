> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VehicleSeat

> [!success] Checked 2026-10-22
> [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat).

A vehicle seat welds the character that touches it and forwards movement to motors. It only sees a motor connected directly to the seat, or connected through a rigid joint. A wheel on a hinge that is not a rigid link to the seat is not driven. `AreHingesDetected` is the count of hinges it found, for debugging.

`Disabled` true stops the automatic weld and stops control. `HeadsUpDisplay` true shows a speed bar.

`Steer` and `Throttle` are `-1`, `0`, or `1`. `SteerFloat` and `ThrottleFloat` are the same directions as a continuous value from `-1` to `1`. All four return to `0` unless a script sets them again. `Torque` is how quickly the seat reaches `MaxSpeed`. The page does not give `MaxSpeed` a unit. A high `TurnSpeed` can cause problems.

`Sit(humanoid)` forces the character into the seat, the same idea as a [[Seat]].

## Links
[[Seat]] · [[HingeConstraint and PrismaticConstraint]] · [[Weld and WeldConstraint]] · [[Humanoid Basics]] · [[Building and Physics]]

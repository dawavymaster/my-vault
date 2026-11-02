> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Seat

> [!warning] The cooldown is not a promise
> Checked 2026-10-22 on [Seat](https://create.roblox.com/docs/reference/engine/classes/Seat). The page says the cooldown is currently 3 seconds and may change. Do not build gameplay on that number.

A character sits when a model with a `Humanoid` and a part named `HumanoidRootPart` touches an enabled seat. The seat creates a `Weld` named `SeatWeld`, parented to the seat, 2 studs above it. `Occupant` becomes that humanoid, and `Humanoid.SeatPart` becomes the seat.

`Disabled` true makes the seat an ordinary part. `Seat:Sit(humanoid)` forces a sit. A jump removes the character. Destroying `SeatWeld` does too.

The cooldown is per character and per seat. After they stand, that character cannot sit in that same seat again until it ends.

## Links
[[VehicleSeat]] · [[Humanoid Basics]] · [[Weld and WeldConstraint]] · [[Building and Physics]]

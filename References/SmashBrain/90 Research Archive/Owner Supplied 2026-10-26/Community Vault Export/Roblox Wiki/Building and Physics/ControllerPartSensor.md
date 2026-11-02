> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ControllerPartSensor

> [!success] Checked 2026-10-22
> [ControllerPartSensor](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor).

A `ControllerPartSensor` reports another part with the same floor and ladder tests a `Humanoid` uses. It is meant to send that data to a character controller.

`SensorMode` defaults to `Floor`. Floor sensing follows the world's negative up vector. `Ladder` sensing follows the forward vector of the parent part. Ladder search applies only in a ladder mode such as `Ladder`. The page does not list every ladder mode.

`SearchDistance` is the distance from the parent `BasePart` used when sensing other parts. The page does not publish a default.

`SensedPart` is the `BasePart` the sensor hit. `HitNormal` is the surface normal at that hit. The page does not publish a default for either.

## Links
[[Humanoid Basics]] · [[Humanoid HipHeight and FloorMaterial]] · [[Character Controller Library]] · [[Buoyancy Sensor]] · [[Building and Physics]]

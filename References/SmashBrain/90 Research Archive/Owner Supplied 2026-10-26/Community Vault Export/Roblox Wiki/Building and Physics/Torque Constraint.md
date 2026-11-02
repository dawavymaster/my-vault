> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Torque Constraint

> [!success] Checked 2026-10-22
> [Torque](https://create.roblox.com/docs/reference/engine/classes/Torque).

A `Torque` constraint applies a constant torque at the assembly's center of mass. Nothing else opposing it means the spin keeps speeding up. For a steady spin, use [[LinearVelocity and AngularVelocity]]. For one impulse, set `AssemblyAngularVelocity` and do not leave the constraint on.

`Torque` is a `Vector3` for strength and direction. `RelativeTo` defaults to `Attachment0`, so the torque turns with that attachment. `World` stays on the world axes. `Attachment1` follows the second attachment.

## Links
VectorForce · [[LinearVelocity and AngularVelocity]] · [[Attachments]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

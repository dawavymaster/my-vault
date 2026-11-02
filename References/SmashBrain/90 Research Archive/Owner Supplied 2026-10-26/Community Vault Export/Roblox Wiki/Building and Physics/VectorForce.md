> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VectorForce

> [!success] Released
> Checked 2026-10-22. [VectorForce](https://create.roblox.com/docs/physics/constraints/vector-force).

`VectorForce` pushes an assembly with a constant force. The `Vector3` is the direction and strength.

- By default the force is applied at `Attachment0`. If that point is not the center of mass, the part also spins. `ApplyAtCenterOfMass` moves the push to the center of mass.
- `RelativeTo = Attachment0` (default) turns with that attachment, like a rocket nozzle.
- `RelativeTo = World` stays on the world axes, like wind.
- `RelativeTo = Attachment1` follows the second attachment.

A constant force with nothing opposing it accelerates forever. For a steady speed use [[LinearVelocity and AngularVelocity]]. For a one-time kick, set `AssemblyLinearVelocity` and do not leave the constraint on.

## Links
[[LinearVelocity and AngularVelocity]] · [[AlignPosition and AlignOrientation]] · [[Roblox Constraints Overview]] · [[Attachments]] · [[Building and Physics]]

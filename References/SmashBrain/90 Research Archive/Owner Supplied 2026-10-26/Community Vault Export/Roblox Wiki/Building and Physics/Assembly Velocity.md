> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Assembly Velocity

> [!success] Checked 2026-10-22
> [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).

`AssemblyLinearVelocity` is how fast the assembly's center of mass is moving, in studs per second. `AssemblyAngularVelocity` is the spin in radians per second, and it is the same at every point of the assembly. Neither property saves with the place.

`GetVelocityAtPosition` is the linear speed at a point that is not the center of mass. The page prefers a VectorForce or `ApplyImpulse` over writing the linear velocity, and a [[Torque Constraint]] or `AngularVelocity` over writing the spin.

A server-owned part ignores a client write. Change it from a server script. A part the client already owns can be changed from either side.

`AssemblyRootPart` is nil when the part is not in `Workspace`. See [[Physics Assemblies]].

## Links
[[Physics Assemblies]] · VectorForce · [[Torque Constraint]] · [[LinearVelocity and AngularVelocity]] · [[Network Ownership of Parts]] · [[Building and Physics]]

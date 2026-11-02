> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LineForce

> [!success] Checked 2026-10-22
> [LineForce](https://create.roblox.com/docs/reference/engine/classes/LineForce).

`LineForce` pushes along the line between two attachments. The direction changes as the attachments move. By default only the parent of `Attachment0` is pushed, and the force is applied at that attachment. `Attachment1` is only the aim point.

`ApplyAtCenterOfMass` moves the push, and the start of the line, to the center of mass. `ReactionForceEnabled` also pushes the parent of `Attachment1` equally in the opposite direction.

`InverseSquareLaw` multiplies `Magnitude` by the inverse square of the distance, so the force gets stronger as the attachments get closer. `MaxForce` only applies in that mode. Set it, or the force is unbounded when the attachments meet.

## Links
VectorForce · [[Torque Constraint]] · [[Attachments]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

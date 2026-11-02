> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RopeConstraint and SpringConstraint

RopeConstraint keeps two attachments no farther apart than a length; SpringConstraint pulls them toward a rest length with springiness. RodConstraint is the rigid fixed-distance cousin.

- **Rope:** `Length` is the maximum separation in studs. The attachments can come closer than that and can still rotate freely. `Restitution` is the bounce at full length, from 0 to 1. Checked 2026-10-22 on [RopeConstraint](https://create.roblox.com/docs/reference/engine/classes/RopeConstraint).
- **Winch:** `WinchEnabled` reels toward `WinchTarget`. `WinchSpeed` must be positive. A negative speed becomes 0 and does not reverse the winch. `WinchForce` is the cap and `WinchResponsiveness` is how sharply it reaches the target.
- **Spring:** `FreeLength` is the rest length. Attachments farther apart are pulled together. Attachments closer together are pushed apart. `Damping` of 0 oscillates forever. `Stiffness` is the strength. `MaxForce` caps a spring that would otherwise blow up. Checked 2026-10-22 on [SpringConstraint](https://create.roblox.com/docs/reference/engine/classes/SpringConstraint).
- **Spring limits:** `LimitsEnabled` stops the attachments at `MinLength` and `MaxLength` with no bounce. For a bounce at the end, add a [[HingeConstraint and PrismaticConstraint|prismatic constraint]] or a rope. `Coils` is visual only and only accepts 0 to 8.
- **Rod:** a rod holds a fixed distance, unlike a rope's maximum. See [[RodConstraint]].
- **Gotcha:** a spring or a rod joined to an anchored part is not locally simulated when a player interacts with the free part. The same rule is on [[HingeConstraint and PrismaticConstraint]].
- **Gotcha:** a rope does not collide. Use a chain of parts or a [[Beams|Beam]] for the look.

## Links
[[Building and Physics]] · [[RodConstraint]] · [[Roblox Constraints Overview]] · [[HingeConstraint and PrismaticConstraint]] · [[Attachments]] · [[Beams]] · [[Part Mass and AssemblyMass]] · [[Roblox Wiki]]

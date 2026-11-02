> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UniversalConstraint

> [!success] Checked 2026-10-22
> [UniversalConstraint](https://create.roblox.com/docs/reference/engine/classes/UniversalConstraint).

A universal constraint keeps two axes perpendicular. It is tighter than a [[BallSocketConstraint]] and looser than a hinge by one degree of freedom. The class page's examples are a drive shaft and a robot joint.

`LimitsEnabled` defaults to false. When it is true, `MaxAngle` is the cone around `Attachment0`'s primary axis, in degrees, and the default is 45. `Restitution` is the bounce at that cone, from 0 to 1, and the default is 0.

`Radius` only changes the Studio visualization. The default is 0.2 studs.

## Links
[[BallSocketConstraint]] · [[HingeConstraint and PrismaticConstraint]] · [[Attachments]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

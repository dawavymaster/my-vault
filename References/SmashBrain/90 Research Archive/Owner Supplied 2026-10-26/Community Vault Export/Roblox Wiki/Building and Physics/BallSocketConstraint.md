> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BallSocketConstraint

> [!success] Checked 2026-10-22
> [BallSocketConstraint](https://create.roblox.com/docs/reference/engine/classes/BallSocketConstraint).

The two attachments stay in the same position and can spin on every axis. `LimitsEnabled` restricts tilt to a cone: `Attachment1` cannot rotate past `UpperAngle` from `Attachment0`. `Restitution` is the bounce at that cone and is limited to 0–1.

Twist is separate. `TwistLimitsEnabled` uses `TwistLowerAngle` and `TwistUpperAngle`. The twist angle is the angle between the two attachments' Y axes.

`MaxFrictionTorque` is how hard the socket resists spinning. It does not save with the place. Set it from a script if a ragdoll joint should not spin freely.

The same player rule as a hinge applies. A free part joined to an anchored part, or to a part connected to an anchored part, is not locally simulated when a player interacts with it.

[[IK Joint Constraints]] uses a ball socket for the wrist cone.

## Links
[[UniversalConstraint]] · [[HingeConstraint and PrismaticConstraint]] · [[IK Joint Constraints]] · [[Attachments]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

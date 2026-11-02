> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HingeConstraint and PrismaticConstraint

HingeConstraint lets parts rotate around one axis; PrismaticConstraint lets them slide along one axis. Both can be free, motorised or servo-driven.

- **Hinge:** the two attachments stay in the same place and their X axes point the same way. Checked 2026-10-22 on [HingeConstraint](https://create.roblox.com/docs/reference/engine/classes/HingeConstraint).
- **Hinge Motor:** `ActuatorType = Motor` tries to reach `AngularVelocity`, limited by `MotorMaxAcceleration` and `MotorMaxTorque`.
- **Hinge Servo:** `TargetAngle` is degrees. `AngularSpeed` is radians per second. `ServoMaxTorque` is the cap while it turns toward that angle.
- **Prismatic:** slides on one axis and cannot rotate. The attachment X axes are collinear and point opposite ways. The Y axes stay parallel. It inherits actuator, limits, and speed from SlidingBallConstraint. `SoftlockServoUponReachingTarget` is deprecated.
- **Limits:** `LimitsEnabled` limits free spinning and actuated motion. Hinge uses `LowerAngle` / `UpperAngle`. Prismatic uses `LowerLimit` / `UpperLimit`.
- **Gotcha:** if the hinge joins a free part to an anchored part, or to a part connected to an anchored part, that free part is not locally simulated when a player interacts with it.
- **Gotcha:** torque or force too low and nothing moves. For a guaranteed-smooth elevator, move an anchored part with TweenService.

## Links
[[Building and Physics]] · [[Roblox Constraints Overview]] · [[Attachments]] · [[RopeConstraint and SpringConstraint]] · [[Part Mass and AssemblyMass]] · TweenService · [[Roblox Wiki]]

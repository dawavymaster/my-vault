> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CylindricalConstraint

> [!success] Checked 2026-10-22
> [CylindricalConstraint](https://create.roblox.com/docs/reference/engine/classes/CylindricalConstraint).

A cylindrical constraint slides and rotates. The slide follows the X axis of `Attachment0`. The rotation is centered on `Attachment1` and angled off that slide. A prismatic constraint cannot rotate. A hinge cannot slide. This one does both.

Rotation has its own `AngularActuatorType`:

- **Motor** tries to reach `AngularVelocity`, limited by `MotorMaxAngularAcceleration` and `MotorMaxTorque`.
- **Servo** turns toward `TargetAngle`. `AngularSpeed` is unsigned and in radians per second, so the servo always moves toward the target. `AngularResponsiveness` and `ServoMaxTorque` control how hard it turns. Torque units on this property are mass × studs² / second².

The linear actuator is the same family as a prismatic constraint: motor velocity and force, or a servo target position. See [[HingeConstraint and PrismaticConstraint]].

## Links
[[HingeConstraint and PrismaticConstraint]] · [[Roblox Constraints Overview]] · [[Attachments]] · [[Building and Physics]]

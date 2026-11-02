> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# IK Joint Constraints

> [!success] Released
> Checked 2026-10-22. [Inverse kinematics](https://create.roblox.com/docs/animation/inverse-kinematics).

[[IKControl]] will bend an elbow or a wrist through itself unless a constraint blocks that pose.

The constraint and the IKControl have to agree:

- `Attachment0` and `Attachment1` sit on the same parts as the joint's `Motor6D` `Part0` and `Part1`.
- Those attachments' relative positions match the Motor6D `C0` and `C1`.
- The constraint and the IKControl share the same parent Model.

R15 already has `LeftElbowRigAttachment` on the upper and lower arm. The docs' elbow is a `HingeConstraint` whose extra attachments point their yellow axis along the bend. If the constraint draws a red arrow, the two attachment orientations do not match.

The wrist example is a `BallSocketConstraint` with `LimitsEnabled` and `UpperAngle = 80`. The green cone is the allowed swing. Point `Attachment0`'s axis toward the fingertips.

A red arrow or a cone aimed the wrong way is a setup bug, not an IK bug. Fix the attachments before you tune `Weight`.

## Links
[[IKControl]] · [[HingeConstraint and PrismaticConstraint]] · [[BallSocketConstraint]] · [[Attachments]] · [[Motor6D Joints]] · [[R6 and R15 Rigs]] · [[Building and Physics]]

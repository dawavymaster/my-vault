> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Constraints Overview

Constraints connect parts (usually via Attachments) and tell the physics engine how they may move relative to each other. The body-mover class pages are still published. See [[Body Movers]].

- **Rigid:** [[Weld and WeldConstraint]], [[RigidConstraint]], [[Motor6D Joints]] (animated). A constraint on a bone follows the bone's animated pose.
- **Mechanical:** [[HingeConstraint and PrismaticConstraint|Hinge, Prismatic]], [[CylindricalConstraint]], [[BallSocketConstraint]], [[UniversalConstraint]].
- **Ropes and springs:** [[RopeConstraint and SpringConstraint|Rope and Spring]], [[RodConstraint]].
- **Movers:** [[AlignPosition and AlignOrientation]], [[LinearVelocity and AngularVelocity]], VectorForce, [[Torque Constraint]].
- **Other:** [[NoCollisionConstraint]] (one pair ignores each other; they still hit the world), [[Plane Constraint]], [[LineForce]].
- **Visible:** `Visible` shows them in-game for debugging; Studio's Model tab > Constraints shows details.
- **Gotcha:** constraints only act on unanchored parts; an anchored part acts as a fixed anchor.

## Links
[[Building and Physics]] · [[Body Movers]] · [[Attachments]] · [[Roblox Physics]] · [[Physics Assemblies]] · [[Weld and WeldConstraint]] · [[AlignPosition and AlignOrientation]] · [[Roblox Wiki]]

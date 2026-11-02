> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BreakJoints and MakeJoints

> [!success] Checked 2026-10-22
> [Model](https://create.roblox.com/docs/reference/engine/classes/Model), [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace), and [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).

`Model:MakeJoints` is deprecated. It builds surface joints from [[Surface Types|`SurfaceType`]]. The page says to use a [[Weld and WeldConstraint|WeldConstraint]] or a [[HingeConstraint and PrismaticConstraint|HingeConstraint]] instead.

`Workspace:MakeJoints` and `Workspace:BreakJoints` are also deprecated. The Workspace methods take an array of parts, and the class page says they can only be used in plugins.

`Model:BreakJoints` is not marked deprecated on the Model page. It breaks surface connections, `WeldConstraint`s, welds, and other `JointInstance`s. Calling it on a player character kills the humanoid, because the character relies on the neck joint. Recreating those joints with `MakeJoints` only restores joints that came from surfaces, and the parts may no longer be touching.

`BasePart:BreakJoints` is deprecated on the BasePart page. The replacement is to walk `GetJoints` and `Destroy` the joints you want gone. It breaks surface connections, including `Weld` and other `JointInstance`s. The BasePart page does not say this call kills a humanoid.

`BasePart:MakeJoints` is also deprecated. It builds the old surface joints: Smooth makes none, Glue makes a Glue, Weld joins any surface except Unjoinable, and Studs, Inlet, or Universal make a Snap with either of the other two. Hinge and Motor surfaces make Rotate and RotateV. The page says to use a WeldConstraint or a HingeConstraint instead. The signature takes no arguments, and the same description shows `part:MakeJoints({part1, part2, part3})`. Those two do not agree.

## Links
[[Connected Parts and Joints]] · [[Surface Types]] · [[Weld and WeldConstraint]] · [[HingeConstraint and PrismaticConstraint]] · [[Humanoid Basics]] · [[Building and Physics]]

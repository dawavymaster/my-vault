> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Connected Parts and Joints

> [!success] Checked 2026-10-22
> [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).

`GetConnectedParts(recursive)` returns parts joined to this part by a rigid joint. `recursive` defaults to false. True returns the whole rigid assembly. The rigid types named on the page are Weld, Snap, ManualWeld, Motor, Motor6D, and WeldConstraint. A hinge is not in that list.

`GetJoints()` returns joints and constraints that are active in the simulation. A joint becomes active only when both parts are in the same simulated container, such as `Workspace` or one `WorldModel`. A part in `ServerStorage`, or in a different `WorldModel`, leaves the joint out of the array even though the joint instance still exists.

The parameter cell for `recursive` on the class page is mislabeled as the return table. The method description above it is the rule to follow.

## Links
[[Weld and WeldConstraint]] · [[Motor6D Joints]] · [[HingeConstraint and PrismaticConstraint]] · [[Physics Assemblies]] · [[WorldModel]] · [[Building and Physics]]

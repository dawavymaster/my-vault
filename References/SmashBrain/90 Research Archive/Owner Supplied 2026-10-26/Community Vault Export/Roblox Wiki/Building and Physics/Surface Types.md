> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Surface Types

> [!success] Checked 2026-10-22
> [SurfaceType](https://create.roblox.com/docs/reference/engine/enums/SurfaceType) and [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).

Each face has a `SurfaceType`: `TopSurface` is +Y, `BottomSurface` is -Y, `RightSurface` is +X, `LeftSurface` is -X, `FrontSurface` is -Z, and `BackSurface` is +Z. The face properties say two faces placed next to each other may create a joint. The pairing rules are on `BasePart:MakeJoints`, which is deprecated. They are recorded on [[BreakJoints and MakeJoints]].

The enum page lists Smooth, Glue, Weld, Studs, Inlet, Universal, Hinge, Motor, SteppingMotor, and SmoothNoOutlines, and publishes no description of those names. The MakeJoints text also names Unjoinable. That name is not on the enum page.

`BackParamA`, `BackParamB`, and the other face parameters are deprecated and hidden. So are the `SurfaceInput` properties. The MakeJoints deprecation says to use a `WeldConstraint` or a `HingeConstraint` instead of that method. It does not name a replacement for the `SurfaceType` property itself.

## Links
[[BreakJoints and MakeJoints]] · [[Weld and WeldConstraint]] · [[HingeConstraint and PrismaticConstraint]] · [[BaseParts]] · [[Building and Physics]]

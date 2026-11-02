> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Beam Width

> [!success] Checked 2026-10-22
> [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam). Width is studs and changes in a straight line from one end to the other. The page publishes no default and no width cap.

`Width0` is the width at `Attachment0`, in studs. `Width1` is the width at `Attachment1`, in studs. The width changes linearly from `Width0` to `Width1`. Both are floats, a script can read and write them, and both save.

`CurveSize0` and `CurveSize1` set the two middle control points of the cubic Bézier. `CurveSize0` is studs from `Attachment0` along that attachment's positive X. `CurveSize1` is studs from `Attachment1` along that attachment's negative X. The `CurveSize1` sample places that point at the attachment position minus its right vector times `CurveSize1`, which is the same negative-X offset when the value is positive. Both are floats, a script can read and write them, and both save.

The page does not publish a default for any of the four. A scratch sample assigns `Width0` to 0.2, `Width1` to 2, `CurveSize0` to 2, and `CurveSize1` to -2. Those are sample values, not stated defaults. The page also publishes no width cap.

## Links
[[Beams]] · [[Attachments]] · [[Attachment and Bone]] · [[Building and Physics]]

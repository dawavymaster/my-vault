> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RodConstraint

> [!success] Checked 2026-10-22
> [RodConstraint](https://create.roblox.com/docs/reference/engine/classes/RodConstraint).

A rod keeps its attachments a fixed `Length` apart, in studs. A rope only sets a maximum, so the ends can come closer. A rod does not.

Both attachments can rotate freely until `LimitsEnabled` is true. Then `LimitAngle0` is the maximum angle between the rod and `Attachment0`, and `LimitAngle1` is the same limit for `Attachment1`. The two cones are independent.

A free part joined by the rod to an anchored part, or to a part connected to an anchored part, is not locally simulated when a player interacts with it.

`Thickness` only changes the visualization.

## Links
[[RopeConstraint and SpringConstraint]] · [[BallSocketConstraint]] · [[Attachments]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

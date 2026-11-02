> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DragDetector

> [!warning] Checked 2026-10-22
> [DragDetector](https://create.roblox.com/docs/reference/engine/classes/DragDetector). `MinDragAngle` and `MaxDragAngle` say they clamp translation, and they only apply when `DragStyle` is `RotateAxis`.

Parent a `DragDetector` under a `BasePart` or `Model`. It responds to mouse, touch, gamepad, and VR. Anchored parts and models stay where they are released. In Studio it works only while the Select, Move, Scale, and Rotate tools are off.

`Enabled` true responds to input. `Enabled` false does not. The page does not state a default.

`PermissionPolicy` defaults to `Everybody`. `SetPermissionPolicyFunction` is used only when the policy is `Scriptable`. That function receives the `Player` and the clicked `BasePart`.

`DragStart` fires when a drag begins. It passes the player, the cursor ray, the camera frame, the hit frame, and the clicked part. `DragContinue` fires while that drag continues. `DragEnd` fires on release and passes only the player. `RunLocally` false, the default, sends those three events to the server, which moves the object and replicates the result. `RunLocally` true handles them on the client and does not replicate them.

`ReferenceInstance` is the frame motion is expressed in. A `PVInstance` uses its pivot. An `Attachment` uses its world `CFrame`. If it is nil, or it is neither of those, the frame is the pivot of the parent `BasePart` or `Model`. `GetReferenceFrame` returns that `CFrame`. When `ReferenceInstance` is set, `DragFrame` is the pivot relative to that frame. Otherwise `DragFrame` is the pivot relative to where it was when the drag began.

`Axis` is the primary axis in that reference frame. For `TranslateLine` it is the direction. For `TranslatePlane` it is the plane normal. For `RotateAxis` it is the spin axis. `Orientation` is the YXZ rotation of those axes, and changing either one updates the other. Linear translation and axial rotation use the reoriented Y axis. Planar translation uses the XZ plane. `Axis` does not save. `Orientation` does. `SecondaryAxis`, `WorldAxis`, and `WorldSecondaryAxis` do not save.

`MinDragTranslation` and `MaxDragTranslation` clamp a dimension only when the max is greater than the min. `MinDragAngle` and `MaxDragAngle` use that same comparison, say they clamp translation, and apply only to `RotateAxis`. None of the four is a physics constraint. `AddConstraintFunction` adds one. Higher priority takes precedence, the functions pass their results along, and both `CFrame`s are relative to the reference frame.

`MaxForce`, `MaxTorque`, `Responsiveness`, and `ApplyAtCenterOfMass` apply only when `ResponseStyle` is `Physical` and the parent is unanchored. `ApplyAtCenterOfMass` defaults to false, so the force is at the click. The page publishes no default and no stud speed for force, torque, or responsiveness. `TrackballRadialPullFactor` and `TrackballRollFactor` are 0 to 1 multipliers, and only for `RotateTrackball`.

This class inherits hover and click events from ClickDetector. This page does not restate their rules. Style names this page does not define are on [[DragDetector Styles and Limits]]. The other `PermissionPolicy` values are on [[DragDetector Permissions and Replication]].

## Links
ClickDetector · [[DragDetector Styles and Limits]] · [[DragDetector Permissions and Replication]] · [[BaseParts]] · [[Building and Physics]]

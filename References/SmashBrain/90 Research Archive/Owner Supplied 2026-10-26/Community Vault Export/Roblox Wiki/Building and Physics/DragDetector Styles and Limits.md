> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DragDetector Styles and Limits

> [!success] Released
> Checked 2026-10-22. [3D drag detectors](https://create.roblox.com/docs/ui/3D-drag-detectors).

`DragStyle` maps the cursor onto a line, a plane, or a rotation.

| Style | Motion |
|---|---|
| `TranslateLine` | Along `Axis`. Default axis is world Y. |
| `TranslatePlane` | The plane perpendicular to `Axis`. Default is the world XZ plane. |
| `TranslatePlaneOrLine` / `TranslateLineOrPlane` | The other mode while the modifier is held. |
| `TranslateViewPlane` | A plane that keeps facing the camera, updated during the drag. |
| `RotateAxis` | Spin about `Axis`. |
| `RotateTrackball` | Free tumble. Tune `TrackballRadialPullFactor` and `TrackballRollFactor`. |
| `BestForDevice` | Plane-or-line for mouse and gamepad, plane for touch, 6DOF for VR. |
| `Scriptable` | Your `SetDragStyleFunction`. |

`ReferenceInstance` is the pivot the drag is measured from. `Axis` and `Orientation` define that frame and update each other. If `ReferenceInstance` is nil, motion is in world space.

`ResponseStyle`:

| Style | What moves |
|---|---|
| `Geometric` | The part is placed on the proposed pose. An unanchored part is anchored for the drag and restored on release. |
| `Physical` | Anchored parts still move geometrically. Unanchored parts are pulled by forces. |
| `Custom` | The part does not move. `DragFrame` still updates. |

Physical pulls use `MaxForce` (default 10000000), `MaxTorque` (default 10000), and `Responsiveness` (default 10). `ApplyAtCenterOfMass` false applies the force at the click point.

`MinDragTranslation` / `MaxDragTranslation` and `MinDragAngle` / `MaxDragAngle` clamp the drag. They are not physics constraints. Always set `ReferenceInstance` when you use them. Without it, each new drag resets the limits to the part's current world pose.

The modifier defaults are LeftControl, ButtonR1, and the VR switch key. Change them with `KeyboardModeSwitchKeyCode`, `GamepadModeSwitchKeyCode`, and `VRSwitchKeyCode`.

## Links
[[DragDetector]] · [[AlignPosition and AlignOrientation]] · [[HingeConstraint and PrismaticConstraint]] · [[Building and Physics]]

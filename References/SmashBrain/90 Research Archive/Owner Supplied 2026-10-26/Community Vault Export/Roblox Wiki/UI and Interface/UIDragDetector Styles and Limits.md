> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIDragDetector Styles and Limits

> [!success] Released
> Checked 2026-10-22. [UI drag detectors](https://create.roblox.com/docs/ui/ui-drag-detectors).

`DragStyle` on a [[UIDragDetector]]:

| Style | Motion |
|---|---|
| `TranslateLine` | Along `DragAxis`. Default axis is `(1, 0)`. |
| `TranslatePlane` | Anywhere in the layer. |
| `Rotate` | Around the parent's absolute center, or around `ReferenceUIInstance` if that is set. |
| `Scriptable` | `SetDragStyleFunction` returns a `UDim2` and a rotation. |

`ReferenceUIInstance` changes the space of `DragUDim2`, `DragRotation`, and `DragAxis`.

`ResponseStyle` decides which part of `Position` is written:

| Style | Effect |
|---|---|
| `Offset` | Default. Writes `Position` offset. |
| `Scale` | Writes `Position` scale. |
| `CustomOffset` / `CustomScale` | The GuiObject does not move. `DragUDim2` still updates and the events still fire. |

`MinDragTranslation` and `MaxDragTranslation` are `UDim2` clamps. `MinDragAngle` and `MaxDragAngle` clamp rotation, and only matter for `Rotate` or a scriptable function that returns a rotation.

`BoundingUI` plus `BoundingBehavior` keeps the drag inside another GuiObject. `EntireObject` keeps the whole object inside. `HitPoint` only keeps the grab point inside. `Automatic` uses EntireObject when the object starts fully inside, and HitPoint when it does not.

`SelectionModeDragSpeed` caps translation as scale plus offset of the first ScreenGui or SurfaceGui. `SelectionModeRotateSpeed` caps degrees per second. `UIDragSpeedAxisMapping` is `XY` by default. `XX` or `YY` makes both axes use one axis's scale while offset stays per axis.

`AddConstraintFunction` can snap to a grid before the built-in limits run. Functions run from lowest priority number to highest.

A slider's usual setup is `ResponseStyle = Scale`, `DragStyle = TranslateLine`, and `BoundingUI` set to the track.

## Links
[[UIDragDetector]] · [[UDim2 Scale vs Offset]] · [[UI Frames]] · [[UI and Interface]]

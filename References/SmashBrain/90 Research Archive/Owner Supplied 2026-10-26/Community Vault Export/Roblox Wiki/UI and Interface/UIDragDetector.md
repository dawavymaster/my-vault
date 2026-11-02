> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIDragDetector

> [!success] Checked 2026-10-22
> [UIDragDetector](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector). Directions: [UIDragDetectorDragStyle](https://create.roblox.com/docs/reference/engine/enums/UIDragDetectorDragStyle). Bounds: [UIDragDetectorBoundingBehavior](https://create.roblox.com/docs/reference/engine/enums/UIDragDetectorBoundingBehavior).

Place a `UIDragDetector` under any `GuiObject` to drag that parent with every input, and no script. The class page does not publish a pixel cap.

## Drag directions

- `TranslatePlane` is 2D motion in the plane of the `LayerCollector`.
- `TranslateLine` is 1D motion along `DragAxis`. The axis is in the detector's local space unless `ReferenceUIInstance` is set, in which case it uses that instance's local space.
- `Rotate` turns about the absolute center of the parent `GuiObject`. If `ReferenceUIInstance` is set, it turns about that instance's absolute center.
- `Scriptable` uses the function passed to `SetDragStyleFunction`. If that function returns nil, the object does not move.
- `MinDragTranslation` and `MaxDragTranslation` apply only to `TranslateLine` and `TranslatePlane`. `MinDragAngle` and `MaxDragAngle` apply only to `Rotate`. They impede the proposed motion. They are not a constraint. The page does not say which style is the default.

## Reference

`ReferenceUIInstance` is a `GuiObject`. Its local space and absolute center are the reference space and origin. Setting it changes `DragUDim2`, `DragRotation`, and `DragAxis`.

`DragUDim2` is the current translation, in the detector's local space unless a reference is set. Offset or Scale depends on `DragRelativity`. `DragRotation` is degrees in the detector's local space unless a reference is set. With a reference, that rotation is in the reference's local space, measured from its positive X axis.

With no reference, `GetReferencePosition` returns the dragged object's immediate parent `GuiObject` position if one exists, otherwise the dragged object's own position. `GetReferenceRotation` uses the same split. With a reference set, both return that instance.

## Bounding

`BoundingUI` is a `GuiBase2d`. When it is set, `BoundingBehavior` chooses the limit:

- `Automatic` uses `EntireObject` when the object is fully inside, and `HitPoint` when part of it is outside.
- `EntireObject` keeps the whole dragged object inside `BoundingUI`.
- `HitPoint` bounds only the grab point and where that point goes after the drag.

> [!warning] BoundingUI and HitPoint disagree
> The `BoundingUI` paragraph says the parent `GuiObject` cannot be dragged outside, and a partly outside object uses the grab point only until the whole object is inside, after which it stays inside. That matches `Automatic`. `HitPoint` keeps bounding only the grab point. The class page states the stay-inside rule without naming `BoundingBehavior`.

## Parent GuiObject

The dragged object is the parent `GuiObject`. `DragSpace` of `Parent` moves it in its own parent's local space, including that parent's rotation. `LayerCollector` moves it in the layer collector's space. The page's one-pixel `UDim2` is an example, not a limit.

`SelectionModeDragSpeed` is the maximum translation speed, as Scale and Offset of the first ancestor `ScreenGui` or `SurfaceGui`. A value below 0 is clamped to 0. The page does not name `BillboardGui` for that speed.

## Links

[[UIDragDetector Styles and Limits]] · [[DragDetector]] · [[UI Frames]] · [[ScreenGuis]] · SurfaceGui · [[UI and Interface]]

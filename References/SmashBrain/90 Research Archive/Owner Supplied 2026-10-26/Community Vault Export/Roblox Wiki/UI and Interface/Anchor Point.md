> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Anchor Point

> [!warning] Checked 2026-10-22
> [GuiObject.AnchorPoint](https://create.roblox.com/docs/reference/engine/classes/GuiObject#AnchorPoint) and the [position and size guide](https://create.roblox.com/docs/en-us/ui/position-and-size#anchorpoint) it points to. The property page does not state the default the guide states.

`AnchorPoint` is a `Vector2`. It is ReadWrite, read and write security are both None, and it loads and saves. It is the origin of a `GuiObject`, relative to that object's absolute size. The origin is where `Position` places the element, and the rendered `Size` expands from it.

The property description and the dump do not state a default. The position and size guide says the default is `(0, 0)`, and that pair places the anchor in the top-left corner.

The property page's sample names `(0, 0)` top-left and `(1, 1)` bottom-right. The guide says the values are a fraction from `0` to `1`, relative to the size of the object. The property page says relative to absolute size. Neither page says a value outside that fraction is clamped, and neither describes `AnchorPoint` as a pixel offset.

`Position` says it is centered around `AnchorPoint`. `Rotation` is relative to the center of the object, not `AnchorPoint`.

Active, Interactable, and Selectable stay on [[GuiObject Active]].

## Links
[[UI and Interface]] · [[GuiObject Active]] · [[UDim2 Scale vs Offset]]

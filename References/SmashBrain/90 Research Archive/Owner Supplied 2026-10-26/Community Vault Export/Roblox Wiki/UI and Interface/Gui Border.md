> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gui Border

> [!success] Checked 2026-10-22
> [GuiObject.BorderSizePixel](https://create.roblox.com/docs/reference/engine/classes/GuiObject#BorderSizePixel) and [GuiObject.BorderMode](https://create.roblox.com/docs/reference/engine/classes/GuiObject#BorderMode). The layout items are on [BorderMode](https://create.roblox.com/docs/reference/engine/enums/BorderMode).

`BorderSizePixel` is an int. It is how wide the `GuiObject` border renders, in pixels. It is ReadWrite, read and write security are both None, and it loads and saves. Setting it to `0` disables the border. The page does not publish a default, and it does not publish a pixel cap. The hover sample assigns `2`, then `1`. Those are example writes.

`BorderMode` chooses how that border is laid out relative to the object's dimensions. It is ReadWrite, security None, and it loads and saves. The property page does not publish a default. The enum page does not name one either.

- `Outline` (0). As `BorderSizePixel` increases, the border grows outward. The dimensions of the contents do not change.
- `Middle` (1). The border grows evenly inward and outward. The contents are reduced at a 1:1 ratio.
- `Inset` (2). The border grows evenly inward only. The contents are reduced at a 1:2 ratio.

Both property texts say UIStroke can override the property. Rotation and the clips conflict stay on [[Gui Rotation]].

## Links

[[Gui Rotation]] · UIStroke · [[UI and Interface]]

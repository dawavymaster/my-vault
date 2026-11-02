> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stroke Thickness

> [!success] Checked 2026-10-22
> [UIStroke.Thickness](https://create.roblox.com/docs/reference/engine/classes/UIStroke#Thickness) on the [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke) class page. The measurement items are on [StrokeSizingMode](https://create.roblox.com/docs/reference/engine/enums/StrokeSizingMode).

`Thickness` is a float. It is how thick the stroke is. The page says it is measured in pixels (default) or scaled relative to the parent, depending on `StrokeSizingMode`. It is `ReadWrite`, read and write security are both `None`, thread safety is `ReadSafe`, and the capability is `UI`. It loads and it saves.

The page does not publish a numeric default. It does not publish a range. The samples assign `4` and `12`. Those are example writes. The page does not say a value outside any span is clamped.

`FixedSize` (0) measures thickness in pixels. `ScaledSize` (1) makes thickness relative to the parent's minimum width or height. On text, that relative thickness is relative to the font size. The enum page does not name a default item. The thickness sentence is the one that calls pixels the default measurement.

The page says to be mindful of tweening this property when the stroke is on a text object. That renders and stores many glyph sizes each frame, and it can cause performance issues or text flickering.

The rectangular border color stays on [[Border Color]]. Width of that border stays on [[Gui Border]].

## Links

[[Border Color]] · [[Gui Border]] · UIStroke · [[UI and Interface]]

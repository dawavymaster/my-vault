> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Highlight Color

> [!success] Released
> Checked 2026-10-22. [Highlight.FillColor](https://create.roblox.com/docs/reference/engine/classes/Highlight#FillColor), [Highlight.OutlineColor](https://create.roblox.com/docs/reference/engine/classes/Highlight#OutlineColor), [Highlight.FillTransparency](https://create.roblox.com/docs/reference/engine/classes/Highlight#FillTransparency), and [Highlight.OutlineTransparency](https://create.roblox.com/docs/reference/engine/classes/Highlight#OutlineTransparency).

The interior and the outline are separate. What the highlight adorns stays on [[Highlight Adornee]]. Whether it draws through a wall stays on [[Highlight Depth]]. The client slot limit stays on Highlight.

- `FillColor` is the `Color3` of the interior. `OutlineColor` is the `Color3` of the outline. Both save. Neither property page publishes a default. The sample labels `[255, 100, 50]`, `[0, 255, 125]`, and `[75, 150, 255]` are examples. The page does not call them defaults.
- `FillTransparency` is a float. The page says any value between the default of `0` (opaque) and `1` (invisible). It saves. `0` covers the object's existing color. Higher values let more of that color show. The page does not say a value outside `0`–`1` is clamped.
- `OutlineTransparency` is a float between `0` (opaque) and `1` (transparent). It saves. The page does not call `0` the default.

The class description's picture row labels one column "White outline, 50% red interior" and another "Yellow outline, black interior." Those labels are not on the color property pages, and the property pages do not call either pair a default.

## Links
[[Highlight Adornee]] · [[Highlight Depth]] · Highlight · [[Building and Physics]]

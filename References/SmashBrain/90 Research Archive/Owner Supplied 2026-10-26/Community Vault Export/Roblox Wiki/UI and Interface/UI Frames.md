> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Frames

A Frame is the plain rectangle GuiObject used as a container, background panel or spacer; most UI is a tree of Frames holding text and images.

- **Key properties:** `Size`, `Position`, [[AnchorPoint]], `BackgroundColor3`, `BackgroundTransparency`, `BorderSizePixel`, `ClipsDescendants`, `Visible`, `LayoutOrder`, [[GuiObject AutomaticSize]].
- **How to use:** a window = Frame (background) + title TextLabel + close ImageButton + content Frame with a layout.
- **Modern styling:** set `BorderSizePixel = 0` and use UICorner and UIStroke instead of the old border.
- **Invisible containers:** frames with `BackgroundTransparency = 1` are cheap organisers for layouts and padding.
- **Gotchas:**
  - `ClipsDescendants` clips to the rectangle only and ignores UICorner rounding; use a CanvasGroup for rounded clipping.
  - `Visible = false` hides children too and removes the frame from [[UI Layouts]] flow.
  - Deep nesting of empty frames adds layout work; flatten where you can ([[UI Performance]]).

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGuis]] · [[UDim2 Scale vs Offset]] · [[AnchorPoint]] · UICorner · [[UI Layouts]] · CanvasGroup

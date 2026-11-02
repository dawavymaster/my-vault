> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Layouts, UIFlexItem, UIScale and ScrollingFrame
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]])
Source: `roblox-docs/ui/ui-objects/UIListLayout-*, UIGridLayout-*, UITableLayout-*, UIFlexItem-*, UIScale-*, ScrollingFrame-*`
- Layout objects auto-place siblings: UIListLayout (row/column, tabs, shop lists), UIGridLayout (inventory slots, CellSize + CellPadding), UITableLayout (rows of rows).
- UIListLayout.Wraps + alignment lets labels flow to next line; set SortOrder = LayoutOrder and number children.
- UIFlexItem goes inside a child of a UIListLayout parent: FlexMode Grow/Shrink lets one item (e.g. slider bar) fill the leftover space while a value label keeps fixed size.
- UIScale.Scale multiplies the whole subtree: design at one size, then 0.5 or 2.0 scales it (also handy to tween pop-in).
- ScrollingFrame: CanvasSize (or AutomaticCanvasSize = Y) sets scroll area; pair with UIListLayout for long lists.
- Scroll bar has TopImage, MidImage, BottomImage you can reskin; ScrollBarThickness sets width.
- VerticalScrollBarInset = ScrollBar keeps content 100% minus bar width (no overlap); None lets the bar cover content.
- TextBox = player text input (name entry); read `.Text` on FocusLost.
- Build pattern: Frame -> UIListLayout tabs on top + ScrollingFrame of cards below (charm/spell shop example).
Related: [[d_udim2_anchor_layout_basics]] · [[ui_theme_system]] · [[d_nine_slice_images]]

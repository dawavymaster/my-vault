> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UDim2, AnchorPoint and Safe Screen Layout
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]])
Source: `roblox-docs/ui/misc/`, `roblox-docs/ui/ui-objects/ScreenGui*`, `StarterGui-To-PlayerGui.png`
- UDim2 = {XScale, XOffset},{YScale, YOffset}. Scale is a fraction of the parent (0.25 = 25%), Offset is raw pixels added on top.
- Use Scale for Size/Position so UI fits every screen; use Offset only for small fixed gaps or pixel-perfect icons.
- AnchorPoint (0-1, 0-1) picks which point of the element sits on Position. (0.5,0.5) + Position {0.5,0},{0.5,0} = perfectly centered, and it grows outward from the center.
- Corners: (0,0) top-left, (1,0) top-right, (1,1) bottom-right. Set anchor to the corner you pin to (e.g. (1,1) + Position {1,-16},{1,-16} for bottom-right HUD).
- ClipsDescendants on a rotated parent clips by the parent's unrotated box, not the rotated shape. Avoid rotating clipping frames.
- Keep clear of Roblox CoreGui spots: top-left Roblox menu button, chat (top-left), player list + health (top-right), backpack hotbar (bottom center).
- Mobile thumb zones: bottom-left and bottom-right corners are easy to reach; top-center of phones and the middle of tablets are hard. Put frequent buttons (sprint, jump, interact) bottom-right.
- Put ScreenGuis in StarterGui; on spawn each player gets a copy in PlayerGui. Edit PlayerGui from LocalScripts at runtime, not StarterGui.
- Multiple ScreenGuis: toggle with `Enabled`; stacking order uses `DisplayOrder` (higher draws on top). Only show one menu at a time.
- HSP: horror HUD stays tiny in corners, center screen kept clear for the forest.
Related: [[ui_theme_system]] · [[horror_ui_style]] · [[d_ui_layouts_flex_scroll]] · [[d_ui_modifiers_corner_stroke_gradient]]
Linked from: [[d_buttons_world_guis_prompts]] · [[d_path2d_ui_lines]] · [[n_ui_world_gui_gotchas]]

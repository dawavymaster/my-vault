> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UI Kit Anatomy (what a full game UI set contains)
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]] · [[skill_design_general]])
Source: `previews/*-user-interface/` (buttons, casual, mobile, idle, tycoon, roblox, minimal, fantasy, medieval)
- Every pro kit ships the same core set: panel frames (big + inner), title banner/ribbon, buttons (long, small square, round), sliders, toggles, checkboxes, dropdown, tabs, progress bars, slot grid, tooltip, popup with X close, icon sheet.
- Buttons always come in 3-4 states: Normal, Hover, Pressed, Disabled. In Roblox: one ImageButton + swap ImageColor3/Image on MouseEnter/MouseButton1Down, or tween Size 1.0 -> 0.95 on press.
- Frames are 9-slice: ImageLabel with ScaleType = Slice and SliceCenter set to the inner rect, so one 64-128px texture fits any panel size.
- Kits offer 4-5 accent recolors of one shape set (e.g. ember orange, arc cyan, nova purple, toxic green). Build gray/white art and tint with ImageColor3 instead of exporting each color.
- Common screens in previews: Main menu (PLAY / SETTINGS / QUIT stacked, left or right aligned), Shop grid with price under each item, Login/Profile card, Settings, Pause (Play/Restart/Options/Quit), Victory/Results, Daily rewards calendar, Inventory grid.
- Pause menu pattern: vertical stack of 4 equal buttons inside one framed panel, title strip on top, close X on the corner.
- Shop pattern: 3x2 card grid, icon centered, price + currency icon at bottom, one big green Buy button.
- Icon sheets are drawn at one fixed grid (16, 32 or 64 px) with one outline weight; never mix icon styles in one game.
- Mobile kits use chunky rounded buttons (min ~44px tap target) with a darker bottom lip for a 3D press look.
- HSP: keep kit small (frame, button, slider, toggle, slot) in one muted palette; 9-slice everything.
Related: [[ui_theme_system]] · [[horror_ui_style]] · [[c_ui_material_themes]] · [[d_nine_slice_images]] · [[c_settings_and_notifications_ui]]
Linked from: [[c_bars_combat_log_results]] · [[c_reward_celebration_vfx]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-hud-design
source: "Google Drive folder 'aihivemind' (brain/hud_design), imported 2026-10-23, scrubbed"
---
# Input Prompt Icons (Keyboard, Gamepad, Touch)
Skills: [[skill_hud_design]] (+ [[skill_ui_gui]], [[skill_player_movement]])
Source: `rai/style-refs/input-prompts/sheet-input-prompts-all-*.png` (Kenney Input Prompts, CC0)
- Kenney set has white-on-dark glyphs: every keyboard key (letters, F1-F12, Ctrl, Alt, Esc, Enter, arrows), mouse buttons (L/R/wheel highlighted red), gamepad sticks/buttons/d-pad, touch gestures.
- Each key exists filled and outline; use outline = idle, filled = pressed/held for feedback.
- Radial ring icons (empty to full, red fill) work as "hold to interact" progress; match ProximityPrompt HoldDuration.
- Show the prompt that fits the device: check UserInputService.PreferredInput (or GamepadEnabled/TouchEnabled) and swap the ImageLabel image when it changes.
- For ProximityPrompt, set Style = Custom and draw your own billboard with these icons to fit the game theme.
- Keep glyphs mono white so one ImageColor3 tint matches any palette; red is reserved for the active part (button pressed, cancel X, blocked circle).
- Size: 32-48px on PC, at least 64px tap targets on mobile.
- HSP: show E (PC), ButtonX (gamepad) or a tap circle for flashlight/doors/pickups; use the hold-ring for barricading or opening locked stuff.
Related: [[b_one_layout_many_skins]] · [[horror_ui_extras]]
Linked from: [[a_simulator_hud_layout]] · [[b_kenney_cc0_ui_packs]] · [[j_client_input_text_loading]]

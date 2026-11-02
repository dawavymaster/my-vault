> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-hud-design
source: "Google Drive folder 'aihivemind' (brain/hud_design), imported 2026-10-23, scrubbed"
---
# Building a Custom Health Meter HUD
Skills: [[skill_hud_design]] (+ [[skill_ui_gui]] [[skill_scripting_luau]])
Source: `roblox-docs/tutorials/creating-hud-meters`, `roblox-docs/tutorials/creating-a-score-bar`, `roblox-docs/tutorials/UCT-Overview`
- Hierarchy: StarterGui > HUDContainer (ScreenGui) > UIPadding > MeterBar (Frame) > UICorner, UIStroke, InnerFill (Frame+UICorner), Icon (ImageLabel+UIAspectRatioConstraint).
- UIPadding 0,16 each side keeps HUD off screen edges; respect Device Safe Area (notch, CoreUI insets).
- MeterBar: UISizeConstraint MaxSize inf,20 so the bar stays slim on big screens.
- InnerFill Size X scale = health/maxHealth; rounded via UICorner CornerRadius 0.5,0.
- Icon (heart) larger than bar, overlapping left end, ZIndex 2.
- Hide default health bar: StarterPlayerScripts LocalScript SetCoreGuiEnabled(Health,false).
- Update script in StarterCharacterScripts listens to Humanoid.HealthChanged; color fill by percent.
- Score bar: Frame with ImageLabel (crown) + TextLabel; UIListLayout FillDirection Horizontal/Vertical.
- Test in Device Emulator (phone) before shipping.
Related: [[f_settings_menu_sliders]] · [[ui_theme_system]] · [[horror_ui_style]]
Linked from: [[f_ui_design_process_hierarchy]]

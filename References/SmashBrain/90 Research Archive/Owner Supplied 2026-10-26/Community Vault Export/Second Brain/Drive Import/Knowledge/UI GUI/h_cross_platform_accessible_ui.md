> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Cross-Platform and Accessible UI (Official Guidance)
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_publishing_growth]])
Source: `roblox-docs/publishing/cross-platform/*`, `publishing/accessibility/*`, `publishing/console/*`
- Size tokens by viewport (S/M/L): CenterMenu UDim2.fromScale(0.6,0.3)/(0.4,0.2)/(0.3,0.15); LeftCol (0.2,1)/(0.15,1)/(0.1,1). Smaller screens get bigger scale.
- Text min/max per viewport: S 10-20, M 14-28, L 18-36 (UITextSizeConstraint MinTextSize/MaxTextSize).
- Responsive layout: hotbar horizontal along bottom in landscape, stacks vertical on the side in portrait.
- Keep HUD small on large screens; on phones scale buttons up and push them to thumb zones.
- Console: inside TV safe area (54pt top/bottom, 96pt left/right of 1920x1080), 10-ft view needs ~1.5x size, every button reachable by gamepad selection; progressive disclosure (show fewer options per screen).
- Color: never rely on color alone (team picker red/purple/blue fails in grayscale) - add symbols (sun/moon/snowflake).
- Contrast: number text on a busy gradient must stay high contrast; low-contrast blue on blue is unreadable.
- Respect PreferredTransparency (GuiService) - scale background transparency by player setting; keep labels readable at full opacity.
- Respect PreferredTextSize: layouts must not clip when text grows (test small and large).
Related: [[ui_theme_system]] · [[horror_ui_style]] · [[h_monetization_store_patterns]]
Linked from: [[h_localization_workflow]] · [[h_publishing_flow_reach]] · [[j_client_input_text_loading]] · [[k_topbarplus_icons]] · [[n_ui_world_gui_gotchas]]

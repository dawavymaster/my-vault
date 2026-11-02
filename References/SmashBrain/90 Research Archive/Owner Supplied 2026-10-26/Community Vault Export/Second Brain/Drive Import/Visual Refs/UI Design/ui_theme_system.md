> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - visual-ref
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (refs/ui_design), imported 2026-10-23, scrubbed"
---
# UI theme = one layout, swap the palette
Skills: [[skill_ui_gui]] [[skill_color_theory]]

Back to [[refs_index]] · source: `style-refs/*/mockup-*.png` (horror, survival, studs studied)

- The style-refs use the **same 9 screens** (HUD, shop, inventory, leaderboard, settings, loading, reward, dialogue, palette) and only swap the palette + font. So: build a UI once with named colour tokens, then re-skin.
- **Palette = 8 slots:** background, background 2, panel, panel 2, stroke, accent 1, accent 2, text. Plus 4 **button states:** normal, hover, pressed, locked (grey).
- **Examples:**
  - Horror: bg `#080808`, panels near-black red `#1A0F0F`, accent blood red `#B3202A` + khaki `#8C8F6A`, text bone `#CFC7B8`.
  - Survival: bg dark green `#102822`, accent ochre `#D89C3C` + leaf green `#7FB069`.
  - Studs: blue `#2B90FF`, white panels, yellow `#FFD23F` + coral `#FF5A40`, dark navy stroke `#18182F`, thick outlines + stud dot texture.
- **Layout habits:** currency pills top-left, menu buttons stacked on the left, quest card top-right, health/stamina bars bottom centre. Popups have a solid header bar in the accent colour + an X in the top right.
- **Reward screen:** sun-ray burst behind the card. Cheap + reads as "win".
- **Loading screen:** big title, thin progress bar, and a "TIP" box under it.
- In Roblox: keep the colours in one ModuleScript (`Theme.lua`) and use UIStroke + UICorner on everything.

Related: [[horror_ui_style]] · [[horror_ui_extras]] · hsp_config (not imported)
Linked from: [[a_glossy_outline_icons]] · [[a_simulator_hud_layout]] · [[a_stud_ui_kit_themes]] · [[b_genre_ui_palettes_hex]] · [[b_genre_ui_style_catalog]] · [[b_one_layout_many_skins]] · [[c_settings_and_notifications_ui]] · [[c_ui_kit_anatomy]] · [[c_ui_material_themes]] · [[d_nine_slice_images]] · [[d_style_editor_tokens_themes]] · [[d_udim2_anchor_layout_basics]] · [[d_ui_layouts_flex_scroll]] · [[d_ui_modifiers_corner_stroke_gradient]] · [[f_hud_meter_build]] · [[f_settings_menu_sliders]] · [[g_roblox_font_picks]] · [[g_ui_flex_layout_safe_areas]] · [[h_cross_platform_accessible_ui]] · [[k_reactive_ui_fusion_react]]

Second Brain: Skill - UI and GUI

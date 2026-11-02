> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# One UI Layout, Many Skins
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_design_general]])
Source: `rai/style-refs/*/mockup-*.png` (18 styles x 9 screens)
- All styles use the SAME layout; only tokens change (colors, corner radius, stroke width, bg pattern, font). Build layout once, skin via a Theme module.
- Standard screen set for a Roblox game: HUD, Shop, Inventory, Settings, Loading, Reward, Leaderboard, Dialogue, (Palette sheet for dev).
- HUD: top-left title + 3 pills (coins, gems, level) with round icon; left column of menu buttons (Shop, Pets, Quests, Settings); top-right Quest card with 3 progress bars; bottom-center Health bar + XP bar.
- Shop: modal with colored header bar + close X in top-right, 3x2 grid of item cards (icon circle, name, price tag button).
- Inventory: grid of slots (6 cols) left + detail panel right (big icon, name, 3 stat bars, Equip button). Empty slots keep the outline so the grid reads full.
- Settings: label left, slider or toggle right, Save button at the bottom. Reward: burst rays behind a card, icon, amount, Claim button.
- Leaderboard: header bar, rows with rank, avatar dot, name, score; highlight the local player row in accent2.
- Loading: big game logo, thin progress bar + %, tip box below. Dialogue: speaker portrait circle + name tab above a bottom box, two choice buttons (Accept / Not now).
- Every button has 4 states: Normal (accent), Hover (accent2), Pressed (dark panel/inverted), Locked (grey). Swap BackgroundColor3 on MouseEnter/MouseButton1Down.
- Style knobs: kawaii/candy/cartoon = UICorner ~12-16px + thick white/pink UIStroke; cyberpunk/dark-pro/sports = 0-4px corners + 1-2px thin stroke; retro pixel = square corners + white 2px border.
- Background texture sells the theme cheap: burst rays (anime), grid (cyberpunk), waves (pirate), hex (tycoon/TD), stars (space), speed lines (speed), clouds (simulator), snow (winter).
- HSP idea: reuse this exact layout with the survival/horror tokens; keep the HUD minimal in-game and show the full menu set only in the lobby.
Related: [[b_genre_ui_palettes_hex]] · [[ui_theme_system]] · [[b_genre_ui_style_catalog]]
Linked from: [[a_stud_ui_kit_themes]] · [[b_input_prompts_platform]] · [[b_kenney_cc0_ui_packs]] · [[d_style_editor_tokens_themes]] · [[f_settings_menu_sliders]]

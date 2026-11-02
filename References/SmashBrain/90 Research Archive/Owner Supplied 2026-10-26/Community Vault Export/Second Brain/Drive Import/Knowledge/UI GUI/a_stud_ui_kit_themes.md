> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Stud UI Kit: One Layout, Six Color Themes
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_color_theory]])
Source: `visual-refs/studs-ui/original/stud-*-{elements,hud,inventory,leaderboard,reward,settings,shop,textures}.png`
- Kit pieces: buttons (play/buy/pressed/locked), title bars, progress bars, currency pills (coins/gems/tickets), icon set, HUD, inventory grid, leaderboard, reward popup, settings, shop.
- Background: saturated base color with a tiled stud dot pattern (lighter circles) — ImageLabel with ScaleType=Tile, TileSize ~ {0,24},{0,24}.
- Panels: white/very light fill, thick black outline (UIStroke 3px, color #111), small corner radius (UICorner 4-6px), yellow title strip on top.
- Close button: small red/yellow square with black "X" in top-right of title bar.
- Accent pair per theme: blue base → yellow + red accents; dark #1E2030 base → yellow + light blue; green/orange/purple/red bases swap accents.
- Fonts: pixel/retro caps (Roblox: FredokaOne or Arcade-like Font.Arcade) with wide letter spacing.
- Shop: 3x2 card grid (UIGridLayout), each card = round icon + name + colored price pill.
- Inventory: 6x4 slot grid left, detail card right (big icon, stat bars, EQUIP button).
- Leaderboard: numbered rows, 2nd/highlighted row filled red to mark "you".
- Reward popup: centered card over radial sunburst rays, big icon, "CLAIM" button.
- Settings: label left, slider (red fill) or toggle pill right, SAVE button bottom.
- Build theme as variables (base, accent1, accent2, panel) so swapping theme is one table change.
Related: [[ui_theme_system]] · [[b_one_layout_many_skins]] · [[a_simulator_hud_layout]] · [[a_glossy_outline_icons]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UI Design Process: Flow, Hierarchy, Placement
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]] [[skill_game_design]])
Source: `roblox-docs/tutorials/user-interface-design`, `roblox-docs/tutorials/gameplay-scripting`
- Start with a user flow chart: join -> pick loadout -> match -> tagged -> respawn -> results.
- Visual hierarchy triangle: objective at top center, player state at left/right edges, weapon info bottom center.
- Separate ScreenGuis per state: HUDGui, PickABlasterGui, ForceFieldGui, OutStateGui; toggle Enabled.
- Wireframe placeholders first, then final art; test on phone emulator.
- Picker carousel: left/right arrows + big SELECT button, gamepad hints on the edges.
- Crosshair + hitmarker as ImageLabels with UIAspectRatioConstraint in screen center.
- 3D world UI: SurfaceGui inside a prefab (CooldownBarPrefab) stored in ReplicatedStorage/Instances/Guis.
- Config via Attributes on the tool (damagePerHit, lasersPerBlast, secondsBetweenBlasts) - tweak without code.
- Objective banner: short goal text + team score bars under it.
Related: [[f_hud_meter_build]] · [[f_rounds_teams_loop]] · [[b_genre_ui_style_catalog]]

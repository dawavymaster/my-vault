> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-hud-design
source: "Google Drive folder 'aihivemind' (brain/hud_design), imported 2026-10-23, scrubbed"
---
# HUD Bars, Damage Readouts and Result Screens
Skills: [[skill_hud_design]] (+ [[skill_ui_gui]] · [[skill_combat]])
Source: `previews/animation-user-interface/06.gif, 12.gif` · `previews/idle-user-interface/09.png` · `previews/racing-user-interface/01.png` · `previews/tower-defense-user-interface/07.png` · `previews/fighting-user-interface/`
- Health shown 3 ways: heart icons (half hearts for small HP), segmented bar (count readable at a glance), smooth bar. Segments suit low max HP (3-10).
- Animated hearts: crack/shake + flash white when lost, pulse when low. In Roblox tween Size up 10% then back, and ImageColor3 to white for 0.05 s.
- Bar polish: dark track, colored fill, lighter "damage trail" fill that catches up 0.3 s later (two Frames, tween the back one slower).
- Combat log colors per damage type: fire red/orange, physical yellow, light purple, poison green, heal mint. Same colors on floating damage numbers.
- Summary line under log: total damage + crit rate; keeps numbers readable instead of spam.
- Results screen (racing kit): big "YOU WIN!", main stat large (time 1:20.21), best time smaller under it, reward row with icons + counts, one Continue button. Center everything.
- Tower defense HUD: top strip with lives, gold, wave counter as icon+number pairs; level select as numbered tiles with 0-3 stars.
- Fighting HUD: two bars mirrored at top, timer between, round pips under bars.
- Pixel crosshair sets: plain dot, cross, circle, bracket; let player pick one; keep crosshair 1-2px stroke, white with dark outline.
Related: [[c_ui_kit_anatomy]] · [[horror_ui_style]] · [[c_hit_impact_vfx]]

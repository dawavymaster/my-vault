> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Humanoid Name and Health Display
Skills: [[skill_avatar_characters]] (+ [[skill_hud_design]], [[skill_npcs_ai]])
Source: `roblox-docs/avatar/name-health-display/`
- Humanoid shows a name + health bar above heads; set via Humanoid properties.
- DisplayName text; NameDisplayDistance and HealthDisplayDistance in studs.
- DisplayDistanceType: Viewer (uses viewer's distances), Subject (uses this humanoid's distances), None (hidden).
- HealthDisplayType: AlwaysOn, DisplayWhenDamaged (default), AlwaysOff.
- NameOcclusion: OccludeAll (hidden behind walls), EnemyOcclusion (hide only enemy team), NoOcclusion.
- Customize NPCs (Watchman) by editing their Humanoid instead of building a BillboardGui.
- HSP: monster Humanoid DisplayDistanceType None so no name or bar breaks the horror.
Related: [[d_buttons_world_guis_prompts]] · [[d_pathfinding_modifiers_links]] · [[horror_ui_style]]

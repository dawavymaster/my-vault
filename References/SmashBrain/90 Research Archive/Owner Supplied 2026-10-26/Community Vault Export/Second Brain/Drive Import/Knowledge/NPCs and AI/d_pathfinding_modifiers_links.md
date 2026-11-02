> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-npcs-ai
source: "Google Drive folder 'aihivemind' (brain/npcs_ai), imported 2026-10-23, scrubbed"
---
# Pathfinding: Modifiers, Links, Waypoints
Skills: [[skill_npcs_ai]] (+ [[skill_scripting_luau]])
Source: `roblox-docs/avatar/pathfinding/`
- PathfindingService builds a navigation mesh; path = list of waypoints from start to end, not always the straight line.
- TrussParts are climbable and included in paths.
- PathfindingModifier inside a part sets its Label (e.g. DangerZone); give costs in CreatePath `Costs = {DangerZone = math.huge}` to avoid it.
- PassThrough = true on a modifier lets agents walk through anchored, CanCollide-off parts like doors that open.
- PathfindingLink: two Attachments (Attachment0 start, Attachment1 end) + Label (e.g. UseBoat); IsBidirectional toggles one-way.
- Handle the link waypoint in code (waypoint.Label == "UseBoat") to play a custom move like boat ride or jump.
- Recompute when path is Blocked (path.Blocked event) e.g. zombie chasing through changing level.
- Show navigation mesh/labels in Studio settings to debug.
- HSP: forest monster uses Costs to avoid campfires/lit zones, PassThrough on cabin doors.
Related: hollow_state_pines (not imported) · [[d_humanoid_name_health_display]]
Used in: hsp_forest (not imported)
Linked from: [[i_raycasting_params]] · [[k_pathfinding_follow_wrapper]] · [[l_mob_squad_chase_ai]] · [[m_datastore2_backups_utils]] · [[n_npc_pathfinding_state_rules]]

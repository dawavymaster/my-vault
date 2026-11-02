> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-optimization
source: "Google Drive folder 'aihivemind' (brain/optimization), imported 2026-10-23, scrubbed"
---
# Performance Case Study Patterns (Obby/Sim Demo)
Skills: [[skill_optimization]] (+ [[skill_scripting_luau]])
Source: `roblox-docs/resources/performance`
- Split map into zones (zone-plan, zone-tree folders Zone1..ZoneN); a ZoneManager module turns zones on/off as the player moves.
- DistanceCullingManager in ReplicatedFirst hides far small details (coins, props) client-side.
- Coins/pickups: avoid physics; use anchored parts + simple check; pickup-grid / nearby-cells only test cells near the player.
- Animate cheap things in one loop: CollectionService:GetTagged("Scroll") then offset Texture.OffsetStudsV += dt (scrolling water, no extra parts).
- Wireframe render view shows dense meshes; kit-parts reuse the same meshes for fewer draw calls.
- Stats overlays (Shift+F-keys in client): draw calls, tris, shadow pass cost, memory; check shadow draws separately.
- Memory: Dev Console Memory tab sorted by size; watch Client Memory Usage in console summary bar.
Related: [[g_microprofiler_workflow]] · [[g_streaming_slim_lod]] · [[lesson_mesh_clone_on_many]]
Used in: hsp_config (not imported) · [[lesson_group_scripted_models]]
Linked from: [[g_weapons_kit_config]] · [[j_perf_fixes_by_subsystem]] · [[k_maid_binder_cleanup]] · [[k_networking_libs_lessons]] · [[l_buffer_replication_actors]]

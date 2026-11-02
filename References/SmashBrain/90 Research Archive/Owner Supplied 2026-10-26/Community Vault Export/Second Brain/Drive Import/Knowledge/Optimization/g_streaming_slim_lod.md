> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-optimization
source: "Google Drive folder 'aihivemind' (brain/optimization), imported 2026-10-23, scrubbed"
---
# Instance Streaming, Model LOD and SLIM Avatars
Skills: [[skill_optimization]] (+ [[skill_map_building]])
Source: `roblox-docs/optimization/streaming`, `optimization/debug-visualizations`, `studio/properties` (Workspace-Streaming, Model-*)
- Workspace.StreamingEnabled on; defaults: StreamingMinRadius 64, StreamingTargetRadius 1024, IntegrityMode PauseOutsideLoadedArea, StreamOutBehavior Opportunistic, ModelStreamingBehavior Improved.
- Model.ModelStreamingMode: Default (parts stream separately), Atomic (whole model at once - use for things scripts need complete), Persistent (always loaded), PersistentPerPlayer.
- Improved behavior: non-spatial models (only scripts) replicate at join; spatial ones stream by distance.
- Client code must WaitForChild / handle nil: streamed parts may not exist yet.
- Model.LevelOfDetail = SLIM/Automatic gives low-poly far versions of models.
- Workspace.EnableSLIMAvatars: far avatars become cheap; demo 200 avatars dropped tris and instances a lot.
- Debug visualizations (Visualization Options): tint by Data Model state (streamed in/out), LOD level, transcoder status.
- HSP: forest trees as Atomic models; lobby station Persistent if scripts reference it.
Related: [[g_microprofiler_workflow]] · [[lesson_mesh_clone_on_many]] · hsp_forest (not imported)
Used in: [[lesson_pavement_rejected]]
Linked from: [[g_perf_case_study_patterns]] · [[i_models_primarypart_pivot]] · [[i_raycasting_params]] · [[j_perf_fixes_by_subsystem]] · [[k_procedural_noise_terrain]] · [[l_buffer_replication_actors]]

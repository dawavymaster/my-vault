> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-optimization
source: "Google Drive folder 'aihivemind' (brain/optimization), imported 2026-10-23, scrubbed"
---
# MicroProfiler Workflow
Skills: [[skill_optimization]] (+ [[skill_bug_fixing]])
Source: `roblox-docs/optimization/microprofiler`, `resources/performance/Perf-Flow`
- Loop: Design -> Identify -> Improve -> Monitor, then repeat.
- Open with Ctrl+F6 in client (or Dev Console). Top bar = one column per frame; orange = normal, tall/red = spike. Pause and click a spike.
- Frame stats: CPU time, GPU time, render wall time, jobs wall time, memory used; red value marks the bottleneck.
- Modes: Detailed (timeline per thread), Timers, Groups, Threads, Counters (instance counts, memory). X-Ray highlights costly blocks.
- Name your own code with debug.profilebegin("Label")/profileend() so it shows as a labeled bar.
- Save to file -> HTML dump; open in browser for flame graph; Flame Diff compares two dumps (before/after change).
- Network view shows packets per subsystem (property changes, asset fetching); look for spammy remotes.
- Server profiling: Dev Console > MicroProfiler (server) records N frames to a dump.
- Rendering readout: "Draw (scene): 95 (138634 tri 26 mat)" = draw calls, triangles, materials - cut draw calls by reusing meshes/materials.
Related: [[g_streaming_slim_lod]] · [[g_perf_case_study_patterns]] · [[g_script_debugger_tools]]
Used in: [[lesson_folders_vs_models]] · [[lesson_group_scripted_models]] · [[lesson_mesh_clone_on_many]] · [[lesson_wall_backing_and_live_edits]]
Linked from: [[j_perf_fixes_by_subsystem]] · [[j_task_scheduler_parallel_actors]] · [[n_symptom_to_fix_table]]

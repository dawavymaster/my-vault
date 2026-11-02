> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: wall backing gaps + the user editing at the same time

Back to [[Drive Import Home]] · see [[lesson_cut_wall_openings]] · hsp_lobby (not imported)

## Wall backing
- **What happened:** after the window cut, the user saw "empty log" spots and missing white lines around the windows.
- **Why:** the cabin wall = log cylinders **in front of a big plaster slab `ChinkBack`** (the white lines are that slab showing between logs). My cut treated `ChinkBack` like a log and removed a **full-height** 3.2-wide stripe, so the logs above/below the window had nothing behind them.
- **Fix:** for each window, find the wall pieces whose end sits on the left edge of the gap. Clone them across the gap: logs only if fully above/below the opening, `ChinkBack` as two fillers (below and above the opening). Use the part's axis most aligned with the wall's `RightVector` for length and the one most aligned with Y for height.
- **Next time:** a slab (big in 2 dimensions) needs a **rectangular** hole (4 pieces), not a split along one axis.
- Ray-sampling a log wall at y = 3.6, 4.6… hits the seams between 1-stud logs and gives false "missing log" results. Sample at log centers (x.1 heights here).
- Also removed the 18 leftover green leaf bits under the sills (small parts with green > red).

## User edits while I work
- During this task the user moved the Station (+18 x, +29 z), ungrouped `Workspace.Lobby`, regrouped it, and my new `CampingGear` disappeared.
- **Always look up targets dynamically** (`workspace:FindFirstChild("OilDrums", true)`, use `.Parent`), never hard-coded paths or old coordinates.
- If things keep vanishing or moving between calls, **stop and ask the user** to pause editing, rather than rebuilding again.
- The coordinates in hsp_world_layout (not imported) are now stale for the Station.

## Brain links
Skills: [[skill_interior_design]] · [[skill_bug_fixing]]
Related: [[h_perf_crash_monitoring]] · [[g_studio_playtest_emulation]] · [[g_script_debugger_tools]] · [[g_microprofiler_workflow]] · [[g_duvall_house_production]] · [[f_indoor_light_props]]
Linked from: [[lesson_folders_vs_models]] · [[lesson_group_scripted_models]] · [[lesson_match_log_rows]]

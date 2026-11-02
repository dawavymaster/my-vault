> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: grouping models that scripts look up by path

Back to [[Drive Import Home]] · see hsp_lobby (not imported) · [[lesson_wall_backing_and_live_edits]]

- **Task:** connect the wins leaderboard + podium so the user can move them as one.
- **Found:** the user had ungrouped `Leaderboard` earlier, so its 52 parts (frame, board, rivets, hazard stripes, work light, legs) were loose in `Workspace.Lobby`. `Podium` sat alone in a model called "Model".
- **Fix:** regrouped the loose parts into `Leaderboard` (all loose BaseParts except `Pavement`), then put `Leaderboard` + `Podium` in a new model `Lobby.WinsDisplay` with its pivot at the center.
- **Scripts:** `LobbyService` found them with `workspace.Lobby:FindFirstChild("Podium")` / `("Leaderboard")` and `workspace.Lobby.Podium`. Nesting would break that, so I changed the 3 lookups to recursive `FindFirstChild(name, true)` with a `gsub` on `.Source` (counted 3 replacements).
- **Next time:**
  - Before regrouping or renaming, `script_grep` the names and fix the lookups in the same step.
  - Recursive `FindFirstChild(name, true)` lets the user reorganize freely.
  - Ungrouping a model in Studio silently breaks scripts that look it up by name. Mention this when the user ungroups things.

## Brain links
Skills: [[skill_scripting_luau]] · [[skill_bug_fixing]]
Related: [[f_core_scripting_patterns]] · [[h_perf_crash_monitoring]] · [[g_studio_playtest_emulation]] · [[g_microprofiler_workflow]] · [[h_configs_experiments]] · [[g_perf_case_study_patterns]]
Linked from: [[e_cframe_positioning_patterns]] · [[g_collab_drafts_packages]] · [[k_maid_binder_cleanup]] · [[lesson_folders_vs_models]] · [[lesson_upgrade_scripted_models]]

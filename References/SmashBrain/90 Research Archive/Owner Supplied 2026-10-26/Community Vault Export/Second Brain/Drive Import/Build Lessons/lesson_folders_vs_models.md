> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: Folders vs Models for organizing, and a recursion freeze

Back to [[Drive Import Home]] · see [[lesson_group_scripted_models]] · [[lesson_wall_backing_and_live_edits]]

- **Clicking in Studio selects the top-most Model** under Workspace/Folders. With `Lobby` as a Model, one click grabbed the whole lobby. The user wants to move pieces separately:
  - Big containers (`Lobby`, `Station`) = **Folder**. Clicking then picks the sub-model (`Walls`, `Porch`, `FrontDoor`…).
  - Things that should move as one unit (leaderboard + podium, a door, an NPC) = **Model**.
  - Tidying repeats (26× `Panel`, 380× `Tree`, 24× `LogFront`) = **Folder** (`Panels`, `Trees`…). This tidies the Explorer, and each item can still be clicked on its own.
  - Alt+click still selects a single part inside any model.
- **Freeze bug:** my first "group repeated siblings" sweep recursed into the groups it had just made. Every new group was full of same-named items, so it grouped them again, forever. Studio froze (60 s MCP timeout) and the user had to reopen the place (new `studio_id`).
  - Fix: **snapshot the list of containers first** (`GetDescendants` once), then group. Never re-scan what you created.
  - Before big loops over a whole place: think "can this loop feed itself?" and yield (`task.wait()`) on huge sets.
- Moving children into Folders kept every script working. Checked: `RangerDialogue` uses `Lobby/Station/RangerNPC` via `WaitForChild` (fine with Folders), and the chamber/leaderboard/NPC insides were left alone.
- `script_grep` takes a Luau pattern, **not** regex. `A|B` searches for the literal text. Scan `.Source` in `execute_luau` to look for several words at once.

## Brain links
Skills: [[skill_studio_workflow]] · [[skill_bug_fixing]]
Related: [[g_explorer_properties_tricks]] · [[g_developer_modules_setup]] · [[f_core_scripting_patterns]] · [[e_solid_modeling_csg]] · [[g_microprofiler_workflow]] · [[g_collab_drafts_packages]]
Linked from: [[f_greybox_level_layout]] · [[i_models_primarypart_pivot]] · [[lesson_flat_detail_layers]] · [[lesson_lobby_composition_rejected]]

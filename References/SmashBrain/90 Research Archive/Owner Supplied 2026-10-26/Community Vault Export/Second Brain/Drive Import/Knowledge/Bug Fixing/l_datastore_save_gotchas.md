> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-bug-fixing
source: "Google Drive folder 'aihivemind' (brain/bug_fixing), imported 2026-10-23, scrubbed"
---
# DataStore Save Gotchas Seen in Real Code
Skills: [[skill_bug_fixing]] (+ [[skill_scripting_luau]], [[skill_progression_economy]])
Source: `matyasjay/campingsite` Configuration/Remote.luau; `JamieFristrom/dungeonlife` (DataStore2)
- Bug: `game.OnClose = Teardown(player)` inside PlayerAdded. Each join overwrites it, so only the last player saves on shutdown. Use `game:BindToClose` once, loop all players.
- Bug: stats kept in one module-level table shared by every player. Two players = mixed stats. Key data by `player.UserId`.
- No save on `Players.PlayerRemoving`: leavers lose progress. Save on leave + autosave every ~60 s + BindToClose.
- `GetAsync` not in `pcall`: a DataStore outage errors the join handler. Wrap reads, retry with backoff, and do not save over data you failed to load.
- Store name includes a version (`CampingStats_0.2.5`): bumping it silently starts everyone from zero. Prefer a `schemaVersion` field + migration function.
- Prefer `UpdateAsync` (or ProfileStore / DataStore2 session-safe wrappers) over `SetAsync` to avoid overwrite races between servers.
- Loads ran on `CharacterAppearanceLoaded`, which fires again per respawn: duplicate folders and visit counts. Load once on PlayerAdded.
- Dungeon Life uses DataStore2 (cached, combined keys) and saves heroes at floor clear: good checkpoint moments for HSP (night survived, ending reached).
Related: [[l_campfire_objective_loop]] · [[f_core_scripting_patterns]] · [[g_script_debugger_tools]]

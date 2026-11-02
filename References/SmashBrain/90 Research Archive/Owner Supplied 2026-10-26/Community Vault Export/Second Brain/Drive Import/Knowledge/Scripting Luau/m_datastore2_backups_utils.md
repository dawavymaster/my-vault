> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# DataStore2 Backups and Small Utility Modules
Skills: [[skill_scripting_luau]] (+ [[skill_progression_economy]] · [[skill_bug_fixing]])
Source: `Kampfkarren/Roblox (DataStore2/*, Modules/*)`
- Ordered backups (berezaa method): per player one DataStore + one OrderedDataStore. Save = write data under new key (last+1), then write key into ordered store. Load = top key from `GetSortedAsync(false,1)` then GetAsync that key.
- Why: never overwrite, so every save is a backup and rollback is easy; also avoids stale cache across teleports. Cost: more requests per save.
- Pass `{UserId}` as the userIds arg of SetAsync for GDPR/data tracking.
- API shape worth copying: `store:Get(default)`, `:Set`, `:Update(fn)`, `:Increment`, `:OnUpdate(cb)` (drive UI), `:BeforeSave` / `:BeforeInitialGet` (serialize/deserialize), `:AfterSave`, `Combine` keys into one master save.
- Modern choice: ProfileStore for session locking; DataStore2 lacks locks.
- Line of sight: raycast from origin toward character, add hits that an `ignoreIf(hit)` accepts (glass, leaves) to the ignore list and recast; visible if hit is inside the character. Good for monster vision in HSP.
- WeakInstanceTable: table keyed by Instance that removes the entry when the instance leaves the DataModel (AncestryChanged). Prevents leaks.
- Gotcha found: PlayerCleanup cleans when `player:IsDescendantOf(game)` is TRUE (inverted check). Always test cleanup paths.
- Old code uses `Ray.new`/`FindPartOnRay`; port to `workspace:Raycast(origin, dir, RaycastParams)`.
Related: [[f_core_scripting_patterns]] · [[h_virtual_economy_balancing]] · [[d_pathfinding_modifiers_links]]

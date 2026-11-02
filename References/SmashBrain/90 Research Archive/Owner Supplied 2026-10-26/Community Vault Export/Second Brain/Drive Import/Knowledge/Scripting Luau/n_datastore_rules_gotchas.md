> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# DataStore Rules and Gotchas
Skills: [[skill_scripting_luau]] (+ [[skill_progression_economy]] [[skill_bug_fixing]])
Source: `nonlooped/roblox-suite/roblox-datastores/`, `sentinelcore/roblox-skills/roblox-datastores`
- Server Script only. One key per player holding one table (`profiles/User_<id>`); few stores, prefix keys, never one store per player.
- Use `UpdateAsync` with a pure transform for any value other servers may touch; `SetAsync` loses updates on rejoin races.
- A "failed" write may still have applied. Verify with `GetAsync(key, {UseCache=false})`; normal Gets are cached ~4 s and can be stale.
- Retry with capped exponential backoff + jitter; an old retry must never overwrite a newer save. Throttle errors = back off, never tight-loop.
- Randomize each player's autosave offset so servers don't spike together.
- Session lock lives in the same key's metadata and is checked inside the same UpdateAsync; a session that lost the lock stops saving. Easier: use ProfileStore.
- Don't pre-compress; Roblox compresses and bills compressed size. Limit ~4 MB per value; storage quota = 500 MB + 1 MB per lifetime user.
- BindToClose gives ~30 s; flush saves there. Test both PlayerRemoving and shutdown paths.
- Studio API access writes to the live backend; test in a separate experience.
- Pass userIds on writes (RTBF deletion). Use MemoryStore for short-lived data (queues, matchmaking). OrderedDataStore = integers only, no versions.
- Pattern: `store:UpdateAsync(key, function(old, info) old = old or default(); if old.lock ~= myToken then return nil end; apply(old); return old, info:GetUserIds() end)`
Related: [[n_symptom_to_fix_table]] · [[n_receipt_gamepass_rules]] · [[h_virtual_economy_balancing]]
Linked from: [[n_teleport_gotchas]]

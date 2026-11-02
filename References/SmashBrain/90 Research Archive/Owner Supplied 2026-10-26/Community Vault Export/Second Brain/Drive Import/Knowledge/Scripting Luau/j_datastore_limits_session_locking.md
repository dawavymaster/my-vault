> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# DataStore Limits, Caching and Session Locking
Skills: [[skill_scripting_luau]] (+ [[skill_roblox_api]] [[skill_progression_economy]])
Source: `creator-docs/content/en-us/cloud-services/data-stores/{error-codes-and-limits,best-practices,versioning-listing-and-caching,player-data-purchasing}.md`
- Size caps: store name / key / scope 50 chars each; value 4,194,304 chars (~4 MB) as JSON. Metadata: key 50, value 250, all pairs 300 chars total.
- Per-server budget per minute: Get/Set/Update/Remove = 60 + 40 x players; List = 5 + 2 x players; Ordered Set/Remove = 30 + 5 x players. UpdateAsync spends BOTH read and write budget.
- Per-key throughput (all servers, rolling 60 s): read 25 MB/min, write 4 MB/min; each request rounded UP to next KB.
- Throttled calls queue (max 30 per queue), then fail with codes 301-306. Open Cloud and game servers share the same experience budget.
- Storage cap = 500 MB + 1 MB x lifetime users (compressed latest versions). Do NOT pre-compress; Roblox compresses.
- GetAsync caches 4 s per DataStore object; verify a failed write with GetAsync + DataStoreGetOptions.UseCache = false (a failed call may still have written).
- Versions: first write per key per UTC hour becomes a backup; backups kept 30 days after overwritten. RemoveAsync leaves a tombstone, old versions still readable.
- Layout: few stores, one key per player (`User_{UserId}`), never display names; prefixes like `User_1/Profile/Mage` for ListKeysAsync.
- Buffer data in memory; save on interval (random offset per server), PlayerRemoving, BindToClose and at purchases. Retry with capped exponential backoff + jitter, in order per key.
- Prefer UpdateAsync when value depends on old value or many servers write. Shard hot read-only keys (Weather_1..3), never for atomic data.
- Session lock pattern: every op goes through UpdateAsync; write a GUID LockId + timestamp into key metadata on load; refuse if another live lock; refresh in autosave; clear on final save; locks expire so crashes recover.
- ProcessReceipt with locking: check PurchaseId not in player history -> grant in memory -> record PurchaseId -> save -> only then return PurchaseGranted.
- DataStore2 is legacy; do not use for new games.
Related: [[j_server_security_validation]] · [[j_receipts_passes_subscriptions_api]] · [[j_memory_stores_messaging_http]]

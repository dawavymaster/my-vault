> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# MemoryStore, MessagingService, HttpService and Secrets Limits
Skills: [[skill_roblox_api]] (+ [[skill_scripting_luau]] [[skill_game_design]])
Source: `creator-docs/content/en-us/cloud-services/memory-stores/*.md, cloud-services/{http-service,secrets}.md, cloud/guides/usage-messaging.md`
- MemoryStore = fast, expiring, cross-server memory (matchmaking queues, live leaderboards, auctions). DataStore = durable saves.
- Memory quota per game: 64 KB + 1.2 KB x users. Request units: 1000 + 120 x concurrent users per minute (range reads cost 1 unit per item returned).
- Each sorted map / queue: max 1M items, 100 MB, ~100k units/min, lives on ONE partition (~30k units/min throttle). Key and sort key 128 chars, value 32 KB.
- HashMap spreads over partitions; best for >1000 keys and no ordering. Per key ~5k writes / 15k reads units per min.
- Default TTL 45 days: always pass a short expiration AND delete explicitly when done; full memory blocks writes for the whole game.
- Queue: GetQueue(name, invisibilityTimeout); ReadAsync returns id, then RemoveAsync(id) after processing or the item reappears for other servers.
- Sorted map order: numeric sort keys first, then string sort keys, then none; ties by key.
- MessagingService: sends 600 + 240 x players per server/min; topic 80 chars; message 1 KiB; receive per topic 40 + 80 x servers/min. Shared with Open Cloud publish.
- HttpService: 500 requests/min per server; Open Cloud calls from game have own 2500/min (stall ~30 s if exceeded).
- Secrets: up to 500 per game, 1024 chars each, tied to a domain; read with HttpService:GetSecret("Name") and pass as header, never hard-code keys.
- Studio and production memory stores are isolated; flushing one does not clear the other.
Related: [[j_datastore_limits_session_locking]] · [[j_open_cloud_keys_limits]] · [[f_rounds_teams_loop]]

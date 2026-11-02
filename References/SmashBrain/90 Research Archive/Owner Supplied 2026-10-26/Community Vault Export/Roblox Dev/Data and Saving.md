> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Data and Saving

How to save player data safely on Roblox: DataStores, ProfileStore, limits, MemoryStore, cross-server messaging, erasure requests. Checked 2026-10-02.

Related: [[Scripting and Architecture]], [[Security and Anti-Exploit]], [[Monetization Systems]], [[Publishing and Live Ops]], [[Testing and QA]], [[Policies, Safety and Age Ratings]], Claude Technical Notes.

## Core idea
- Data loss is the worst bug a simulator can have. Players quit forever and leave angry reviews. Every saving decision favours "never lose, never dupe".
- Load once on join, keep data in memory on the server, save periodically and on leave/shutdown. Never save on every change.
- Use **ProfileStore** for player data unless there is a strong reason not to. Raw DataStoreService is for leaderboards, global settings and small extras.

## DataStoreService basics
- `local store = DataStoreService:GetDataStore("PlayerData")` (name max 50 chars; scope max 50; key max 50).
- `GetAsync(key)`, `SetAsync(key, value, userIds?, options?)`, `UpdateAsync(key, fn)`, `RemoveAsync(key)`, `IncrementAsync(key, delta)`. All yield and **can fail** - always `pcall` and retry with backoff.
- Values: anything JSON-like - tables (pure arrays or string-keyed), strings, numbers, booleans. No Instances, Vector3, CFrame, Color3 - convert to tables/numbers. Max **4 MB** (4,194,304 chars) per key after JSON encoding.
- Keys: use `tostring(player.UserId)` or `"Player_" .. UserId` (never the name). The UserId pattern matters for automatic erasure (below).
- Versioning: every write creates a version kept ~30 days. `ListVersionsAsync`, `GetVersionAsync`, `GetVersionAtTimeAsync` let you restore a player's data from before a bug. Standard store deletes are soft (recoverable 30 days).
- Pass `userIds` (`{player.UserId}`) to `SetAsync`/`UpdateAsync` so the entry is tagged to that user (helps GDPR tooling).

### Why UpdateAsync over SetAsync
- `UpdateAsync(key, function(old) return new end)` reads the latest value and writes in one transform: safe when two servers touch the same key, lets you refuse a write (return `nil` = cancel).
- Use the transform to block overwriting newer data with older data (e.g. compare a save counter or session id).
- The transform can run more than once - no side effects (no granting items, no yields) inside it.
- `SetAsync` blindly overwrites. OK for keys only one place ever writes.

## Limits (2026)
Two layers now apply: **per server** and **per experience** (whole game). Check `DataStoreService:GetRequestBudgetForRequestType(Enum.DataStoreRequestType.X)` before non-urgent requests.

Per server (requests per minute, standard stores):
- Read 60 + players × 40, Write 60 + players × 40, List 5 + players × 2, Remove 60 + players × 40.
- Ordered stores: Write and Remove are lower: 30 + players × 5.

Per experience (all servers + Open Cloud together, since 29 Jul 2026):
- Read 300 + CCU × 40, Write 300 + CCU × 20, List 300 + CCU × 2, Remove 300 + CCU × 40 (CCU = concurrent users in the whole game). Ordered stores use the same formulas (checked 2026-10, source: https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).
- Open Cloud calls (external scripts, bots) share this budget with game servers now.

Per key: read 25 MB/min, write 4 MB/min. (Old docs said "one write per key every 6 s" - don't write the same key more often than that anyway.)

Storage per experience: **500 MB + 1 MB × lifetime players** (raised from 100 MB base on 29 Jul 2026) (checked 2026-10, source: https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits). Only latest versions count. See usage in Creator Hub > Data Stores Manager. Extra capacity can be bought via "Extended Services" for huge games.

What it means for us:
- 1 player key read on join + 1 write per autosave (every ~2-5 min) + 1 on leave is far below budget.
- Extra stores per player (census, stats, analytics counters) multiply writes. Our census writes once threatened the save budget - batch them into the main profile or a periodic aggregated key.
- When over budget, requests queue (`DataStore request was added to queue`) and then fail. Fix the cause, don't add retries.

## Session locking
- Problem: a player leaves server A and joins server B quickly. B loads before A's final save lands -> B has old data; when B saves, progress from A is lost. Or both servers write -> **dupes** (trade on A, rejoin B with the old copy).
- Session lock: the save record stores which server (JobId) owns it and when it last saved. Other servers wait or force-steal after the lock is stale. ProfileStore does this for you, including telling the old server to save and release.

## ProfileStore (successor to ProfileService)
- By loleris (MadStudio). Get from GitHub `MadStudioRoblox/ProfileStore` or its Creator Store page. ProfileService still works but is legacy - use ProfileStore for new games.
- Features: session locking, autosave, `Reconcile` (fills in template fields), `Mock` store for Studio, `OnError` logging, `AddUserId` for GDPR, `MessageHandler` for cross-server messages to a profile.
```lua
--!strict
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ProfileStore = require(game.ServerScriptService.Packages.ProfileStore)

local TEMPLATE = { Wins = 0, Strength = 0, Pets = {}, ProcessedReceipts = {} }
local Store = ProfileStore.New("PlayerData_v1", TEMPLATE)
if RunService:IsStudio() then Store = Store.Mock end -- don't touch live data while testing

local Profiles: { [Player]: any } = {}

local function onPlayer(player: Player)
	local profile = Store:StartSessionAsync(tostring(player.UserId), {
		Cancel = function() return player.Parent ~= Players end,
	})
	if not profile then
		player:Kick("Your data couldn't load. Please rejoin.")
		return
	end
	profile:AddUserId(player.UserId)
	profile:Reconcile()
	profile.OnSessionEnd:Connect(function()
		Profiles[player] = nil
		player:Kick("Your data was loaded on another server. Please rejoin.")
	end)
	if player.Parent == Players then
		Profiles[player] = profile
	else
		profile:EndSession() -- left while loading
	end
end

for _, p in Players:GetPlayers() do task.spawn(onPlayer, p) end
Players.PlayerAdded:Connect(onPlayer)
Players.PlayerRemoving:Connect(function(player)
	local profile = Profiles[player]
	if profile then profile:EndSession() end
end)
```
- Always call `EndSession()` when done, or the game keeps making requests.
- `profile:Save()` only for critical moments (big purchase). Not every change.
- `profile:IsActive()` - check before writing after any yield.
- `ProfileStore.DataStoreState`: "NotReady" / "NoInternet" / "NoAccess" / "Access" - if not "Access" in Studio, API access is off.
- ProfileStore handles `BindToClose` itself (ends sessions on shutdown).
- Uncertain: whether `Store.Mock` behaves exactly like the real store with BindToClose in Studio - test both paths once.

## If writing your own saver (avoid if possible)
- Load with retries (3-5 tries, `task.wait(2^n)` backoff). If it still fails, kick - never let them play on default data that will then overwrite their real save.
- Mark data `loaded = true` only after success; never save data that didn't load.
- Autosave loop every 2-5 minutes, staggered per player.
- `PlayerRemoving` -> save. `game:BindToClose(fn)` -> save all players in parallel (`task.spawn` each), then wait until done. Server shutdown gives ~30 s total.
- In Studio, BindToClose + PlayerRemoving both fire on stop; guard against double-saving.

## Schema design and migrations
- **Owner's rule for +1 Anime Awakening: no save migrations and no handling of old saves** (Claude Technical Notes). So every change must be **additive**:
  - Add new fields with defaults in the template; `Reconcile()` fills them for old profiles.
  - Never rename or change the type/meaning of an existing field. Need a new meaning? Add a new field name.
  - Never remove a field old code reads. Unused fields can stay forever (cheap).
  - Store ids (strings like `"StarPup"`), not array positions, so reordering config doesn't scramble saves.
  - Store raw counts, not derived values (multipliers are computed from config).
- For other games: keep `Version = 1` in the template from day one, and write migration functions `[1] = function(d) ... d.Version = 2 end` that run on load in order. Never skip.
- Keep data small: no per-frame stats, cap lists (pets max N), compress huge arrays (e.g. pets as `"id:level"` strings or buffers).
- Big numbers beyond 2^53 lose precision as doubles - use a mantissa/exponent pair if needed.

## OrderedDataStore leaderboards
- `GetOrderedDataStore("TopWins")`: integer values only (whole numbers; floats are rounded/rejected). Store `math.floor(value)`; for huge values store `math.floor(math.log10(v) * 1e6)` style and convert back for display.
- Write on a timer (e.g. every 2-5 min per player and on leave), not on every change - ordered write budget is small (30 + players × 5 per server).
- Read with `GetSortedAsync(false, 50)` every ~60 s per server, cache, display. Never read per player.
- Our `Leaderboards` server script handles this; follow the same pattern.

## MemoryStoreService (shared fast memory, not permanent)
- Data lives up to 45 days max (`expiration` in seconds, max 3,888,000). Use for live cross-server state: matchmaking queues, global boss timers, live leaderboards, server lists.
- Structures: **Sorted Map** (ordered keys, live leaderboards/auctions), **Queue** (FIFO, matchmaking), **Hash Map** (key-value, spread across partitions, best for lots of independent keys).
- Limits:
  - Memory: 64 KB + 1.2 KB × users (per experience).
  - Requests: 1000 + 120 × concurrent users request units per minute (per experience).
  - Item value max 32 KB. Structure max 1,000,000 items / 100 MB.
  - One sorted map/queue partition throttles at ~30,000 units/min; hash map per key ~5,000 write / ~15,000 read units/min.
- `GetRangeAsync` costs units = items returned; queue `ReadAsync` costs items + 1 unit per 2 s waited.
- All calls can fail - pcall. Never the only copy of anything important.

## MessagingService (cross-server messages)
- `MessagingService:SubscribeAsync(topic, fn)` and `PublishAsync(topic, data)`. For: global announcements ("Someone hatched a Secret pet!"), shutdown notices, admin actions across servers.
- Limits, checked 2026-10-22 on the class page: message 1 KiB, topic 80 characters, sends per server `600 + 240 × players` per minute. Receives are capped per topic and for the whole experience. See MessagingService Limits. Delivery is best-effort, not ordered.
- Never use it for anything that must arrive (currency, trades). Use DataStores/MemoryStore for that.

## Right to erasure (GDPR / RTBF)
- When a user asks Roblox to delete their data, Roblox sends the creator a request (message in Creator Hub). The game owner must delete that user's data.
- **2026: automated RTBF processing** (beta announced 10 Apr 2026, UI 24 Apr 2026). In Creator Hub > experience > Data Stores Manager > **RTBF Deletion** tab, add **deletion templates** with a `{UserId}` token, e.g. store `PlayerData_v1`, key `{UserId}`. Up to 100 templates. Roblox then deletes matching entries automatically.
  - Requirements: standard or ordered data stores; the UserId must appear in the store name, scope or key as a static pattern (e.g. `Player_{UserId}`). Random/UUID keys don't work.
  - Standard store deletions are soft (recoverable 30 days); ordered store deletions are permanent.
  - Anything else (external databases, keys without UserId, leaderboard entries keyed differently) must be handled manually or via webhook + Open Cloud.
- **Design rule: every per-user key contains the plain UserId.** ProfileStore keys `tostring(UserId)` qualify. Set templates up for every published game.

## Studio API access and testing safely
- Game Settings > Security > **Enable Studio Access to API Services** must be on for DataStores to work in Studio. Off = errors / ProfileStore "NoAccess".
- **Studio uses the LIVE data stores of the published game.** Testing a wipe or a cheat in Studio can wreck real saves of your own account (and others' if you loop over keys).
- Safe options: `ProfileStore.Mock` in Studio; or a different store name in Studio (`"PlayerData_Studio"`); or a separate test place/universe.
- Our game: Studio test hook grants (`grant`, `set`) only run in Studio; Purchases grant free when product id is 0 in Studio.
- Test: join, change data, leave, rejoin -> data stays. Kill the server (stop) mid-session -> data stays. Two quick rejoins -> no loss, no dupe.

## Backups and recovery
- DataStore versions (30 days) are the built-in backup. Write a small admin tool (server-only) that lists a player's versions and restores one.
- Before any risky data change in a live game: test in a separate place first; ship behind a flag; watch error reports.
- Keep a written "restore procedure" in [[Publishing and Live Ops]].

## Data loss horror stories (and the fix)
- Saving default data after a failed load -> wiped saves. Fix: never save unloaded data; kick on load failure.
- Two servers saving the same player -> rollback or dupes. Fix: session locking (ProfileStore).
- `SetAsync` in `PlayerRemoving` failing silently during an outage -> lost session. Fix: pcall + retry; autosave so loss is at most minutes.
- Renamed a field (`Coins` -> `Gold`) without migration -> everyone reset. Fix: additive schema.
- Saving tables with mixed keys / NaN -> data silently lost or corrupted. Fix: validate numbers before saving; pure arrays or string-keyed tables only.
- Testing in Studio wiped the owner's real save. Fix: Mock store in Studio.
- Changing the store name in an update (e.g. `PlayerData_v2`) -> everyone starts from zero. Only do that deliberately.

## ProcessReceipt idempotency (summary)
- Developer product purchases call `MarketplaceService.ProcessReceipt` (set once, on the server). Roblox retries until you return `PurchaseGranted`.
- Store processed `PurchaseId`s in the player's profile (e.g. last ~50). If seen before -> return `PurchaseGranted` without granting again.
- If the player's profile isn't loaded/active -> return `NotProcessedYet` (Roblox retries later).
- Grant, record the PurchaseId, save (or rely on session-locked profile), then return `PurchaseGranted`. Full pattern in [[Monetization Systems]].

## Checklist
- [ ] ProfileStore (or session-locked saver) with `EndSession` on leave; kick on load failure.
- [ ] Studio uses Mock / separate store; Studio API access on for the place.
- [ ] Schema is additive; template has defaults for every field; ids not indexes.
- [ ] No NaN/inf or mixed tables reach the save.
- [ ] Extra per-player DataStore writes are batched; budget checked with `GetRequestBudgetForRequestType`.
- [ ] Ordered leaderboards write on a timer, read once per minute per server.
- [ ] ProcessReceipt is idempotent by PurchaseId.
- [ ] RTBF deletion templates configured in Creator Hub; all keys contain the UserId.
- [ ] Rejoin test, shutdown test, quick server-hop test pass.

## Mistakes we've made / common mistakes
- Census writes in our game could eat the save budget - fold such counters into the profile or aggregate.
- Owner rule: "no save migration / no old saves" - additive fields only; never rename.
- Common: SetAsync everywhere, no pcall, saving on every stat change, saving unloaded data, writing to the live store from Studio, forgetting BindToClose, using player names as keys, storing Instances/Vector3 directly.

## Sources
- [Data store error codes and limits (docs)](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
- [Unifying Data Stores Open Cloud and Game APIs, increasing storage limits (Jul 2026)](https://devforum.roblox.com/t/unifying-data-stores-open-cloud-and-game-apis-and-increasing-storage-limits/4739240)
- [DataStores Access and Storage Updates (2025 announcement)](https://devforum.roblox.com/t/datastores-access-and-storage-updates/3597255)
- [Extended Services for Data Stores](https://devforum.roblox.com/t/extended-services-for-data-stores-is-now-available/4504347)
- [Memory stores (docs)](https://create.roblox.com/docs/cloud-services/memory-stores)
- [Cross-server messaging (docs)](https://create.roblox.com/docs/cloud-services/cross-server-messaging)
- [ProfileStore API](https://madstudioroblox.github.io/ProfileStore/api/)
- [ProfileStore GitHub](https://github.com/MadStudioRoblox/ProfileStore)
- [ProfileStore DevForum thread](https://devforum.roblox.com/t/profilestore-save-your-player-data-easy-datastore-module/3190543)
- [Data store right to be forgotten (docs)](https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten)
- [Automated RTBF Processing beta announcement](https://devforum.roblox.com/t/beta-introducing-automated-rtbf-processing-for-data-stores/4568086)
- [Automate right to erasure using webhooks](https://create.roblox.com/docs/cloud/webhooks/automate-right-to-erasure)

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Weekend Events

Weekend events are timed boosts (2x coins, 2x luck, special spawns) that run over the weekend when Roblox traffic peaks.

- **How**: store start and end as UTC timestamps; check `os.time()` on the server; show a countdown on clients.

```lua
local START, FINISH = 1790000000, 1790172800 -- UTC unix seconds
local function multiplier()
	local now = os.time()
	return (now >= START and now < FINISH) and 2 or 1
end
```

- **Remote toggle**: change values without republishing via a DataStore/MemoryStore flag or MessagingService broadcast ([[MemoryStoreService]]).
- **Promote**: group shout, Discord ping, [[Experience Notifications]], event icon ([[Icon Best Practices]]).
- **Measure**: compare weekend DAU and playtime with the previous weekend ([[DAU and MAU]]).
- **Gotchas**: boosts can inflate the economy; log with [[Analytics Economy Events]]. Constant boosts become the new normal and lose effect.

## Links
[[Analytics and Growth]] | [[Live Events and Updates]] | [[Admin Abuse Events]] | [[Limited-Time Events]] | [[Update Cadence]] | [[Roblox Wiki]]

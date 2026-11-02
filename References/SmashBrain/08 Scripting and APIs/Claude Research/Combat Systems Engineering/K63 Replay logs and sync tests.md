---
title: K63 Replay logs and sync tests
tags: [research, combat, testing, determinism, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K63 Replay logs and sync tests

**Purpose:** record combat as a compact log of inputs and state, replay it through the pure core, and catch hidden nondeterminism the way GGPO's SyncTest does.

## Mechanism

GGPO's SyncTest runs a single-player session that rolls back one frame every frame and compares a checksum of the re-run state with the original; any difference means some state leaked outside the saved game state or depends on something nondeterministic. The developer guide recommends running it constantly while writing game code.

For Smash, the equivalent works on the pure combat core ([K60](K60%20Pure%20combat%20core%20for%20unit%20tests.md)):
- **Log:** each server step that matters records `{t, kind, data}` for intents (player, action, seq, aim), positions used for hit tests, and outcomes.
- **Replay:** feed the logged intents and positions into the core in order and compare its outcomes to the logged outcomes.
- **Sync test:** run the core twice on the same log (or run it once, then rewind one step and re-run each step) and compare a hash of the core state. A mismatch means the core read something it should not (wall clock, global random, iteration order, an instance).

## Luau sketch

```lua
--!strict
local function hashState(s: { [string]: any }): string
	local keys = {}
	for k in s do table.insert(keys, k) end
	table.sort(keys) -- deterministic order
	local parts = {}
	for _, k in keys do table.insert(parts, k .. "=" .. tostring(s[k])) end
	return table.concat(parts, ";")
end

local function syncTest(log: { any }, makeState: () -> any, step: (any, any) -> ()): (boolean, number?)
	local a, b = makeState(), makeState()
	for i, entry in log do
		step(a, entry); step(b, entry)
		if hashState(a) ~= hashState(b) then return false, i end
	end
	return true
end
```

`tostring` on numbers is enough for a same-machine check; keep state flat (numbers, strings, booleans) so hashing is meaningful.

## Application to Smash Universe

- Add an opt-in server logger (Studio only, or sampled in live with privacy-safe ids) for combat intents and outcomes; it doubles as evidence for hit disputes and for the harness ([K61](K61%20Automated%20combat%20harness%20in%20Studio.md)).
- Keep logs out of DataStores; write them to the output or a test result, and save summaries to the vault.
- Use replays to compare an old and new rule (for example the control budget) on the same recorded fight.

## Failure checklist
- Logging instances or tables with metatables (not replayable).
- Hashing tables with unsorted keys (false mismatches).
- Running sync tests on physics outcomes (they will differ; test the core only).
- Logging player names or chat (privacy); use session ids.

## Sources
- [GGPO developer guide: SyncTest](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md) (read).
- [Remote events: argument limitations](https://create.roblox.com/docs/scripting/events/remote) (read; why plain tables matter).

## Evidence limits
Not executed; log volume in a 16-player match not estimated.

## Next exercise
Log one 2-minute bot fight in a test place and replay it through the extracted `resolveHit` core; report any mismatch.

Related: [K Combat Systems Engineering](INDEX.md) · [K56 Determinism limits on Roblox](K56%20Determinism%20limits%20on%20Roblox.md) · [Network observability with action correlation](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Network%20observability%20with%20action%20correlation.md)

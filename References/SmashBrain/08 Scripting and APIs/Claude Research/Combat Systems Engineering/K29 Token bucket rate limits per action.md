---
title: K29 Token bucket rate limits per action
tags: [research, combat, security, rate-limit, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K29 Token bucket rate limits per action

**Purpose:** replace the single "40 requests per second" counter with per-action buckets sized from real move timings, so spam is cut without ever eating a legitimate Block release.

## Mechanism

A token bucket gives each player a bucket of `capacity` tokens that refills at `capacity / window` tokens per second; each action spends one. Short bursts are allowed, sustained spam is not. Roblox's security guide uses this algorithm as its rate-limit example. The engine's own throttle (about 500 per second, shared per remote type) delays excess reliable messages instead of dropping them, so the game's limiter is the real defense.

Key choices:
- **Per action**, because an M1 every 0.37 s and a Block toggle have different natural rates.
- **Never limit releases/cancels** of held states (Block up, flight off), or a dropped release leaves the fighter stuck.
- Rate limiting is not cooldown: cooldowns are gameplay rules checked separately; the bucket only bounds work and logs abuse.

## Luau sketch (server)

```lua
--!strict
type Bucket = { tokens: number, last: number }
local LIMITS: { [string]: { cap: number, perSec: number } } = {
	M1 = { cap = 6, perSec = 4 },   -- real max about 2.7/s (0.37 s spacing); headroom for jitter bursts
	X = { cap = 3, perSec = 1 }, C = { cap = 3, perSec = 1 }, V = { cap = 3, perSec = 1 },
	G = { cap = 2, perSec = 0.5 }, Q = { cap = 3, perSec = 1 },
	Block = { cap = 10, perSec = 6 }, Dash = { cap = 3, perSec = 1 },
}
local buckets: { [Player]: { [string]: Bucket } } = {}

local function allow(player: Player, action: string, isRelease: boolean): boolean
	if isRelease then return true end
	local lim = LIMITS[action]
	if not lim then return false end
	local now = os.clock()
	local per = buckets[player] or {}
	buckets[player] = per
	local b = per[action] or { tokens = lim.cap, last = now }
	per[action] = b
	b.tokens = math.min(lim.cap, b.tokens + (now - b.last) * lim.perSec)
	b.last = now
	if b.tokens < 1 then return false end
	b.tokens -= 1
	return true
end

game:GetService("Players").PlayerRemoving:Connect(function(p) buckets[p] = nil end)
```

Add a strike counter: a player who hits the limit hundreds of times a minute is logged for review ([Proportional enforcement](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Proportional%20enforcement%20and%20false-positive%20recovery.md)); never auto-ban on rate alone (lag bursts replay queued messages).

## Application to Smash Universe

Put this in `SpiderCombatServer` before `Combat.Action`. Values above are starting points derived from the export's 0.37 s punch spacing; cooldowns (x1.38 scaled) are still enforced in `Combat.Action`. Remember that after a lag spike the engine delivers a burst of queued intents; bucket capacity should absorb a short burst so honest players are not punished.

## Failure checklist
- Limiting Block release.
- One global counter for all actions.
- Kicking on rate-limit hits.
- Bucket table not cleared on leave (memory growth).

## Sources
- [Securing the client-server boundary: rate limiting and token bucket example](https://create.roblox.com/docs/scripting/security/client-server-boundary) (read).
- [RemoteEvent throttling](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) and [delivery guarantees](https://create.roblox.com/docs/scripting/events/remote) (read).
- Local export `SpiderCombatServer.lua` (read).

## Evidence limits
Limits are untested; true intent rates during play not measured.

## Next exercise
Log intents per action per player for one 5-minute match and set capacities at the 99.9th percentile burst.

Related: [K Combat Systems Engineering](INDEX.md) · [K64 Combat exploit checklist](K64%20Combat%20exploit%20checklist.md) · [Rate limits that reflect operation cost](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Rate%20limits%20that%20reflect%20operation%20cost.md) · [EP43 Cost admission before expensive combat work](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP43%20Cost%20admission%20before%20expensive%20combat%20work.md)

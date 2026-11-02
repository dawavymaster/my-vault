---
title: K22 Server rewind for melee
tags: [research, combat, networking, lag-compensation, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K22 Server rewind for melee

**Purpose:** replace the fixed-age position samples in `MeleeTargets` with a bounded, per-attacker rewind, so hits match what the attacker saw without letting high ping hit people behind cover.

## Mechanism

Lag compensation: the server keeps a short history of every fighter's position. When it judges an attack, it tests targets at the time the attacker was looking at, which is roughly "now minus the attacker's one-way delay minus the client's interpolation delay". Shooters get hits that match their screen; the cost is that a victim may be hit shortly after reaching cover on their own screen. Every serious implementation caps the rewind: VALORANT caps it so high-latency players cannot kill someone already behind cover, SnapNet says rewind depth must be limited, and Overwatch (secondary source) is said to stop impact prediction and extrapolate above roughly 220 ms RTT.

Current export behavior: positions are recorded every Heartbeat with `os.clock()`, 16 entries deep; the M1 tests current position, a velocity lead of 0.075 s, and the positions 0.1 s and 0.18 s old, and accepts if **any** is inside. This is a wide net regardless of ping.

## Luau sketch (server)

```lua
--!strict
local HISTORY_SECONDS = 0.5
local MAX_REWIND = 0.25 -- cap in seconds (ponytail: one global cap; per-move caps if a move needs it)
local INTERP_DELAY = 0.1 -- estimate of how far in the past clients draw others; measure, then set

type Sample = { t: number, pos: Vector3 }
local history: { [Model]: { Sample } } = {}

game:GetService("RunService").Heartbeat:Connect(function()
	local now = workspace:GetServerTimeNow()
	for model, list in history do
		local root = model:FindFirstChild("HumanoidRootPart") :: BasePart?
		if root then
			table.insert(list, { t = now, pos = root.Position })
			while #list > 0 and now - list[1].t > HISTORY_SECONDS do table.remove(list, 1) end
		end
	end
end)

-- Position of `model` at server time `t`, linearly interpolated between samples.
local function positionAt(model: Model, t: number): Vector3?
	local list = history[model]
	if not list or #list == 0 then return nil end
	if t >= list[#list].t then return list[#list].pos end
	for i = #list - 1, 1, -1 do
		local a, b = list[i], list[i + 1]
		if a.t <= t then
			local k = (t - a.t) / math.max(b.t - a.t, 1e-4)
			return a.pos:Lerp(b.pos, k)
		end
	end
	return list[1].pos
end

local function rewindTime(attacker: Player): number
	local back = math.min(attacker:GetNetworkPing() / 2 + INTERP_DELAY, MAX_REWIND)
	return workspace:GetServerTimeNow() - back
end
```

Then test the cone ([K13](K13%20Math%20cone%20hit%20tests.md) uses `inCone`) at `positionAt(target, rewindTime(attacker))` **and** at the current position, accepting either (favor the attacker within the cap), and test line of sight at the current time against static geometry only.

Removing the front of the list with `table.remove(list, 1)` is O(n) but n is about 30; fine.

## Application to Smash Universe

- Register fighters in `history` on spawn and clear on removal or death (generation change).
- Measure `INTERP_DELAY` rather than guessing: record a remote character's rendered position on a client and the server's position history for the same time ([K24](K24%20What%20remote%20viewers%20see.md)).
- Keep the approved M1 feel: compare hit rates before and after at Wired and Wi-Fi; the change should mainly help 4G/3G attackers and reduce generous hits at low ping.
- Grabs and parries do not rewind: they need the defender's present state.

## Failure checklist
- Rewind uncapped or driven by a client-sent timestamp.
- History not cleared on respawn (an old body position from before death gets hit).
- Rewinding walls (static LOS should use the present map).
- `os.clock()` history mixed with `GetServerTimeNow()` queries.

## Sources
- [Gambetta: Lag compensation](https://www.gabrielgambetta.com/lag-compensation.html) (read).
- [SnapNet part 3](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/) (read; backward reconciliation, bounded rewind).
- [Riot VALORANT netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode) (read; capped rewind).
- [Edgegap Overwatch deep dive](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback) (secondary summary of the GDC 2017 talk; read; 220 ms claim unverified against the talk).
- Local export `CombatAssist088.lua` lines 51-97.

## Evidence limits
Roblox's real interpolation delay for characters is not documented in the pages read; 0.1 s is an assumption.

## Next exercise
Implement `positionAt` as a pure module and unit-test it with synthetic samples (exact sample, between samples, older than history).

Related: [K Combat Systems Engineering](INDEX.md) · [K25 Favor-the-attacker policy table](K25%20Favor-the-attacker%20policy%20table.md) · [Lag compensation as a bounded fairness decision](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Lag%20compensation%20as%20a%20bounded%20fairness%20decision.md) · [EP01 Authority epochs after a predicted impact](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md)

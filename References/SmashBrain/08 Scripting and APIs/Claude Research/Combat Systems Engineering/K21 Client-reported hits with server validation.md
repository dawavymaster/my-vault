---
title: K21 Client-reported hits with server validation
tags: [research, combat, networking, security, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K21 Client-reported hits with server validation

**Purpose:** if a move ever lets the attacker's client report what it hit (for example a long-range skill shot where the server rewind is not enough), this is the minimum validation that keeps it from becoming an exploit.

## Mechanism

Roblox's security guidance describes the safe shape: the client does not name a victim to damage; it reports where it attacked from and what it thinks it hit, and the server checks each claim with latency tolerance. ClientCast, which hands casting to clients, states openly that its server checks only identity, part existence and NaN, and that plausibility is the game's job; its README example adds a reach allowance of base reach plus ping times target speed.

Checks, cheapest first:
1. **Structure:** types, finite numbers, the part is a real instance under a fighter, the activation id is open and belongs to this player ([K30](K30%20Validating%20combat%20remote%20arguments.md)).
2. **State:** the attacker is alive, in the move's active window (with a grace of about one RTT after it closes), not stunned, the target is an enemy, alive, not invincible.
3. **Origin:** the claimed origin is within tolerance of the attacker's server position (tolerance grows with ping, capped).
4. **Target:** the claimed hit position is within tolerance of the target's server position or its rewound position.
5. **Obstruction:** no **static** geometry between origin and hit (dynamic objects excluded so latency does not reject honest hits).
6. **Rate and count:** the activation can hit each target once and at most N targets.

## Luau sketch (server)

```lua
--!strict
local MAX_PING = 0.3 -- seconds; beyond this, stop extending tolerance (ponytail: fixed cap; tune from telemetry)

local function plausible(player: Player, origin: Vector3, hitPos: Vector3, target: Model, reach: number, staticLos: RaycastParams): boolean
	local char = player.Character
	local aRoot = char and char:FindFirstChild("HumanoidRootPart") :: BasePart?
	local tRoot = target:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not aRoot or not tRoot then return false end
	for _, v in { origin, hitPos } do
		if v.X ~= v.X or not (math.abs(v.X) < 1e5 and math.abs(v.Y) < 1e5 and math.abs(v.Z) < 1e5) then return false end
	end
	local ping = math.min(player:GetNetworkPing(), MAX_PING)
	local slack = 2 + ping * 30 -- 30 studs/s covers sprint speed; flight heroes need their own number
	if (origin - aRoot.Position).Magnitude > slack then return false end
	if (hitPos - tRoot.Position).Magnitude > slack + 3 then return false end
	if (hitPos - origin).Magnitude > reach + slack then return false end
	return workspace:Raycast(origin, hitPos - origin, staticLos) == nil
end
```

## Application to Smash Universe

Default stays server-detected hits ([K20](K20%20Predicted%20presentation%20with%20authoritative%20hits.md), [K22](K22%20Server%20rewind%20for%20melee.md)). Client reports are a narrow exception per move, flagged in move data, never for M1 or grabs. Log every rejected claim with reason codes for tuning ([Hit plausibility beyond a claimed target](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Hit%20plausibility%20beyond%20a%20claimed%20target.md)).

## Failure checklist
- Trusting a client-supplied victim list.
- Tolerance that scales with ping without a cap (a fake 5-second ping gives huge reach).
- Obstruction test against dynamic parts (rejects honest hits) or none at all (wall hacks).
- No once-per-target ledger per activation.

## Sources
- [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary): read "Weapon targeting" and value validation.
- [ClientCast README](https://github.com/PysephWasntAvailable/ClientCast): read "Casting on the client".
- [Player:GetNetworkPing](https://create.roblox.com/docs/reference/engine/classes/Player): read.

## Evidence limits
`GetNetworkPing` is measured by the engine, but whether an exploiter can inflate it by delaying traffic was not researched; treat it as a hint and cap it.

## Next exercise
Write five malicious payloads (wrong player, NaN, far origin, through wall, repeat target) and confirm the sketch rejects each in a unit test ([K60](K60%20Pure%20combat%20core%20for%20unit%20tests.md)).

Related: [K Combat Systems Engineering](INDEX.md) · [K64 Combat exploit checklist](K64%20Combat%20exploit%20checklist.md) · [K30 Validating combat remote arguments](K30%20Validating%20combat%20remote%20arguments.md)

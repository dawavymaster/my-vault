---
title: K31 Unreliable remotes for cosmetic traffic
tags: [research, combat, networking, unreliable, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K31 Unreliable remotes for cosmetic traffic

**Purpose:** move frequent, replaceable combat data (aim while charging, beam endpoints, charge level) off the reliable channel so it never delays an M1 intent or a hit cue.

## Mechanism

`UnreliableRemoteEvent` trades delivery and order for lower latency and traffic: lost messages are not resent and later messages do not wait for earlier ones. It suits short-lived effects and continuously changing values. Limits: payloads over 1,000 bytes are dropped (Studio logs how far over); excess client messages above the throttle are dropped; messages with no listener are discarded. Order is not guaranteed, so each message should carry a sequence number or timestamp and receivers ignore anything older than the newest seen. Buffers are encoded compactly when sent.

Reliable remotes are ordered **across all reliable remotes**, so a burst of cosmetic reliable messages can delay a following gameplay message on the same connection. That is the main reason to split.

## Luau sketch

```lua
--!strict
-- Client: stream aim at most 20 Hz while channeling a beam
local AimStream = game.ReplicatedStorage.Combat.Aim :: UnreliableRemoteEvent
local seq, lastSent = 0, 0
game:GetService("RunService").Heartbeat:Connect(function()
	if not Channeling.active then return end
	local now = os.clock()
	if now - lastSent < 0.05 then return end
	lastSent = now
	seq = (seq + 1) % 65536
	AimStream:FireServer(seq, workspace.CurrentCamera.CFrame.LookVector)
end)

-- Server: keep only the newest (wrap-aware compare)
local newest: { [Player]: number } = {}
AimStream.OnServerEvent:Connect(function(player, s, dir)
	if type(s) ~= "number" or typeof(dir) ~= "Vector3" then return end
	local last = newest[player]
	if last then
		local d = (s - last) % 65536
		if d == 0 or d > 32768 then return end -- duplicate or older
	end
	newest[player] = s
	Channel.setAim(player, dir) -- validated, normalized and turn-rate-limited inside
end)
```

## Application to Smash Universe

Good candidates: beam aim for channeled moves (Cyclops, Superman heat vision), charge level of the Haymaker Charge for remote viewers' glow, Lantern construct pointing, flight banking for presentation. Bad candidates: any intent that starts, ends or cancels an action; hit cues; damage numbers; G triggers.

The server still validates every unreliable message and limits turn rate, because aim drives the hitbox of a channeled beam.

## Failure checklist
- Start/stop of an action sent unreliably (lost stop = stuck beam).
- No sequence number (old aim overrides new).
- Payload size creeping up as fields are added.
- Server trusting aim without a turn-rate limit (instant 180-degree beam snaps).

## Sources
- [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) (read).
- [Remote events guide: UnreliableRemoteEvents and throttling](https://create.roblox.com/docs/scripting/events/remote) (read).

## Evidence limits
No traffic measurement; 20 Hz is a guess.

## Next exercise
Find every reliable `FireAllClients` that runs inside a Heartbeat loop in the client/server scripts; each is a candidate to move.

Related: [K Combat Systems Engineering](INDEX.md) · [K27 Remote delivery guarantees](K27%20Remote%20delivery%20guarantees.md) · [Unreliable streams for replaceable presentation state](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Unreliable%20streams%20for%20replaceable%20presentation%20state.md) · [EP42 Lossy cosmetic streams without stale visual resurrection](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP42%20Lossy%20cosmetic%20streams%20without%20stale%20visual%20resurrection.md)

---
title: K20 Predicted presentation with authoritative hits
tags: [research, combat, networking, prediction, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K20 Predicted presentation with authoritative hits

**Purpose:** the recommended client/server split for every Smash attack: the attacker's client starts the move instantly, the server decides the hit, and the client reconciles.

## Mechanism

Client-side prediction hides latency for the player's own actions: the client applies its input right away and later corrects to the server's answer. Gambetta's version numbers each input, keeps the unacknowledged ones, and replays them after each server update. For combat, a simpler form works: predict **presentation** only (animation, whoosh, trail, small self-movement), never damage. Irreversible events (KO, damage numbers) wait for the server, as Gambetta also advises for things like death.

Flow:
1. Client checks its local copy of the state (not stunned, cooldown elapsed according to replicated deadlines); if allowed, it plays the wind-up and sends `Intent{action, seq, aim}`.
2. Server validates and either accepts (starts the authoritative timeline) or rejects.
3. Server replies to the attacker: `Result{seq, outcome}` where outcome is Rejected, Whiff, Hit, Blocked, Parried, Armored.
4. Client reconciles: on Rejected, cancel the swing within a few frames (blend out, refund local cooldown display); on Hit, play impact; on Parried, play own stagger.

## Luau sketch (client)

```lua
--!strict
local pending: { [number]: { started: number, track: AnimationTrack? } } = {}
local seq = 0

local function tryAttack(action: string, aim: Vector3)
	if not LocalState.canAct(action) then return end -- mirrors server rules; may be wrong, server decides
	seq += 1
	pending[seq] = { started = os.clock(), track = Present.playWindup(action) }
	Request:FireServer(action, seq, aim)
end

Result.OnClientEvent:Connect(function(s: number, outcome: string)
	local p = pending[s]
	if not p then return end
	pending[s] = nil
	if outcome == "Rejected" and p.track then p.track:Stop(0.08) end
	Present.outcome(outcome) -- impact, block spark, parry stagger
end)
```

Clean up `pending` entries older than about one second (lost replies after respawn).

## Application to Smash Universe

The export already sends intent only and lets clients play poses; the missing pieces are the **sequence number** and the **explicit result reply** to the attacker, so a rejected M1 (busy, cooldown, stunned by a hit that the client had not seen yet) cancels cleanly instead of playing a phantom punch. Keep FX for everyone else as server cues.

## Failure checklist
- Client predicts damage numbers or health bars.
- No reject path: phantom swings when the server refuses.
- Client's local rule copy diverges from server data (drive both from the same move data module in ReplicatedStorage, server-only secrets excluded).
- Predicted self-movement (lunges) without correction to the server position.

## Sources
- [Gambetta: Client-side prediction and server reconciliation](https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html) (read).
- [Server authority model](https://create.roblox.com/docs/projects/server-authority): prediction concepts (read).
- Local export `SpiderCombatServer` and `SpiderClient` description in [Code map](../../SMASH%20Production/Code%20map.md).

## Evidence limits
Pattern synthesis; not run.

## Next exercise
Add a seq/result pair to the M1 only, in a copy of the place, and count phantom swings under 3G before and after.

Related: [K Combat Systems Engineering](INDEX.md) · [K05 Instance stitching and predicted effects](K05%20Instance%20stitching%20and%20predicted%20effects.md) · [K28 Combat remote schema](K28%20Combat%20remote%20schema.md) · [Sequence numbers and action identity](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Sequence%20numbers%20and%20action%20identity.md)

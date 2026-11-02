---
title: K33 Attributes versus remotes for combat state
tags: [research, combat, networking, attributes, replication]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K33 Attributes versus remotes for combat state

**Purpose:** decide which combat facts replicate as attributes (state) and which as remote cues (events), and how clients cope with the two arriving in either order.

## Mechanism

- **Attributes are state:** the latest value replicates to every client automatically, late joiners get it, and code can read it at any time. Good for "stunned until t", "blocking", "combo count", "hero".
- **Remotes are events:** they say something happened once (a hit, a parry, a slam). Late joiners miss them; that is fine for momentary effects.
- **No ordering between them:** Roblox does not guarantee whether a property or attribute change reaches a client before or after a remote fired right after it. Under server authority, Roblox repeats the warning for remotes versus property and attribute updates.

So a client should treat the cue and the state as independent: the cue drives momentary presentation using data it carries; the state drives ongoing presentation (stun pose loop, block stance, HUD) by observing attribute changes.

## Luau sketch (client)

```lua
--!strict
local function watchStun(char: Model)
	local function refresh()
		local left = (char:GetAttribute("StunnedUntil") or 0) - workspace:GetServerTimeNow()
		Present.setStunned(char, left > 0, left)
	end
	char:GetAttributeChangedSignal("StunnedUntil"):Connect(refresh)
	refresh()
end
```

The stun pose ends locally when the deadline passes (a timer re-checks at `left`), not when another attribute change arrives.

## Application to Smash Universe

The export does both: it writes `StunnedUntil` and also calls `pose(target, "MeleeHitStun099", stun)` and fires `FX:FireAllClients("Hit", ...)`. Recommendations:
- Make the stun pose a pure function of the replicated deadline (as above) so it cannot desync from the server's stun.
- Keep impact flash, damage number and sound on the cue.
- Late joiners and spectators then see correct ongoing states.
- Keep the attribute count per character low ([K04](K04%20Simulation%20access%20and%20attribute%20sync.md)).

## Failure checklist
- Client starts a stun pose from the cue and ends it on a fixed local timer (drifts from server stun).
- Client effect reads an attribute inside the cue handler and gets the old value.
- Momentary events stored as attributes ("LastHitTime") and diffed on clients (missed when two hits land in one replication step).

## Sources
- [Attributes: replication order](https://create.roblox.com/docs/scripting/attributes) (read).
- [Server authority model: remote events warning](https://create.roblox.com/docs/projects/server-authority) (read).
- Local export `Combat.Hit` (attribute writes then FX).

## Evidence limits
How `pose()` is implemented on the server was not read.

## Next exercise
Trace `pose()` in live source and record whether it replicates through attributes or a remote.

Related: [K Combat Systems Engineering](INDEX.md) · [K32 VFX cue replication](K32%20VFX%20cue%20replication.md) · [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md) · [Late join snapshots and incremental updates](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Late%20join%20snapshots%20and%20incremental%20updates.md)

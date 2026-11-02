---
title: K01 Combat architecture map
tags: [research, combat, engineering, architecture, networking]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K01 Combat architecture map

**Purpose:** one picture of every layer an M1, X/C/V or G passes through, so that any combat change can be placed in the right layer. Read it before touching combat code or briefing a helper.

## Mechanism

A server-authoritative brawler on Roblox has six layers. Each one has a single owner.

| Layer | Runs on | Owns | Must never own |
|---|---|---|---|
| 1. Input capture | Client | Key and button reading, the local input buffer, aim direction | Damage, targets, timings |
| 2. Intent message | Client to server remote | "I want to do action A with aim D, sequence S" | Positions, hit lists, damage numbers |
| 3. Admission | Server | Rate limit, type checks, "is this fighter allowed to act now" | Presentation |
| 4. Move timeline | Server | Startup, active and recovery deadlines; state machine transitions | Animation playback timing on clients |
| 5. Hit query and resolution | Server | Spatial query, rewind policy, block/parry/armor rules, damage, stun, knockback | Visual effects |
| 6. Presentation | Every client | Animation, VFX, sound, camera shake, hit flash | Any gameplay decision |

The rules that keep these layers honest:
- Information flows down the table on the server and back out as **results** (attributes and cue remotes). A client never sends a layer-5 fact.
- The attacker's own client may **predict** layer 6 (start its swing animation and whoosh at once) but only plays the impact after the server confirms, or plays it tentatively and cancels it cleanly (see [K20](K20%20Predicted%20presentation%20with%20authoritative%20hits.md)).
- Layers 4 and 5 read time from one server clock and read numbers from one move-data table ([K57](K57%20Data-driven%20move%20definitions.md)).

## Application to Smash Universe

The exported code already follows most of this shape (source: `Blender/Cine189/src2`, an export that predates the 2026-10-17 tuning pass, so numbers differ from live):
- Layer 2 is `ReplicatedStorage.SpiderCombat.Request` with `(action, value)`; the header comment says remotes carry intent, never damage or target positions.
- Layer 3 is `SpiderCombatServer`: a per-player 40-per-second window, then `Combat.Action`.
- Layer 4 is a mix of attributes ending in `Until` (`StunnedUntil`, `BusyUntil`, `M1RecoveryUntil099`) and `task.delay` callbacks.
- Layer 5 is `Combat.Hit` plus `CombatAssist088.MeleeTargets` (a math cone test with a small fixed rewind).
- Layer 6 is `FX:FireAllClients(...)` read by `FX135Client`, `CombatFX090`, `VFXClient181`.

Gaps this track addresses: timings are spread across many hero packs instead of one data table; the state machine is implicit in attribute checks; the rate limit is one global counter; knockback writes velocity on a client-owned body; and there is no automated combat test. Each gap has its own note in the [index](INDEX.md).

## Failure checklist
- A remote argument is used as a target, position or damage value without a server recomputation.
- A move's damage window is driven by a client animation event.
- The same timing number exists in two places (cue module and server pack).
- A presentation script writes a gameplay attribute.
- A gameplay rule (G-only knockdown, 0.35 s grab cap, 1.1 s post-combo pause) is enforced only by convention, not by code or a data check ([K58](K58%20Move%20data%20lint%20against%20owner%20rules.md)).

## Sources
- Roblox, [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics): read the whole page; the server's four jobs (receive, validate, execute, replicate) are the basis of layers 3 to 5.
- Roblox, [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary): read validation layers and the weapon-targeting section.
- Local code: `ServerScriptService.SpiderCombat.lua`, `SpiderCombatServer.lua`, `CombatAssist088.lua` in `Blender/Cine189/src2` (read the M1, Hit, targets and history sections).

## Evidence limits
The layer split is a design synthesis. The code reading is from an export, not the live place; live numbers changed on 2026-10-17 and 2026-10-25.

## Next exercise
Pick one hero kit and fill the six-layer table with the actual script and line for each layer; anything with two owners is the first refactor candidate.

Related: [K Combat Systems Engineering](INDEX.md) · [K02 Audit of the exported M1 path](K02%20Audit%20of%20the%20exported%20M1%20path.md) · [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md) · [Combat intent as the network contract](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Combat%20intent%20as%20the%20network%20contract.md) · [Code map](../../SMASH%20Production/Code%20map.md)

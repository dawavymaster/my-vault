---
title: K05 Instance stitching and predicted effects
tags: [research, combat, networking, vfx, server-authority]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K05 Instance stitching and predicted effects

**Purpose:** how Roblox lets a client create an object before the server confirms it, and the "undoable effect" rule that applies to every predicted hit spark in Smash Universe.

## Mechanism

**Instance stitching** (server authority only): when a ModuleScript running on both sides creates an instance inside a `BindToSimulation` callback, both machines derive the same identifier from four inputs: the class, the source (the script, or the template being cloned), the simulation frame, and a per-script call counter that resets each frame. When the server's copy arrives it merges with the client's early copy. The instance must be parented into the game before that frame ends; holding it and parenting later breaks the match. Only non-simulated properties (Name, Size, Parent) may be set before parenting.

**Undoable effects** (applies always): a predicting client can show an effect for something that never happens on the server. Roblox's guidance is to keep a small state machine in the simulated data and have a separate RenderStepped reader turn state changes into particles and sounds, so a rollback that changes the state also changes what is shown. Their grenade example plays the explosion only when the state has just become Exploded and the timer is still under 0.2 s, which stops a late or replayed state from firing a stale burst.

**Smoothing:** to hide corrections, render a massless, anchored, non-colliding copy that follows the simulated object with `TweenService:SmoothDamp` (example smoothing time 0.07 s). Their soccer template only smooths after a large jump.

## Application to Smash Universe

Smash does not use server authority, but the same rule applies to the attacker's predicted swing:
- Predicted on the attacker client: wind-up animation, whoosh, limb trail (non-mesh Trail/Beam per owner rule).
- Confirmed only: impact flipbook, hit flash, damage number, victim reaction, camera shake.
- If the client chooses to show an early "tentative" spark, it must be cancellable within a few frames when the server reply says Blocked, Parried or Missed ([K20](K20%20Predicted%20presentation%20with%20authoritative%20hits.md)).
- Reuse the grenade age test for every server cue: drop an impact cue older than its useful window instead of replaying it (matches [EP24](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md)).

```lua
-- Presentation reader: play a confirmed impact once, never a stale one
local MAX_IMPACT_AGE = 0.25 -- ponytail: fixed window; tune per move if needed
FX.OnClientEvent:Connect(function(kind, target, attacker, serverTime)
	if kind ~= "Hit" or typeof(serverTime) ~= "number" then return end
	if workspace:GetServerTimeNow() - serverTime > MAX_IMPACT_AGE then return end
	playImpact(target, attacker) -- spatial non-mesh emitter at the contact attachment
end)
```

## Failure checklist
- A predicted impact flash with no cancel path.
- A cue replayed after a long freeze or stream-in.
- Creating a predicted instance and parenting it on a later frame.

## Sources
- [Server authority techniques](https://create.roblox.com/docs/projects/server-authority/techniques): read "Predictive instance creation", "Position smoothing", "Playing sounds and visual effects".
- [SnapNet rollback article](https://snapnet.dev/blog/netcode-architectures-part-2-rollback/): read the requirements section on tracking whether an effect was triggered and cancelling it on rollback.

## Evidence limits
Stitching behavior not tested; a DevForum report (lead) describes odd rollbacks on fast stitched projectiles.

## Next exercise
Add a server timestamp to one existing FX cue in a copy of the place and log how many cues arrive older than 0.25 s under the 3G preset.

Related: [K Combat Systems Engineering](INDEX.md) · [K03 Roblox server authority beta](K03%20Roblox%20server%20authority%20beta.md) · [K32 VFX cue replication](K32%20VFX%20cue%20replication.md) · [Confirmed hits versus predicted contact](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Confirmed%20hits%20versus%20predicted%20contact.md)

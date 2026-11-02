---
title: K47 Ownership during knockback
tags: [research, combat, physics, network-ownership, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K47 Ownership during knockback

**Purpose:** decide who simulates a character while it is being pushed, stunned or knocked down, and which Humanoid calls only work from the owner.

## Mechanism (from the docs)

- Physics is distributed: each unanchored assembly has a network owner (server or one client). The owner simulates it and others receive the result. Players own their own characters in practice; the engine also hands nearby loose parts to clients automatically.
- The server can force ownership with `SetNetworkOwner(nil)` and give it back with `SetNetworkOwnershipAuto()`. Roblox advises doing this conservatively for player-interacted objects because it can make physics jittery for clients (the owning player now sees server-simulated, delayed motion of their own body).
- An owning client can do anything to its assembly: teleport, change speed, set velocities to extreme or NaN values, fire or suppress Touched. That is why server-side validation of movement is hard and why Roblox points to server authority as the eventual fix.
- `Humanoid:ChangeState()` works from a LocalScript when the client owns the character, or from the server when the server owns it. `SetStateEnabled` does not replicate in either direction. `PlatformStand` is a property that replicates.
- Velocity writes and impulses on a part owned through automatic ownership work from either side; on a server-owned part only the server can do it.

## Application to Smash Universe

The export does three different things:
1. M1 push: writes `AssemblyLinearVelocity` on the victim from the server without changing ownership. Works if the engine accepts server writes on an automatically owned character; the owning client may then simulate from the new velocity with its own humanoid control. Treat as best-effort.
2. Pulls and zips: `SetNetworkOwner(nil)` on both roots for the move, restored after. Correct for scripted paths.
3. Knockdown recovery: `h.PlatformStand = false; h:ChangeState(GettingUp)` from the server **after** ownership returned to auto. Per the reference, the `ChangeState` call is likely ignored for a player-owned character; the `PlatformStand = false` part is what actually frees the player. Verify before relying on GettingUp.

Recommended policy:
- **Short pushes (M1, finisher):** keep client ownership; apply the push on the server and also send the victim's client a `Push{velocity, until}` cue so its own simulation applies the same push immediately (the server value is authoritative for the result; the client applies for responsiveness). Server checks the victim's position afterward with movement validation tolerance.
- **Launches and carries (G, grabs):** server ownership for the whole controlled phase, then return to auto when the victim lands or the cap expires.
- **Humanoid state changes for players:** use `PlatformStand` from the server, or a remote telling the owning client to change state; avoid server `ChangeState` on player characters.

## Failure checklist
- Server `ChangeState` on a player character and assuming it happened.
- Ownership never returned after an error (player stuck laggy until respawn).
- Switching ownership every few frames (visible snapping).
- Trusting the victim client's reported position during knockback without bounds.

## Sources
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership) (read fully).
- [Network ownership, movement validation and physics (security)](https://create.roblox.com/docs/scripting/security/network-ownership) (read).
- [Humanoid reference: ChangeState, SetStateEnabled, PlatformStand](https://create.roblox.com/docs/reference/engine/classes/Humanoid) (read).
- [BasePart: AssemblyLinearVelocity, ApplyImpulse](https://create.roblox.com/docs/reference/engine/classes/BasePart) (read ownership paragraphs).
- Local export `SpiderCombat.lua` lines 153, 319-366.

## Evidence limits
Whether server velocity writes on a player character take effect reliably was not tested; forum leads disagree.

## Next exercise
Log the victim client's root velocity for 0.3 s after a server M1 push, with and without the client-side `Push` cue, in a 2-client test.

Related: [K Combat Systems Engineering](INDEX.md) · [K46 Knockback mover choice](K46%20Knockback%20mover%20choice.md) · [K48 Knockback recipes for finisher and G](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md) · [Physics ownership and gameplay authority](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Physics%20ownership%20and%20gameplay%20authority.md)

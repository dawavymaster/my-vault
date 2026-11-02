---
title: K04 Simulation access and attribute sync
tags: [research, combat, networking, server-authority, attributes]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K04 Simulation access and attribute sync

**Purpose:** the data rules a combat state machine must follow to survive rollback under Roblox server authority, and why they are good rules even without it.

## Mechanism

Under server authority, predicted instances are compared step by step. The engine automatically compares properties marked **simulation access** (for example `BasePart.CFrame`, `AssemblyLinearVelocity`, `ApplyImpulse`, the spatial query methods). Custom data is compared through **attributes**: any attribute mismatch on a predicted instance triggers a full rollback, so attributes are the intended home for health, stun deadlines, combo counters and similar state. Writes to those attributes should happen only inside `BindToSimulation` callbacks.

Replication limits: an attribute only replicates if it is among the first 64 on its instance, its name is at most 50 characters, and a string value is at most 50 characters.

Properties without simulation access cannot be touched inside the callback. The documented workaround is to store the wanted value in an attribute during simulation, then copy it into the real property in `PostSimulation` or `RenderStepped`.

The WorldRoot spatial queries (`Raycast`, `Blockcast`, `Spherecast`, `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart`, `Shapecast`) are all tagged with simulation access in the API reference, so hit queries can run inside the simulation.

## Application to Smash Universe

The current state already lives in attributes (`StunnedUntil`, `KnockdownUntil`, `BusyUntil`, `M1ChainCount099`, `LastAttacker`...). To keep a future migration possible and to keep tests simple:
- **Count attributes per character.** Costume, skin, campaign and combat systems all write attributes on the same model. Keep combat state on a dedicated child (for example a `Combat` Configuration under the character) so it never competes for the first 64 slots.
- **Shorten names.** `M1RecoveryUntil099` is fine; avoid long build-suffixed strings near 50 characters.
- **Numbers over strings.** `M1ChainTarget099` stores a target name string; prefer a numeric fighter id.
- **Deadlines over durations.** A deadline (`StunnedUntil = t + 0.3`) is a pure value that compares cleanly across machines; a running timer that decrements every frame invites drift.

## Failure checklist
- A gameplay value stored only in a Luau table on the server (invisible to prediction and to the client HUD).
- A string attribute that can exceed 50 characters (silently not replicated).
- Combat attributes written from a presentation script.
- More than about 40 attributes on a character model after all systems run (inspect in Play mode).

## Sources
- [Server authority model](https://create.roblox.com/docs/projects/server-authority): read "State sync with attributes", "Attribute limits", "Simulation access".
- [WorldRoot reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot): checked the simulation access tag on each query method.
- [BasePart reference](https://create.roblox.com/docs/reference/engine/classes/BasePart): checked ApplyImpulse tags.
- [Attributes guide](https://create.roblox.com/docs/scripting/attributes): read replication order.

## Evidence limits
Attribute count on live characters was not measured.

## Next exercise
In a Studio play test, run `#character:GetAttributes()` style counting in the command bar on one hero after spawning, equipping a skin and taking a hit; record the total.

Related: [K Combat Systems Engineering](INDEX.md) · [K03 Roblox server authority beta](K03%20Roblox%20server%20authority%20beta.md) · [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md) · [K33 Attributes versus remotes for combat state](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md)

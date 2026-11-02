---
title: K61 Automated combat harness in Studio
tags: [research, combat, testing, qa, studio]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K61 Automated combat harness in Studio

**Purpose:** a design for end-to-end combat tests that run real servers and clients in Studio, drive inputs automatically, and check outcomes, so changes to M1, hitboxes or knockback can be verified without the owner hand-testing.

## Mechanism (tools that exist)

- **StudioTestService:** start a solo or multiplayer test from code. `ExecuteMultiplayerTestAsync` launches one server plus up to 8 client DataModels and yields until the server calls `EndTest(result)`; `GetTestArgs` passes a configuration into the test; `AddPlayers` and `LeaveTest` simulate joins and disconnects. Some members (EditModeActive) are plugin-only.
- **VirtualInput** (from `UserInputService:CreateVirtualInput()`): injects keyboard, mouse and pointer events processed like real hardware; intended for testing; throws if it would touch Roblox's CoreGui.
- **Network Simulator** (beta): per-direction latency, jitter and loss presets applied to playtests ([K62](K62%20Network%20condition%20test%20matrix.md)).
- **Multi-client simulation:** up to eight clients manually; usually one or two suffice.
- **Pause and step:** pause server or client and step 1/60 s to inspect a contact frame.

## Harness design for Smash

1. **Arena fixture:** a flat test map with a wall, a ledge and a known spawn layout (not the live maps).
2. **Bots or clients:** two clients for PvP scenarios; NPC dummies driven through the same `Combat.Action` path for server-only scenarios (the existing Training AI and `AdminNPC155` already route attacks through `Combat.Action`).
3. **Scripted scenario:** the server reads `GetTestArgs()` (scenario name, preset), positions fighters, tells client A (via a test-only remote compiled out of live builds) to press M1 at given times using `VirtualInput`.
4. **Recording:** the server logs every intent, hit outcome, state transition and position at each Heartbeat into a table ([K63](K63%20Replay%20logs%20and%20sync%20tests.md)).
5. **Assertions:** e.g. "4-hit string lands 4 hits within 1.6 s on a stationary dummy", "two attackers alternating never keep the victim stunned more than the budget", "Block release is never dropped under 500 intents/s spam", "X/C/V never sets KnockdownUntil".
6. **Result:** `EndTest({passed = ..., failures = ...})`, printed and saved to the vault as evidence with the preset used.

## Application

- Run only in a copy of the place or a dedicated test place; never in the live game file (owner rules forbid unapproved live changes).
- Keep test-only remotes behind `RunService:IsStudio()` and a flag; strip them before publish.
- Visual acceptance still needs a human at normal speed for feel; the harness proves mechanics, not fun.

## Failure checklist
- Test remote shipped to live servers.
- Assertions on exact physics distances (use ranges).
- Harness that bypasses `Combat.Action` (tests the wrong path).
- Claiming feel improvements from harness passes.

## Sources
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) (read: multi-client, pause/step, scriptable services table).
- [StudioTestService reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService) (read member list and ExecuteMultiplayerTestAsync).
- [VirtualInput reference](https://create.roblox.com/docs/reference/engine/classes/VirtualInput) and [UserInputService:CreateVirtualInput](https://create.roblox.com/docs/reference/engine/classes/UserInputService) (read).

## Evidence limits
None of these services were invoked; security contexts for running them from a plugin versus a script were only partly checked.

## Next exercise
Write scenario 1 (stationary dummy, 4-hit string) as a server script in a throwaway place using NPC-driven `Combat.Action` calls only (no VirtualInput yet) and capture the log.

Related: [K Combat Systems Engineering](INDEX.md) · [K60 Pure combat core for unit tests](K60%20Pure%20combat%20core%20for%20unit%20tests.md) · [K16 Hitbox debug visualizer](K16%20Hitbox%20debug%20visualizer.md) · [Training AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Training%20AI.md)

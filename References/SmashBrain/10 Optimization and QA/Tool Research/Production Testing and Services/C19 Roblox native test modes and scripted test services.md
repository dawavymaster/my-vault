---
title: "Roblox native test modes and scripted test services"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Roblox native test modes and scripted test services

## Evidence and fit

The official [Studio testing guide](https://create.roblox.com/docs/studio/testing-modes) documents client/server simulation, multi-client sessions, device and network simulation, and Studio-only scripted testing services. Pause/resume does not pause all scripts and callbacks. The [StudioTestService reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService) marks test-launch methods with Plugin Security. [VirtualInput](https://create.roblox.com/docs/reference/engine/classes/VirtualInput) documents key, mouse, pointer and text methods.

The coordinator’s [local member-only probe](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Records/studio-member-probe.json), observed 2026-10-25 06:19:00 UTC in Edit mode, found StudioTestService accessible and `ExecuteMultiplayerTestAsync`, `ExecutePlayModeAsync` and `ExecuteRunModeAsync` readable as functions. No method was invoked. This confirms member discovery, not invocation permission, successful sessions or runtime correctness. VirtualInput availability remains unverified.

## Proposed adoption trial

This deserves investigation before adding browser tools for an in-game testing problem. Start by checking exact local availability and execution context without launching a disruptive session. If a test session is authorized, choose a small scenario with an observable result: two clients spawn, one performs an approved ability, and both observe the expected state. Define a timeout and cleanup path so a failed assertion does not leave abandoned clients or persistent test configuration.

Keep simulated input attached to the intended test context. Record press and release behavior, selected client and screen/device profile. A command that sends a key is not evidence that the intended gameplay action occurred. Confirm the player-visible outcome and the relevant server decision separately. If input fails, inspect focus and context before adding arbitrary delays or repeated presses.

## Acceptance and limits

Pass when the local API and permission boundary are verified, the seeded failure is detected and the test ends cleanly. Fail if the harness reports success after merely launching clients, if a service name from documentation is assumed available or if an emulated device is claimed to prove real mobile thermal performance.

Be careful with paused animation inspection. A frozen pose does not mean all runtime logic stopped; a callback that continues may alter the conditions being studied. Use normal-speed playback and controlled diagnostic captures for timing conclusions. Network simulation provides repeatable conditions, but it does not represent every production connection. Published-only services still need their own verification context.

**Pilot prompt:** Inspect native test capability and permissions first. Propose one bounded multi-client or input scenario with an observable result, timeout and cleanup. Distinguish service availability, successful test execution and player-visible correctness; do not infer any from the others.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Roblox MicroProfiler for native performance evidence](C10%20Roblox%20MicroProfiler%20for%20native%20performance%20evidence.md), [TestEZ for focused Roblox logic contracts](C15%20TestEZ%20for%20focused%20Roblox%20logic%20contracts.md), [Roblox Developer Console for native diagnostic evidence](C20%20Roblox%20Developer%20Console%20for%20native%20diagnostic%20evidence.md), [Native combat QA from contract to player evidence](W01%20Native%20combat%20QA%20from%20contract%20to%20player%20evidence.md)

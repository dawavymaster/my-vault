---
title: "Multiplayer ability evidence - late messages and legal cleanup"
tags: [research, roblox, engineering, tools, integration, workflow]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Multiplayer ability evidence - late messages and legal cleanup

**Type:** Original integration and optimization workflow. **Disposition:** Proposed; not executed.

## The scenario and constraints
The player presses an ability twice while the first confirmation is delayed. One client predicts the startup, another joins late, and the attacker respawns before a delayed callback fires. A local single-client test can miss every important failure here. This original workflow turns those events into an explicit test contract without changing the approved gameplay design.

For SMASH, retrieve the current scoped M1/parry and X/C/V limits rather than repeating the stale blanket G-only shorthand. Preserve BZ1 locomotion and unchanged flying characters. Do not enable a new global physics-authority mode simply to make the test easier. Other genres need their own legal-state rules rather than inheriting superhero combat assumptions.

## State and evidence contract
Give the proposed activation a request identity, actor identity and character-generation identity. Log acceptance or rejection on the server, the reason, authoritative start/end and the relevant cleanup owner. Log the client's predicted feedback and acknowledgment separately. These are proposed instrumentation fields, not claims about the current script's existing API.

Use clocks carefully. A timestamp from one process cannot be directly subtracted from another process's clock without a defined synchronization basis. Sequence IDs and per-process durations can establish ordering even when absolute clocks differ. Preserve enough evidence to distinguish duplicate requests, duplicate delivery and duplicate execution.

## Test matrix
Begin with a normal two-client run. Then delay outbound traffic so the request arrives late; separately delay inbound traffic so the server response arrives late. Introduce jitter and modest documented loss while retaining the actual applied units. Record that the simulator was applied, not merely selected. Restore the baseline condition and confirm recovery.

For each condition, test rapid repeated input, a request after the cooldown legitimately expires, target death, attacker respawn and late observation. Do not assume a lossy cosmetic update must arrive; design the presentation so a missing update cannot leave a permanent state. Reliable authoritative decisions should still be validated by the server rather than trusted because they came through a particular transport.

## Use tests where they help
Pure state-transition and idempotence logic can use a small owned assertion harness. If the project already uses TestEZ, its archived upstream status should be disclosed and compatibility verified. Do not add the framework just to create tests that restate implementation constants. The meaningful assertions concern legal transitions, duplicate spending, cancellation and cleanup ownership.

Runtime observations cover engine replication and actual player feedback. A correct state machine can still display a confusing attack, and an attractive animation can still award damage twice. Inspect both sides. If a particular tool cannot start or inspect multiple clients, record the missing coverage rather than silently substituting a solo run.

## Acceptance and recovery
The server must execute each accepted activation at most as intended, reject invalid requests, and release control within current rules. Clients must reach an understandable final state after loss, delay or respawn. Late observers should not receive obsolete effects whose owners no longer exist. A canceled activation must not destroy a newer activation's objects.

Keep the test harness and instrumentation removable. Roll back any proposed change that creates inconsistent outcomes or changes the owner's approved controls. A final report should identify conditions tested, repetitions, exact observed failures and which scenarios still need real-network or device evidence.

## Claude prompt
“Prove authority and cleanup under delayed requests, delayed confirmations, respawn and late observation. Preserve current timing rules. Report server legality and each client's visible result separately, and do not claim multiplayer coverage from a solo fixture.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/studio/network-simulator); checked 2026-10-24. Creator-docs path history 2e6729a6d5c857340398679bfcf595ce7d5c609f, 2026-09-10; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/studio/testing-modes); checked 2026-10-24. Creator-docs path history 784c5e217446c65958d5d84f5c5f1d127951a8d7, 2026-10-13; live page checked 2026-10-24.
- [Roblox/testez pinned README](https://github.com/Roblox/testez/blob/26a5247631279154c74425b94583c189b8447d0f/README.md); revision `26a5247631279154c74425b94583c189b8447d0f`, 2023-01-30T18:06:41Z; archived: true; repository-reported license: **Apache-2.0**. Default-branch activity is not a release-compatibility test.

This is a proposed workflow; no tools were installed, commands executed against the game, CI configured or content published.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Network Simulator - asymmetric latency and recovery](../Candidates/05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md) · [TestEZ - legacy framework with an archived upstream](../Candidates/14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) · [Official Studio MCP - verify the actual session](../Candidates/01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) · [Read-only to reviewed change - a small engineering evidence loop](W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)

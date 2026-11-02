---
title: "Network Simulator - asymmetric latency and recovery"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Network Simulator - asymmetric latency and recovery

**Type:** Built-in Studio test tool; documented beta. **Disposition:** Conditional on installed availability; do not enable settings in research.

## Source-backed capability
The current Network Simulator documentation describes separate inbound/outbound latency, jitter and loss, staged settings that require Apply, and a beta dependency. Ideal Fiber is not zero added delay. Its controls affect Studio playtests, and published-player connections are unchanged. The testing guide also distinguishes client/server simulations and scripted test services.

## Original SMASH fit assessment
This is a way to reveal ability-state failures that a fast local connection hides. A player can receive a local startup animation before authoritative acceptance arrives; that must not make a rejected attack deal damage. Loss of cosmetic updates must not leave a permanent aura, and delayed cleanup must not extend approved control denial.

The proposed matrix is directional. First delay only outgoing input, then only incoming confirmation, then introduce uneven timing. This separates a slow request from a slow visual correction. Write the actual six applied values and units; a preset label alone is insufficient. Reproduce a failure several times because a lossy network does not guarantee identical packet histories.

## Exact proposed pilot
Use two clients in an authorized test copy. Record input, request identity, server decision, client acknowledgment and cleanup for one M1 sequence and one ability. Run baseline, delayed outbound, delayed inbound and recovery-to-baseline cases. Add a late observer and a mid-ability disconnect. Confirm that repeated inputs cannot spend or deal damage twice and that all clients return to a legal state.

## Failure and acceptance
Fail on permanent movement denial, duplicate damage, stale cooldown UI or cleanup that depends on one unreliable message arriving. Also fail a test receipt that records staged values without evidence they were applied. Accept only when the server outcome is legal and the local feedback remains understandable under the stated conditions. This pilot does not authorize enabling place-wide Server Authority or changing approved combat timing. Device/network simulation also cannot replace a real low-end device capture.

## Claude task prompt
“Diagnose one boundary under directional delay. Preserve current combat rules and report both authoritative outcomes and what each player actually sees.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/studio/network-simulator); checked 2026-10-24. Creator-docs path history 2e6729a6d5c857340398679bfcf595ce7d5c609f, 2026-09-10; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/studio/testing-modes); checked 2026-10-24. Creator-docs path history 784c5e217446c65958d5d84f5c5f1d127951a8d7, 2026-10-13; live page checked 2026-10-24.

Built into Studio/client, not a separate plugin purchase. Studio/account eligibility and installed-version availability still apply.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Official Studio MCP - verify the actual session](01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) · [MicroProfiler - frame spikes before optimization](02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [TestEZ - legacy framework with an archived upstream](14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) · [Multiplayer ability evidence - late messages and legal cleanup](../Workflows/W04%20Multiplayer%20ability%20evidence%20-%20late%20messages%20and%20legal%20cleanup.md) · [Research index](../INDEX.md)

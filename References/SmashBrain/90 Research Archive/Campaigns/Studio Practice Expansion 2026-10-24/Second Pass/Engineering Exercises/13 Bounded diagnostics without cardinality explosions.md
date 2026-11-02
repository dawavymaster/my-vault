---
title: "Bounded diagnostics without cardinality explosions"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "diagnostics"]
status: research-study
implementation_tested: false
---

# Bounded diagnostics without cardinality explosions

## Production failure

An engineer adds a log entry for every ability update to investigate one desynchronization. The logger allocates strings, serializes whole state tables, and labels every event with a unique action identifier. The game slows down, the telemetry service receives an unbounded number of distinct series, and the original rare issue becomes harder to distinguish from the logging load.

This exercise designs a diagnostic system that preserves a useful causal window while controlling memory, CPU, network traffic, and label cardinality. The objective is not maximum logging. It is enough correctly scoped evidence to answer a specific production question without substantially changing the game under observation.

## Source evidence

[Roblox's network profiling documentation](https://create.roblox.com/docs/performance-optimization/microprofiler/network) distinguishes the richer, more costly High capture from Low capture and describes packet categories and asset requests. It also states that network data appears in frame dumps rather than the real-time overlay. The bounded event ledger and sampling strategy below are original engineering guidance.

## Original SMASH adaptation

Separate aggregate metrics from individual diagnostic events. An aggregate label should come from a bounded set such as move family, phase, result class, or release version. An action identifier belongs inside a sampled event or trace, not in the name of a permanent metric series. Player names and arbitrary text should not become unbounded labels.

Use a fixed-capacity ring buffer for recent local causal events. Store compact structured values, such as sequence number, action identity, phase, reason code, and selected state digest. When a targeted invariant fails, preserve the relevant preceding window and a bounded following window. Define what happens if several failures occur before upload or export; never let the queue grow indefinitely.

Sampling should preserve rare failures and a small comparison set of successful actions. A log containing only failures cannot answer whether the alleged signature is also normal. Conversely, recording every success at full detail makes rare evidence expensive to find. Choose a deterministic sample rule when reproducibility matters and record its version with the result.

## Concrete exercise

Generate a local synthetic stream with ten thousand successful action phases and a handful of deliberately invalid transitions. Include a burst of duplicate failures and a period where the diagnostic sink is unavailable. The expected buffer size remains bounded, failure evidence remains interpretable, and dropped records are counted honestly.

Measure the number of distinct aggregate label combinations. It should stay within the declared design even when every synthetic action uses a new identity. A metric key such as `ability.failure.<actionId>` should fail the exercise. A fixed metric with a bounded reason label and an action identifier in an event payload is a different structure with different costs.

Test whether the ring captures the event immediately before the failure. An implementation that records only after detecting the problem may miss the resource reservation or stale callback that caused it. Include a marker for gaps and dropped records so a reviewer cannot mistake a truncated sequence for proof that nothing happened earlier.

## Correlating multiplayer evidence

Give client and server records a shared action or request identity but preserve their separate clocks and roles. Do not subtract their timestamps as though they were already synchronized. Record receive order and known clock relationship where available. For a specific discrepancy, compare the accepted action revision, generation, query receipt, and outcome rather than dumping entire scene trees.

Network traces answer different questions from gameplay ledgers. A packet category can expose traffic pressure without explaining why the ability state became invalid. An action ledger can show a rejected transition without proving packet loss. Keep the evidence connected through a reproducible scenario and time window, while stating what each tool actually observed.

Avoid sensitive content that is unnecessary to the diagnosis. A stable pseudonymous fixture identifier or ephemeral session identifier is usually enough for isolated tests. Diagnostic exports should omit secrets, access tokens, and raw player-entered text unless an explicitly authorized investigation requires them.

## Acceptance and failure signatures

A pass reports peak buffer size, event loss count, distinct label count, export size, and measured instrumentation overhead under the synthetic workload. It also demonstrates a successful action adjacent to the failure. An empty error log is not a pass if the sink was disabled or every event was dropped.

Signs of a bad diagnostic design include increasing memory during sink failure, frame spikes aligned with serialization, unreadably broad logs, and a different reproduction rate only when verbose tracing is active. These findings require adjusting the observation method before blaming the underlying gameplay code.

## Claude task prompt

“State the exact failure question, then design the smallest bounded event window that can answer it. Separate metric labels from trace identities, preserve a success control, simulate sink failure and duplicate bursts, and measure the observer cost. Do not claim a clean run when evidence was dropped or the relevant trace was never collected.”

Related: [Profiling experiments](15%20Profiling%20experiments%20with%20observer%20effects.md) · [Late-join state](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).

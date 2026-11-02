---
title: "Diagnostic traces with honest coverage"
date: 2026-10-25
tags: [smashbrain, research, engineering, diagnostics, profiling, evidence]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Diagnostic traces with honest coverage

## Production question and evidence

A log shows no duplicate hits. Does that mean no duplicates happened, or that the collector missed the relevant interval? Roblox's MicroProfiler saves a selected frame window rather than an entire session, and supports labeled script regions. UnreliableRemoteEvent explicitly trades reliable ordering and delivery for transient communication. Sources: [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) and [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent), official documentation reviewed 2026-10-25. These facts motivate a coverage contract; they do not make every existing log trustworthy.

## Original SMASH adaptation

Every diagnostic artifact should state what it can and cannot observe. Record the candidate revision or supplied hash, capture source, session identity, device/context, clock domain, interval and known losses. A filename containing “after” is not sufficient provenance. A hash identifies bytes; it does not prove that those bytes were the code running during capture unless the collection path establishes that relationship.

Use an authority sequence for a single authoritative ledger. Collection order can differ from event order when records are buffered, so sort by the declared sequence rather than file position. Detect gaps and duplicates before interpreting durations or lifecycle results. A partial capture can contain useful evidence, but absence of a violation in it must not become a clean bill of health. The offline utility in this folder makes that distinction explicit.

Do not subtract timestamps from unrelated client and server clocks as if they share an epoch. For a latency investigation, either establish a synchronization method with its uncertainty or use causal identifiers and local durations. A negative “network delay” often indicates an invalid comparison, not faster-than-light networking. Even within one authority clock, a restart needs a new clock identity.

## Concrete collection design

For one ability investigation, capture a bounded set of transition events: admission decision, relevant control boundaries, applied damage identity and terminal cleanup. Keep high-frequency pose samples in a separate opt-in stream with its own sampling and loss disclosure. This avoids making every normal attack generate a huge diagnostic payload. Event selection must follow the hypothesis: a pose twitch requires different evidence from a duplicate resource spend.

Use stable profiler labels for broad phases and store activation identity in a bounded side record. Creating a unique label for every activation can increase diagnostic cardinality and make comparison harder. When the capture fills, state whether it drops old records, drops new records or stops. Record the loss count and invalidate any claim that requires the missing region. A silent ring-buffer wrap is a false-pass risk.

Compare the collector disabled and enabled in a later isolated profiling exercise. Instrumentation can change scheduling or allocation enough to hide the bug being investigated. The goal is not zero observability cost; it is a known, bounded cost appropriate to the question. Keep evidence collection out of production hot paths unless it has an explicit budget and operational purpose.

## Interpretation and acceptance

A useful report distinguishes an observed contract violation, insufficient coverage, malformed evidence and consistency within the declared checks. Those categories should not collapse into a single green/red badge. A trace containing an unknown activation could mean the action violated admission order or the capture began too late; the coverage record determines which interpretation is justified.

Acceptance requires reproducible artifact identity, explicit clock/coverage, bounded collection, and a documented link between each conclusion and the observed events. Preserve raw capture files when permitted; a summary should not be the only surviving evidence. Record any filtering or normalization applied before analysis. Do not call a hand-built synthetic fixture a replay of live combat.

The current batch implements only an offline ledger checker. It does not collect game data, inspect the live place, benchmark a device or certify the game's security. Its strongest value is preventing an AI assistant from presenting incomplete or malformed evidence as proof of correctness.

## Claude task prompt

“Before interpreting this trace, state its source, candidate identity, clock domain, coverage and loss behavior. Identify which hypothesis each event can test. Separate contract violations from insufficient evidence. Keep instrumentation bounded and measure its effect in a controlled task; never infer live quality or security from a synthetic fixture.”

Related: [EP12 Auditing a synthetic authority ledger](EP12%20Auditing%20a%20synthetic%20authority%20ledger.md), [EP06 Frame pacing across hitstop and effects](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [Batch index](INDEX.md)

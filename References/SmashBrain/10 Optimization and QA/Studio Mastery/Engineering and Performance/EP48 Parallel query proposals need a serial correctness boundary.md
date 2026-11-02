---
title: "EP48 Parallel query proposals need a serial correctness boundary"
date: 2026-10-25
tags: [smashbrain, engineering, parallel-luau, session006]
review_state: primary-source-synthesis-not-engine-tested
---

# EP48 Parallel query proposals need a serial correctness boundary

## Primary-source boundary

Roblox's Parallel Luau guide separates actor isolation, parallel scheduling and serial mutation. Scripts under one Actor still execute sequentially relative to each other; merely placing a script beneath an Actor does not make it parallel. API thread-safety tags govern permitted access. Actor messaging is asynchronous, and long parallel computations can still delay other work. The guide's raycast example rechecks state before a serial side effect. [Official Parallel Luau guide](https://create.roblox.com/docs/scripting/multithreading).

## Original SMASH decision

A busy combat server performs independent spatial validations for several attacks. Profiling identifies a large validation stage, but the damage application and shared state updates are relatively small. Parallelizing the independent calculations may be worth a pilot. Splitting every ability function across Actors before measuring the bottleneck is not justified: it creates communication and lifecycle work even where no expensive independent computation exists.

Define a query proposal with its activation identity, generation, input snapshot identifier and target candidates. Parallel work can calculate a bounded proposal. A serial owner then decides whether it is still applicable and commits the authoritative result. Completion of a worker means that a computation finished; it does not mean the attacker is still alive, the same character is present or the target remains eligible under the current action contract.

This distinction matters when two proposals race. Both workers may observe a target that can be hit once. If each applies damage as soon as it synchronizes, the second can repeat the consequence unless the serial commit checks the shared hit identity. Do not use the timing of worker completion as a substitute for the ability's intended ordering policy. If two legal hits should combine, say so explicitly; if only one may commit, make that identity the serial invariant.

## Snapshot choices and stale work

An immutable input snapshot simplifies reasoning but costs preparation and transfer. Reading live state can avoid copying while mixing observations from different moments. Neither choice is automatically correct for lag-sensitive combat. Identify which values are intentionally sampled together, which may be read later, and what the serial commit must revalidate. A generation field is useful only if all relevant consumers compare it against current authoritative ownership.

A SharedTable can provide shared access, but a collection of individually safe writes is not automatically one coherent multi-field transaction. If position, phase and activation identifier must correspond to one sample, use an explicit versioned publication protocol or immutable record strategy. This is original engineering guidance; the study does not claim the engine offers a transaction spanning arbitrary table members.

Bound the queue of proposals. Superseded work should be rejected by identity rather than quietly applied after a newer request. Critical gameplay requests need a deadline or a defined fallback. Cosmetic work can often be dropped when its phase has passed. Reusing EP43's admission policy and EP47's age accounting is more coherent than adding an unrelated unbounded actor queue.

## Falsifiable performance pilot

Capture the serial baseline's input preparation, query calculation, candidate filtering, commit and presentation stages. Then compare a candidate that moves only the independent calculation stage. Retain the same scene, attack mix, player count, eligibility rules and accepted outcomes. Record queue delay, worker duration distribution, serial commit duration, total useful response time and rejected stale work.

The slowest worker and the serial boundary can dominate a batch. A collection of quick workers does not eliminate one long unyielding task. Likewise, reducing an individual worker's time may not improve total response if snapshot creation or synchronized mutation dominates. Do not sum overlapping worker times and call the result elapsed latency. Do not claim a core-count speedup from an ideal arithmetic example.

No Actor was created or executed in this research. Thread-safety availability in the actual target build, scheduling behavior, data transfer cost and frame-time effects remain unmeasured. The current source describes possibilities and constraints; it does not authorize changing the live architecture or the approved locomotion controllers.

The fetched class files provide a concrete initial audit list. These are observed documentation tags, not a successful installed-build test:

| Member | Source thread-safety tag | Proposed pilot boundary |
|---|---|---|
| WorldRoot.Spherecast | Safe | Candidate calculation, after validating parameters and filter ownership. |
| WorldRoot.GetPartBoundsInRadius | Safe | Candidate collection; retain the completeness checks from EP45. |
| BasePart.ApplyImpulse | Unsafe | Keep the proposed physical consequence outside the parallel region. |
| BasePart.ApplyImpulseAtPosition | Unsafe | Keep the physical consequence and current-ownership decision serial. |

The tags belong to individual members. They do not make every operation on the class safe, and they do not remove the gameplay commit checks. [WorldRoot source reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot), [BasePart source reference](https://create.roblox.com/docs/reference/engine/classes/BasePart).

## Acceptance and regression cases

The candidate must match authoritative baseline outcomes for the supported fixture set and meet a meaningful timing target in the actual environment. Include simultaneous proposals for one target, attacker respawn during calculation, target deletion, a phase expiry, a deliberately slow job and a full queue. Include a valid late result that should still be accepted so an overbroad stale-work rule does not hide legitimate gameplay.

Inspect every API used in the parallel region. Keep module loading and forbidden operations out of that region according to current documented restrictions. Do not copy the documentation's illustrative raycast sample as a complete secure combat implementation; its purpose is to explain execution phases, and the game's own validation, rate limits and authority checks are still necessary.

## Claude task prompt

Use a profiler capture to identify one expensive independent stage. Propose a minimal Actor pilot with explicit input ownership, immutable or versioned snapshot policy, bounded queue, serial commit invariant and stale-result rejection. Provide the same outcome fixtures for the existing and proposed paths. Report wall-clock useful response, overlapping work and synchronization cost separately. Reject the parallel rewrite if it changes approved hit behavior or adds complexity without a measured benefit.

Related: [EP43 Cost admission before expensive combat work](EP43%20Cost%20admission%20before%20expensive%20combat%20work.md), [EP45 Spatial candidate limits without invisible missed targets](EP45%20Spatial%20candidate%20limits%20without%20invisible%20missed%20targets.md), [EP47 Bounded catch-up with explicit time debt and replay effects](EP47%20Bounded%20catch-up%20with%20explicit%20time%20debt%20and%20replay%20effects.md), [INDEX](INDEX.md)

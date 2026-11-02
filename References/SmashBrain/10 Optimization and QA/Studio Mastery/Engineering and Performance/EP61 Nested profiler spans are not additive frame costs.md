---
title: "EP61 Nested profiler spans are not additive frame costs"
date: 2026-10-25
tags: [smashbrain, engineering, profiling, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP61 Nested profiler spans are not additive frame costs
## Narrow primary evidence

The MicroProfiler guide explains that labels below a parent represent work within that parent and that multiple threads can perform work concurrently. Custom labels delimit script regions with debug.profilebegin and debug.profileend; profileend closes the most recent label. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [debug library](https://create.roblox.com/docs/reference/engine/libraries/debug).

## Original misleading report

Claude exports a list of profiler labels, sums their durations and announces that the frame costs thirty milliseconds. The list includes an outer combat update, its query child, the query's sorting child and work on a parallel thread. The sum counts some time several times and mixes elapsed duration with aggregate thread work. The apparent bottleneck can be an accounting artifact.

Preserve hierarchy, thread, start/end times, unit and capture identity before calculating totals. A flat table of label names and durations is insufficient to reconstruct nesting or concurrency reliably. If the format omits those relationships, state that limitation rather than inventing parent links from similar names.

## Actual synthetic accounting witness

The executed fixture contains a main-thread parent from zero to ten milliseconds, a child from two to six and a grandchild from three to four. Summing inclusive durations yields fifteen. Exclusive attribution yields six for the parent, three for the child and one for the grandchild, conserving the ten milliseconds of observed main-thread work.

A worker interval from one to eight adds seven milliseconds of aggregate thread work while overlapping the main-thread interval. Aggregate thread busy time becomes seventeen, but the union of observed intervals remains ten. Neither number automatically equals displayed frame time. The fixture does not include presentation waits, unobserved gaps, other work or a real GPU capture.

A second test uses two disjoint intervals spanning zero to two and eight to ten. Their union is four, not the ten-millisecond distance between first start and last end. This matters when an incomplete trace is mistaken for a complete frame. Missing coverage must remain visible.

## Reject incompatible input instead of inventing precision

The small report function requires explicit parent identity, same-thread ancestry, finite nonnegative intervals and containment. It rejects missing parents, parent cycles, cross-thread parentage and overlapping same-thread intervals without a declared ancestor relationship. These are restrictions of its synthetic complete-span schema, not a universal validator for every profiler's asynchronous trace format.

It is not a MicroProfiler dump parser. A real import adapter must preserve the actual dump's semantics, including asynchronous events and clock domains. Do not feed arbitrary trace rows into the helper merely because their fields can be renamed start and end.

## Professional-tool comparison without API substitution

Epic's Timing Insights documentation separately investigates one slow frame and aggregates many frames. It distinguishes inclusive from exclusive duration and exposes callers, callees and invocation counts. This corroborates the accounting questions above, but its UEFN interface and capture format are not Roblox APIs. [Epic Timing Insights](https://dev.epicgames.com/documentation/fortnite/timing-insights-in-fortnite).

For an original comparison exercise, contrast one eight-millisecond invocation with eight one-millisecond invocations over an equivalent observed interval. Equal aggregate work does not imply the same optimization. The former invites examination of one expensive operation; the latter may reward eliminating redundant calls at the caller. Verify the semantic need for each invocation before reducing frequency. In a combat sequence, removing repeated projection updates can change tracking quality even when the total cost looks attractive.

Keep the selected time range and frame population attached to every aggregate. Comparing a quiet range against a contact-heavy range is not evidence that a candidate improved. This extension adds a professional interpretation reference; no Epic application or real profiler capture was operated.

## Instrument useful boundaries

Choose labels around a small number of meaningful phases: validation, candidate gathering, presentation preparation or camera composition. Keep label cardinality bounded. An operation ID belongs in a separate trace field where supported, not in thousands of unique label names that make comparison impossible.

Review early returns and error paths so a region cannot accidentally leave the intended label pairing unclear. Avoid interpreting elapsed time across an unexamined yield as CPU execution time. Measure instrumentation overhead with an appropriate controlled capture if the added work is material.

## From attribution to a decision

Find the critical path and the operation that must finish before the frame can proceed. A long worker task may matter because the main thread waits for it, or may overlap harmlessly. A short task repeated many times can dominate total work. The report needs both invocation counts and timing relationships.

After a candidate change, compare equivalent captures and preserve visual acceptance. Fewer measured milliseconds do not justify losing the opponent's telegraph, simplifying an important pose or changing approved locomotion. No real frame timings or optimization improvements were collected in this session.

## Claude task prompt

Audit a proposed performance total for double counting. Separate inclusive labels, exclusive work, per-thread busy time, observed wall-time coverage and actual frame duration. Include a nested-span and parallel-thread counterexample. Refuse unsupported conclusions from missing hierarchy or incomplete coverage. Only then propose a bounded real capture to identify the critical path.

Related: [EP58 Render-step dependencies need explicit order and bounded work](EP58%20Render-step%20dependencies%20need%20explicit%20order%20and%20bounded%20work.md), [EP21 Frame statistics that cannot hide the contact hitch](EP21%20Frame%20statistics%20that%20cannot%20hide%20the%20contact%20hitch.md), [EP48 Parallel query proposals need a serial correctness boundary](EP48%20Parallel%20query%20proposals%20need%20a%20serial%20correctness%20boundary.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)

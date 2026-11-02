---
title: "EP62 Clock domains must be explicit in cinematic diagnostics"
date: 2026-10-25
tags: [smashbrain, engineering, timing, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP62 Clock domains must be explicit in cinematic diagnostics
## Primary clock distinctions

Roblox's os.clock returns elapsed time from an arbitrary baseline and is suitable for durations on the same computer. Workspace.GetServerTimeNow gives a smoothed client estimate of server Unix time for synchronization; its documentation recommends os.clock for higher-precision benchmarking and warns that client timing is not secure reward authority. [os.clock](https://create.roblox.com/docs/reference/engine/libraries/os#clock), [Server-time estimate](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow).

## Original failure case

A client records an animation marker using os.clock. The server records an accepted ability using a Unix timestamp. A report subtracts them and concludes that the animation is years late, then clamps the result to zero and declares synchronization fixed. A less obvious variant subtracts arbitrary-baseline clocks from two machines and produces a plausible but meaningless delay.

Every timestamp needs a domain, unit, origin or epoch, and sampling location. Every duration needs compatible endpoints. Preserve whether the value is local monotonic time, estimated server time, media position, simulation phase or wall-clock date. A common numeric type does not make these values interchangeable.

## Choose the clock for the question

For a local operation's elapsed duration, subtract two samples from the same suitable local monotonic clock. For a shared scheduled presentation, use the project's established server-time mapping and tolerate its uncertainty. For animation pose evaluation, use the clip's declared timebase and playback mapping. For audio position, use the relevant player's media position and speed contract.

A cinematic can legitimately use several clocks. The mistake is silently treating one as all of them. A paused cutscene may stop media progression while wall time continues. A retimed clip changes its relationship to elapsed seconds. A delayed callback executes after a scheduling boundary, not necessarily at the exact requested timestamp.

The task library documents delay as resumption on a Heartbeat after the minimum requested duration; it suggests comparing actual local clock samples to determine elapsed time. That is a scheduling contract, not a sample-accurate media clock. [task library](https://create.roblox.com/docs/reference/engine/libraries/task).

## Mapping and uncertainty

When the architecture requires mapping a local event into a shared timeline, store the mapping evidence and its validity interval. A stale offset estimate should not be used indefinitely through a long session without evaluating drift and correction policy. Do not infer a one-way network delay from a round-trip measurement without the assumptions required to separate the directions.

Keep synchronization correction separate from artistic timing. Abruptly moving the camera to compensate for a small estimated drift may look worse than a bounded smooth correction, while delaying a critical combat cue can harm fairness. The policy depends on whether the event is gameplay authority, opponent information or optional cinematic presentation.

The current work did not perform network clock measurements or capture actual drift. Any proposed tolerance is therefore a test parameter to validate, not a measured platform guarantee or an approved game setting.

## Trace fields that make errors diagnosable

Use activation identity, event identity, actor generation, local sample time, declared clock domain, mapped shared time when available, clip position, playback state and the decision taken. Keep raw values alongside derived offsets so a later audit can detect a unit or origin mistake.

Record uncertainty or unavailable data explicitly. A missing shared timestamp must not become zero, and a failed clock sample must not silently borrow the previous activation's value. Compare event order where absolute timing is unavailable, but do not turn order alone into a latency measurement.

## Acceptance and Claude task prompt

Given a cutscene timing report, classify every timestamp by domain and unit. Reject cross-domain subtraction without a documented mapping. Rehearse pause, resume, speed changes, delayed callbacks, stale synchronization and a missing sample. Distinguish measured local duration from estimated cross-client alignment and authoritative server decisions. Preserve the clip's directed rhythm while defining a falsifiable capture for any proposed synchronization correction.

Related: [EP61 Nested profiler spans are not additive frame costs](EP61%20Nested%20profiler%20spans%20are%20not%20additive%20frame%20costs.md), [EP27 Animation phase timing when playback speed changes](EP27%20Animation%20phase%20timing%20when%20playback%20speed%20changes.md), [EP63 Seek and resume need explicit cue replay policies](EP63%20Seek%20and%20resume%20need%20explicit%20cue%20replay%20policies.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)

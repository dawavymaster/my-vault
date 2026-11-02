---
title: "EP43 Cost admission before expensive combat work"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP43 Cost admission before expensive combat work

## Narrow primary evidence

Roblox's security guidance requires server validation of client context, types, structure and values. It explicitly treats NaN and infinity as invalid inputs for sensitive numeric operations. Its rate-limiting section presents a token bucket, explains burst capacity and refill, and calls for cleanup when players leave. Rate limiting complements validation; it does not establish permission. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

## Original production problem

A server remote receives an aiming request that may trigger a spatial query, target filtering and cosmetic fan-out. An average request looks inexpensive, but a burst from several players can overlap with other combat work. A limit measured only in messages treats a tiny cosmetic update and a large multi-target query as equal. Conversely, an overaggressive shared bucket may suppress the legitimate player's critical defensive request because their optional aura used the budget first.

Separate three concerns: structural rejection, gameplay permission and workload admission. A short fixed-shape message can pass structural checks while asking for an illegal ability. A legal request can still arrive faster than the server's allowed action rate. An admitted request can still fail range or line-of-sight validation. Each decision needs a distinct reason code. Do not report every rejection as cheating, and do not rely on client-provided cost.

Use a server-owned cost class selected from a bounded action identifier. A multi-target operation might consume more abstract units than a simple state query, but those weights are hypotheses until profiling identifies their actual cost distribution. Bound arrays and strings before traversing them. Reject unknown keys or unexpected nesting where the schema allows that. An application-level limiter cannot undo the transport parsing that already happened; it can prevent further expensive work.

## The executed bounded example

The offline bucket has capacity six and refills two abstract units per second. Two cost-three requests at time zero are accepted. A cost-one request immediately afterward is denied. At half a second, a cost-two request is still denied; at one second, that request can proceed. Denials do not create negative tokens or grant unbounded catch-up credit. A cost larger than total capacity remains impossible even after a long quiet period.

The tests reject a regressed clock and nonpositive or nonfinite costs before modifying budget state. Two independent players have separate buckets, so spending one player's capacity does not accidentally consume the other's. This last check proves isolation in the model, not fairness in a real scheduler. The witness does not implement player lookup, authorization, distributed rate limits, engine remotes or actual CPU measurements.

## Admission and fairness are different decisions

Per-player budgets stop one caller from taking unlimited work, but many legal callers can still saturate the server. A global ceiling can protect the process while unfairly favoring whichever callback arrives first. For a production pilot, distinguish gameplay-critical validation from optional presentation fan-out. Reserve a bounded service share for essential requests or defer optional work under an explicit policy. Do not silently delay a parry until its useful window has passed.

Queueing requires an age limit and cancellation ownership. If the action is no longer legal when its turn arrives, discard it rather than executing an obsolete attack. Return only the feedback needed for a legitimate user to understand the result; avoid flooding every rejected packet with a large response. Keep aggregate reject counts by reason and bounded per-activation traces for diagnosis. This is operational guidance, not permission to add a new queue to the live game during research.

## Profiling and acceptance plan

First measure the current validation stages with representative action mix, player counts and repeated bursts. Attribute work to parsing, schema checks, spatial queries, state updates and presentation dispatch. Report callback duration and total work separately from rendered frame pacing. Choose candidate weights from that evidence, then compare the same workload and gameplay outcomes. A lower admitted-request count alone is not success.

Acceptance requires unchanged legal action timing inside the supported operating envelope, predictable overload behavior, no cross-player budget leakage, bounded retained records, and clear rejection reasons. Keep current M1 recovery and scoped control exceptions intact. The limiter must not become an accidental balance patch that slows approved combinations or changes BZ1 movement.

## Claude task prompt

Map one current server action from remote entry through expensive work. Identify the earliest cheap rejection, the authority checks and the work that can be optional. Draft a server-owned cost policy and a repeatable burst fixture. Test a valid action after a spam burst, many legitimate players, a player leaving, NaN, clock regression and expired queued work. Record fairness and gameplay consequences. Describe costs as abstract estimates until a real profiler capture supports the weights.

Related: [EP42 Lossy cosmetic streams without stale visual resurrection](EP42%20Lossy%20cosmetic%20streams%20without%20stale%20visual%20resurrection.md), [EP45 Spatial candidate limits without invisible missed targets](EP45%20Spatial%20candidate%20limits%20without%20invisible%20missed%20targets.md), [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)

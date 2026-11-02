---
title: "EP40 Cooperative bake budgets and failure cleanup"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP40 Cooperative bake budgets and failure cleanup

## Source budget versus observed execution

The pinned companion’s [bake step](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) checks a nominal 0.012-second elapsed threshold during work. It also restores the prior playhead in a finally block. These are cooperative checks, not a preemptive scheduler or a guarantee that every invocation completes within twelve milliseconds.

The isolated Blender process reports its monotonic clock as GetTickCount64 with 0.015625-second resolution. Its performance counter uses QueryPerformanceCounter with reported resolution 1e-7 seconds. The second witness measures elapsed step time with the performance counter while leaving the upstream scheduling clock unchanged. This separates the measurement instrument from the clock that drives the producer’s own threshold checks.

For the small off-grid case, measured steps were approximately 0.01487 and 0.0006474 seconds. These are observations from a tiny synthetic scene on this host, not a benchmark of installed Eclipse, a frame-rate guarantee or evidence of production speedup. The first witness’s coarse measurements included zero-duration entries; the retained revision explains why they must not be interpreted as zero work.

## Original engineering interpretation

A cooperative loop can yield only when it reaches a check. One expensive dependency evaluation can exceed the intended budget before control returns. Work performed after the last check can also extend the invocation. The inspected function prepares curve records after sampling/refinement; that final stage deserves separate measurement in a real slow-take investigation. This session did not reproduce a large-take freeze or establish its cost.

Choose an observable response goal before tuning the loop. For an editor, the artist may need cancellation, playhead restoration and visible progress while a take is prepared. A smaller time slice is not automatically better if it causes excessive overhead, and a larger slice is not acceptable merely because average throughput improves. Measure responsiveness and completed work separately.

Instrument phases with an adequately resolved monotonic timer. Report the timer implementation and resolution, stage boundaries and scene identity. If a timer cannot distinguish the budget interval, do not publish fine-grained conclusions from it. The counter’s nominal resolution still is not proof of measurement accuracy or freedom from operating-system scheduling noise.

## Actual cleanup controls

The witness also exercised two lifecycle failures. A queued job whose session identity was superseded was discarded without creating a take or moving the playhead. An injected sampling exception propagated, cleared the pending job and restored the playhead. All four associated assertions passed. The injection occurs only inside the disposable harness; no installed source was patched.

These checks matter because optimization work often introduces partial state. A failed bake can leave an artist at the wrong frame, leave a stale result marked ready, or allow an older job to overwrite a newer request. Passing one successful bake does not exercise those cases. A completion message must distinguish a finished valid take from cancellation or failure.

## Production experiment and acceptance

When investigating a slow authoring operation, hold scene content and source revision fixed. Measure initial discovery, sampling, refinement, curve preparation and serialization separately. Use a small control, a representative take and one bounded stress case. Preserve important motion features so a faster candidate cannot pass simply by dropping difficult content.

Record maximum step duration and distribution as well as total completion time. Verify cancellation and exception cleanup after any scheduling change. Confirm that progress reflects completed work rather than merely queued items. Source limits on frame count or track products are admission guards; they do not prove bounded memory or CPU cost for every scene dependency.

The current findings support a targeted investigation, not an automatic rewrite. Changing the scheduler, timer or producer limits requires a separate reviewed candidate and comparable evidence. No tool was installed or modified in the user’s active environment.

## Claude task prompt

Treat a declared bake time slice as a hypothesis to measure. Use an independent high-resolution monotonic timer, record its properties, and separate the producer’s work phases. Preserve motion fidelity while comparing responsiveness and throughput. Exercise superseded requests and injected failures, verifying playhead restoration and absence of stale completion. Do not turn a tiny synthetic timing result into a production performance claim.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP21 Frame statistics that cannot hide the contact hitch](EP21%20Frame%20statistics%20that%20cannot%20hide%20the%20contact%20hitch.md), [EP17 Effect completion is not successful completion](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [EP39 Cache signatures need dependency-specific negative controls](EP39%20Cache%20signatures%20need%20dependency-specific%20negative%20controls.md), [Batch index](INDEX.md).

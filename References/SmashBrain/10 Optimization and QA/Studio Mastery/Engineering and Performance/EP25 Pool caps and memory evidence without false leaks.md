---
title: "Pool caps and memory evidence without false leaks"
date: 2026-10-25
tags: [smashbrain, engineering, vfx-pooling, memory, saturation]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Pool caps and memory evidence without false leaks

## Evidence and distinction

The earlier pooling study addresses an old expiry callback destroying a new lease. This study addresses bounded capacity and honest memory interpretation. Roblox Stats reports category memory only when MemoryTrackingEnabled is true; otherwise category queries return zero with a warning. Its total-memory method uses operating-system information and can differ from summed categories. Source: [Stats](https://create.roblox.com/docs/reference/engine/classes/Stats), focused API descriptions read 2026-10-25. Zero category data must not be reported as zero memory use when tracking is unavailable.

## Original capacity contract

A pool is retained capacity, not free resources. State the maximum active leases, idle retained objects, pending preparations and delayed tails. Distinguish a steady-state reserve from an unbounded collection that only grows. If the game reaches a new concurrency peak, retained memory may rise legitimately; the next question is whether it stabilizes within a deliberate cap and whether that reserve remains useful.

Choose a saturation policy before the pool is exhausted. Possible policies include dropping an optional decorative emission, using a cheaper complete representation, or allowing a bounded temporary allocation. Reusing an active gameplay telegraph for another actor is usually a severe presentation error. Whatever policy is chosen must respect the effect-role contract instead of selecting whichever object happens to be easiest to reclaim.

For a hypothetical pool of twelve decorative aftermath emitters, a thirteenth request can be tested as saturation. Twelve is an illustrative fixture size, not a recommended production budget. Record the exact selection and retirement policy. If the oldest tail is shortened, verify that it is truly optional aftermath and that its cleanup cannot remove a shared beam, texture owner or another activation's cue.

## Measure a controlled cycle

Use cold start, warm repetition, peak concurrency, quiet recovery and a second repetition under comparable conditions. Record active and idle counts alongside memory. A plateau in retained objects with stable performance is different from growth every cycle. A stable total with increasing callbacks is also suspicious: memory summaries alone may miss an accumulating update cost until much later.

DeveloperMemoryTag distinguishes categories such as GraphicsParticles and LuaHeap. Source: [DeveloperMemoryTag](https://create.roblox.com/docs/reference/engine/enums/DeveloperMemoryTag), relevant descriptions read 2026-10-25. These labels help organize investigation; they do not identify the owner of an individual allocation. Do not subtract two whole-process readings and announce an exact per-emitter memory cost without controlling other activity and understanding the collector.

Retain raw measurement availability. Mark disabled category tracking as unavailable, not a numerical zero. Keep total-memory and category-memory curves separate because they need not sum identically. Record whether the capture came from Studio, client or server, along with device and workload. A combined Studio process is not an interchangeable low-end client baseline.

## Artistic consequences of pooling

Reset state explicitly on each acquired lease: relevant properties, attachments, timeline position, visibility, references and ownership. This does not mean blindly overwriting every property every frame. Reinitialization at a clear boundary and redundant per-frame writes have different performance consequences. Compare the actual cost and appearance rather than assuming pooling is always faster.

Test the visual tail after saturation. A performance optimization that abruptly clips every aftermath can make impacts feel thin even when the contact frame is intact. Preserve the core direction and decay shape; if a cheaper tail is necessary, author it as a coherent variant. Pool policy should be a production decision visible to the VFX author, not an invisible emergency behavior in a generic utility.

## Acceptance and prompt

Acceptance requires bounded retention, explicit saturation behavior, no cross-activation theft, stable repeat-cycle cost and preserved critical cues. Growth without a plateau is a reason to investigate, not automatic proof of a leak; a plateau beyond the device budget is still unacceptable. No pool or memory capture was executed in Studio during this session.

“Declare active, idle and pending capacity plus the saturation policy. Capture repeated workload and quiet recovery with availability-aware memory data. Preserve essential cues and authored tails. Do not call unavailable counters zero, or describe every retained allocation as a leak.”

Related: [Lease expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [Effect information tiers](EP23%20Effect%20tiers%20must%20preserve%20opponent%20information.md), [Late content](EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md), [Index](INDEX.md)

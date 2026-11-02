---
title: "Late assets must not replay missed impacts"
date: 2026-10-25
tags: [smashbrain, engineering, vfx, readiness, asynchronous]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Late assets must not replay missed impacts

## Evidence and narrower failure

The loading study covers first-playable readiness. This study concerns an already-playing match: a texture finishes loading after the strike, and the full impact burst appears during recovery. ContentProvider exposes per-content fetch status and a status-change signal. Its request queue can change as new assets are requested, so queue length is not a fixed completion denominator. Source: [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider), selected API body read 2026-10-25. Status information alone does not determine the correct choreography response.

## Original phase-aware readiness contract

Associate preparation with a particular activation, phase and useful time window. A successful download means data became available; it does not mean the original reveal is still appropriate. When a completion arrives, inspect current ownership and the authored phase. A cancelled activation should not resurrect. A contact burst whose useful window has passed should not be replayed merely because its texture is finally ready.

Different layers need different late policies. A one-frame contact accent may be omitted or replaced with a previously prepared equivalent cue. A sustained beam may join at its current phase rather than restarting its charge. A persistent aftermath can begin with the correct remaining lifetime if that is visually coherent. These are candidate policies requiring art and gameplay review, not a universal instruction to drop late effects.

Keep authority timing separate. Waiting for a decorative texture must not delay damage validation, extend recovery or hold a player in a cinematic beyond the approved control window. Conversely, skipping the only warning cue can damage fairness. If an essential telegraph is unavailable, the move needs a deliberately designed presentation fallback or readiness gate at the appropriate earlier stage, not an improvised late flash.

## Preparation scope

Prepare the small set of likely next-use assets when evidence justifies it. Warming every effect for every character can increase memory and join work without guaranteeing that the next move is correct. Record what belongs to selected character readiness, encounter readiness and one activation's temporary setup. The current concurrent loading repair is outside this research lane; do not replace its implementation from these conceptual notes.

Cache keys should identify the actual asset and relevant variant, while activation ownership remains separate. Several activations may benefit from the same prepared texture without sharing the same cancellation state. Cancelling one move should not invalidate another move's needed shared content. At the same time, a shared asset becoming ready must not dispatch every obsolete waiting activation.

## Concrete adversarial schedule

In a future disposable fixture, delay a decorative layer until just before contact, just after contact and after cancellation. Verify the chosen policy for each point. Then issue a second activation using the same content while the first is stopping. Ensure that a shared readiness completion reaches only the still-valid consumer and that each consumer evaluates its own phase.

Add a failed fetch, a timeout and a successful repeated activation. A timeout should be logged as timeout, not successful playback. A later success should not drain a queue of missed bursts into the scene. Compare the first use and warm repeat visually as well as through timing, because a smoother second use can otherwise conceal a broken first impression.

One illustrative schedule makes the distinction explicit: A starts at time 0 and contacts at 0.3; B starts at 0.5 and contacts at 0.8; shared content becomes ready at 0.6. A's contact window has passed, while B is still preparing. The shared completion should not replay A or immediately emit B's future impact. It can update B's readiness, leaving B's phase controller to trigger the appropriate cue at the intended time. These are synthetic design times, not changes to any live move.

## Acceptance and prompt

Acceptance requires useful cues at the intended phase, no stale activation revival, no delayed authority change and bounded retained preparation state. The fallback must preserve the effect's spatial role and character identity; a generic full-screen flash is not an automatic substitute for a directional nonmesh impact.

This session did not load assets, alter preload lists or run delayed-fetch tests in Studio. Its completed contribution is a phase-aware decision model grounded in the actual status API. The offline presentation checker can describe frame intervals but cannot certify asset residency or readiness.

“Give each essential and decorative layer an explicit readiness deadline and late policy. On completion, recheck activation ownership and current phase. Never replay an obsolete impact, advance choreography merely because a fetch ended, or extend gameplay control while waiting for cosmetic content.”

Related: [First-playable scope](EP10%20First%20playable%20readiness%20beyond%20preload%20completion.md), [Outcome-aware completion](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [Information-preserving tiers](EP23%20Effect%20tiers%20must%20preserve%20opponent%20information.md), [Index](INDEX.md)

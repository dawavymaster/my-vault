---
title: "Effect completion is not successful completion"
date: 2026-10-25
tags: [smashbrain, engineering, asynchronous, vfx, cancellation]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Effect completion is not successful completion

## Evidence and question

A cancelled camera tween reaches its completion callback and starts the next cinematic beat. Roblox documents that TweenBase.Completed fires both after normal playback and after Cancel, with a PlaybackState argument; Pause does not fire it. Forge's public effects service separately aggregates emission promises and exposes cancellation in the pinned public implementation. Sources: [TweenBase.Completed](https://create.roblox.com/docs/reference/engine/classes/TweenBase#Completed), [Forge effects service](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/services/effects.luau), reviewed 2026-10-25. The actual local Forge return contract remains a separate inspection requirement.

## Original lifecycle model

Define success, cancellation, failure and quiescence separately. Success means the intended authored phase completed. Cancellation means the owning action no longer wants that phase. Failure means a prerequisite or operation did not satisfy its contract. Quiescence means the owned work can no longer mutate scene or presentation state. A callback indicating that an asynchronous operation ended does not automatically establish all four meanings.

The dangerous coupling is to advance choreography whenever a promise settles or a tween's completion signal fires. If the player dies during anticipation, an unconditional continuation may emit the impact, move the camera or release a lock belonging to another action. The continuation must inspect the operation outcome and the current owner generation before advancing. Cleanup may still run for a cancelled action, but cleanup must not be confused with the next successful beat.

Use a phase ledger: requested, preparing, active, stopping, quiescent. The ledger belongs to one activation. Each phase owns its callbacks, attachments, camera layer and temporary state. A transition to stopping prevents new work, while quiescence records that existing owned work has ended or been detached safely. This is a proposed architecture, not a claim that Forge provides those exact states or that current SMASH scripts use them.

## Concrete race exercise

Consider an effect whose texture preparation is asynchronous and whose visible burst begins only after preparation. The actor is interrupted before preparation completes. A correct late completion may release its temporary resources, but must not start the burst. Now add a camera tween that is cancelled at the same moment. Its Completed callback must not trigger a follow-up strike merely because the callback ran.

Add a third case: the effect tail should finish naturally after the gameplay action ends. In that case, quiescence can be later than gameplay recovery, provided the tail has no remaining authority over controls or camera. A cosmetic tail must not extend the approved control-denial window. Conversely, destroying its shared parent immediately could erase another action's effect; ownership should identify the exact resources being retired.

A bounded timeout can prevent a cleanup wait from lasting forever, but its meaning must be explicit. Timing out is not successful playback. Record which work was abandoned and which local fallback removed remaining presentation. Do not call a global runtime shutdown to guarantee one action's cleanup. The public and local Forge capability mismatch described in EP16 must be resolved before choosing a concrete cancellation call.

## Acceptance and useful diagnostics

Capture phase transitions with activation identity, outcome and owner generation. Keep the diagnostic record bounded. Test interruption before preparation, during active emission, during camera movement and during the tail in a future authorized isolated destination. Repeat with two overlapping actors to detect cleanup that affects unrelated work.

Failure signatures include an impact after death, the next shot starting after cancellation, a camera restored twice, a tail retaining movement control, and a timeout reported as a successful finish. Acceptance requires no new work after stopping, outcome-aware continuation, exactly owned cleanup, and a documented quiescence boundary. The result must preserve authored timing and current combat exceptions rather than simplify every move into immediate destruction.

This session did not run those engine cases. The completed evidence is source reading and a written decision contract. The separate offline authority checker can inspect a narrow lifecycle ledger; it does not simulate TweenService, Promise behavior or Forge's internal cleanup.

## Claude task prompt

“Classify each asynchronous callback as success continuation, cancellation handling or cleanup. Inspect PlaybackState and current ownership before advancing a cinematic. Define when an interrupted effect becomes quiescent, and test late preparation plus cancelled camera motion without affecting another actor or extending gameplay control.”

Related: [Forge capability mismatch](EP16%20Forge%20export%20identity%20and%20runtime%20capabilities.md), [Pooled expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [Authority epochs](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [Index](INDEX.md)

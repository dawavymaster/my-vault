---
title: "EP63 Seek and resume need explicit cue replay policies"
date: 2026-10-25
tags: [smashbrain, engineering, audio, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP63 Seek and resume need explicit cue replay policies
## Narrow API anchor

For legacy Sound, TimePosition is local, changes with PlaybackSpeed and can be assigned before or during playback. Pause preserves position, Resume continues from it and Stop resets it. Loaded is an event that may already have fired, so readiness must also inspect IsLoaded. Ended does not fire for a manually stopped or looping sound. [Sound reference](https://create.roblox.com/docs/reference/engine/classes/Sound).

These facts apply to the cited legacy Sound API. They are not blanket claims about every newer audio graph object or every installed cutscene plugin.

## Original synchronization problem

A director seeks forward through a cinematic. Its event loop notices that several cue times lie between the old and new positions and plays every skipped impact, footstep and dialogue line at once. A different implementation suppresses all cues after any seek, so a resumed section remains silent. Both may pass a simple uninterrupted playback test.

Define cue policy by semantic role. A transient impact sound usually belongs to a narrow contact moment and should not be replayed long after that moment was skipped. A persistent ambience or charge loop may need to be reconstructed at the current phase. Dialogue may need a deliberate resume, restart or omission policy based on the actual player and direction. These are original design choices requiring review, not inferred engine defaults.

## Separate traversal from reconstruction

Normal forward playback crosses a timeline interval and can dispatch eligible one-shot cues once per activation. Seeking is a state transition that reconstructs the intended state at the destination. Reusing the same interval-crossing routine for both operations creates the skipped-cue burst.

Give each one-shot cue a stable identity within the activation. A small backward correction should not create another identical hit sound unless the directed policy explicitly allows replay. Starting a new take or preview pass can reset cue state under a new playback generation. Global forever-played flags are equally wrong because they suppress later legitimate activations.

For loops, compute whether the destination lies in the loop's active region and which owned playback instance should represent it. Do not accumulate another loop instance on every seek. The loop's teardown belongs to the activation even when normal Ended will never occur.

## Readiness and late arrival

If a sound is not ready at its intended contact, decide whether to omit it, use an approved fallback or begin an ongoing layer at a meaningful position. Waiting for readiness and then replaying an old impact can make a precise animation feel disconnected. A loading event should not automatically advance the cinematic or revive a cancelled sequence.

Inspect readiness before waiting for an event that may already have happened, and keep the waiting lifetime bounded by the current activation. Recheck validity before publication. A shared loaded asset may remain useful for future activations even when the original requester has ended.

## Pause is not completion

Pause, stop, natural completion, seek and cancellation should have distinct trace reasons. A paused sequence retains enough owned state to resume coherently. A stopped sequence may need to release loops and invalidate queued one-shots. A cancellation must not trigger the next successful beat just because a sound ceased playing.

Likewise, audio position is not automatically the authority for every visual event. If a soundtrack is the master clock for a trailer, document that choice and its drift/seek behavior. If the server controls an ability's gameplay phase, optional audio must follow the accepted phase rather than redefining it.

## Engineering acceptance and limits

Create a cue ledger with type, active interval, one-shot identity, seek policy, readiness policy and cleanup owner. Review uninterrupted playback, pause/resume before contact, forward seek over contact, backward correction, restart, late readiness and cancellation while a loop is active. Confirm that no skipped one-shot burst occurs and no duplicated loop survives.

This session did not play or hear audio, operate Eclipse, inspect a live cue dispatcher or test a media API. The new offline lifecycle witness supports ownership reasoning only; it does not establish audible synchronization. Audio direction and mixing remain separate review tasks.

## Claude task prompt

For one existing cutscene, classify every audio/VFX cue as a transient crossing event or reconstructible state. Specify forward/backward seek, pause, resume, restart and cancellation behavior. Preserve intended contact timing and avoid late impact replay. Produce a bounded destination test plan with visual and audible evidence, and label any untested implementation clearly.

Related: [EP62 Clock domains must be explicit in cinematic diagnostics](EP62%20Clock%20domains%20must%20be%20explicit%20in%20cinematic%20diagnostics.md), [EP59 Deferred callbacks can survive visual destruction](EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md), [EP60 Cleanup must continue after one disposer fails](EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)

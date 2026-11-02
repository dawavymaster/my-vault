---
title: "07 Effect pooling with generation-safe lifetimes"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 07 Effect pooling with generation-safe lifetimes

## Reuse changes the failure model

Destroying a one-shot effect and returning it to a pool are different lifecycle operations. With destruction, a late callback may encounter an absent object. With pooling, the same reference may now belong to an entirely different attack. A delayed fade from the old attack can make a new beam disappear; an old cleanup can return an active emitter to the free list. This is why pooling needs ownership and generation checks, not merely a table of reusable instances.

For SMASH's non-mesh production, the pooled object may include attachments, emitters, trails, beams, lights and diagnostic metadata. Each component has state that can survive reuse. A trail may retain a visible history, a beam may still reference the previous destination, and an emitter may retain the previous color or time scale. Define what checkout resets and what release clears before measuring whether pooling is worthwhile.

## Evidence boundary

The task-library announcement explains that delayed work resumes through the scheduler after elapsed time and that actual delay can vary. The current task API documents cancellation facilities, while Instance and signal APIs define engine object and connection lifetimes. These facts support guarding delayed work, but no source guarantees that cancelling one thread reverses mutations already applied by another. The proposed GenerationScope is a small original guard around cleanup callbacks, not a replacement for engine scheduling.

## The original ownership contract

Each checked-out pool slot has a monotonically increasing generation and one session owner. Every deferred callback captures both slot identity and generation. Before mutation it confirms that the generation is still current. Release first invalidates the generation, then disconnects handlers, clears active effects, restores template values and returns the slot to the free list. Returning it before invalidation creates a window in which old work can touch a new owner.

GenerationScope in this pack invalidates before running cleanup callbacks and invokes them in reverse registration order. A cleanup failure is collected while other callbacks continue. Non-primitive error values receive a type-only description, so an error object's custom formatter cannot throw or yield during cleanup. The declared cleanup argument is a function; engine adapters register closures that disconnect their own connection or clear their own effect. Those closures must not yield or recursively replace the scope. Registering a stale token returns false; the caller still owns the unregistered resource and must dispose of it immediately.

## Reset is a checklist, not a vague helper

For a beam, reset both attachment references, widths, color, transparency, curve values, texture settings and enabled state as required by the template. For an emitter, reset the explicitly customized fields and distinguish disabling future emission from clearing particles already alive. For a trail, release must prevent history from appearing across unrelated positions. For a light, restore authored range and brightness rather than leaving a previous high-intensity contact flash.

Do not use reflection to overwrite every property on every checkout. That can be costly and can erase intentionally shared configuration. Instead maintain a template-specific reset contract, version it and test each mutable field. A new artistic parameter added to the effect must update that contract. The code reviewer and artist should be able to identify whether a parameter is immutable template data, per-activation state or a live quality override.

## Capacity and degradation

Choose a maximum pool capacity from representative simultaneous demand and memory measurements. If no slot is available, select a documented fallback. An optional dust mote can be dropped; a required beam origin might use a smaller complete effect. Never silently steal the oldest active slot if that would remove the only visual warning for a valid attack. Quality policy should preserve source, direction and contact before secondary decoration.

Pools can be separated by effect family or compatibility class. Reusing an ice burst object as a missile wake may require so many resets that the abstraction becomes fragile. Prefer a few clear families with measured reuse patterns. Keep large textures and rare cinematic objects out of an always-resident pool unless measured first-use benefits justify their memory cost. A pool's free objects still consume resources.

## Failure-oriented fixture

Trigger effect A, release it early, reuse the same slot as B, then advance past A's delayed callbacks. B should retain its state. Inject a cleanup error and verify that all other registered releases occur. Saturate capacity, cancel the owning cinematic, remove a destination attachment and respawn the character. Observe live and free counts, generation IDs and rendered output. A table count alone cannot detect a beam still attached to the wrong wrist.

The offline GenerationScope tests pass for reverse cleanup, stale rejection, primitive error reporting, and an error object whose custom formatter would itself throw. That formatter is never invoked. They do not test ParticleEmitter clearing, Trail history, Roblox signal disconnection or actual memory stability. Those engine acceptance checks remain required. Preserve a visual capture of repeated checkout and release because a brief residual flash can be missed by final object counts. Do not call a pool production-ready until both state and appearance return to the intended baseline.

## Sources evaluated

- [Task scheduling announcement](https://devforum.roblox.com/t/task-library-now-available/1387845/1/)
- [Task API](https://create.roblox.com/docs/reference/engine/libraries/task)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [ParticleEmitter](../Official%20Roblox%20Reference/Documents/reference/engine/classes/ParticleEmitter.md) · [Trail](../Official%20Roblox%20Reference/Documents/reference/engine/classes/Trail.md) · [Beam](../Official%20Roblox%20Reference/Documents/reference/engine/classes/Beam.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Secure ability requests and a measurable rejection budget](01%20Secure%20ability%20requests%20and%20a%20measurable%20rejection%20budget.md) · [Streaming readiness for distant cinematic stages](03%20Streaming%20readiness%20for%20distant%20cinematic%20stages.md) · [Profiling an effect burst without hiding its worst frame](04%20Profiling%20an%20effect%20burst%20without%20hiding%20its%20worst%20frame.md) · [Camera leases and recovery when cinematics overlap](06%20Camera%20leases%20and%20recovery%20when%20cinematics%20overlap.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [INDEX](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/INDEX.md) · [INDEX](../../Development%20Studies/Luau%20architecture/INDEX.md)

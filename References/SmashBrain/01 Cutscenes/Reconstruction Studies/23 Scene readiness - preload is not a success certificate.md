---
title: Scene readiness - preload is not a success certificate
date: 2026-10-26
tags: [cutscenes, scripting, streaming, optimization, evaluation]
evidence: source-reading-and-sampled-frames
implementation_tested: false
---

# Scene readiness - preload is not a success certificate

## Verified API distinctions

Roblox documents that `ContentProvider:PreloadAsync()` can encounter failed assets without the method itself throwing an error; the callback reports final fetch status for each request. The documentation also warns against treating `RequestQueueSize` as a stable progress measure, recommends loading essential assets rather than everything, and states that `SurfaceAppearance` and `MaterialVariant` are not supported by this method's texture-preloading route. Downloaded invisible textures are not guaranteed permanent memory residency. A successful protected call therefore does not certify that every visual dependency is ready. [ContentProvider documentation](https://create.roblox.com/docs/reference/engine/classes/ContentProvider).

Instance streaming applies to descendants of Workspace, not to ReplicatedStorage or ReplicatedFirst. Stream-out is not identical to destruction, and local property changes can be lost after an instance streams out and back in. Persistent models are intended for exceptional cases, not wholesale avoidance of streaming; the documentation also describes per-player persistence. These facts require scene readiness to consider both assets and world instances. [Instance streaming documentation](https://create.roblox.com/docs/workspace/streaming).

The remaining workflow is an original design proposal. No game code was changed and none of the following tests were run in Studio during this session.

## Define readiness for a specific shot

Create a small dependency manifest for the next shot rather than a vague global loaded flag. Separate essential actor instances, animation availability, primary props, visible environment, essential audio and optional decoration. Define what happens if each category is missing. A missing decorative spark may permit a reduced presentation. A missing receiver or support platform may invalidate the entire shot. The fallback should follow the dramatic function and gameplay state, not merely the number of failed files.

Record request completion separately from success. A loading indicator may show how many declared dependencies have reached a terminal outcome, while a separate readiness decision checks which essential dependencies succeeded. Do not label every completed request as a successfully loaded asset. Keep pending, failed, unavailable and not-required states distinguishable. This makes debugging more useful than a single percentage that reaches one hundred while the protagonist is invisible.

Associate readiness with a scene generation or ownership token. If the scene is canceled while asynchronous work continues, a late completion must not restart it or replace the camera. Expiry means the current scene will no longer use that result; it does not require pretending the underlying engine request was canceled. Disconnect listeners and release scene-owned resources on every exit path. Reuse the existing cleanup research instead of creating a second incompatible owner system.

## Streaming and map boundaries

Current owner policy keeps Metropolis available and loads other maps only when needed, then unloads them. Do not mark the entire world persistent to fix one camera shot. Plan which scene subset must exist for the relevant participants. Recheck required instances when the scene begins and when a transition moves to a new location. Asset-fetch status and world-instance presence solve different problems.

A distant camera view should not silently assume that the player's current surroundings contain every intended backdrop. Decide whether the scene uses an available location, an isolated presentation set, or a bounded request for needed content. Inspect current APIs and the actual game's architecture before choosing an implementation. A generic instruction to wait for loading is not enough to establish residency, replication or a safe release policy.

## Proposed failure exercise

Use an isolated test place or fixture, never the live game for exploratory changes. Test a missing actor, invalid optional effect, unavailable essential sound, late fetch completion after cancellation, and a world object leaving the client's available set. For each case record the visible result, ownership state, remaining instances and control restoration. A test passes only if the user-facing outcome is deliberate and the scene cannot resurrect itself afterward.

Also test a low-memory device or representative constrained configuration. A successful preload on the developer's machine does not establish the same behavior elsewhere. Measure readiness latency separately from playback frame time. If a fallback reduces quality, state that tradeoff instead of calling it a same-quality optimization. Do not report a hypothetical device result as a measured performance gain.

## Claude handoff

Before authoring an elaborate scene, retrieve the current rules and this note. List essential shot dependencies and their fallback decisions. Define who owns the camera, actors, effects, audio and UI changes. Preserve the current shop-button visibility requirements; avoid blanket HUD hiding copied from older notes. Keep gameplay-authoritative combat timing independent of asset-loading delays.

The review packet should include dependency outcomes, cancellation cases, actual device results and the exact scene revision. A compact packet is more useful than repeatedly loading every API page into the prompt. The vault supplies context and evaluation rules; it does not change the model's weights or certify the implementation automatically.

[Official source receipts](../Records/official016.json) · [Runtime ownership](../../02%20R6%20Animation/Runtime%20ownership%20before%20animation%20polish.md) · [Current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [RAG retrieval guide](../../14%20Studio%20Production/Studio%20Playbook/SmashBrain%20RAG.md).

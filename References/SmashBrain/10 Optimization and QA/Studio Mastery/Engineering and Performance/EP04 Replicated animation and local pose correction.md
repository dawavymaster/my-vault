---
title: "Replicated animation and local pose correction"
date: 2026-10-25
tags: [smashbrain, research, engineering, animation, replication]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Replicated animation and local pose correction

## Production question and evidence

The attacker sees a strong haymaker while a bystander sees a stiff or missing arm motion. Roblox's Animator rules distinguish player-character and nonplayer replication; the Animator must originate on the server for replication. `LoadAnimation` creates a new track. `Motor6D.Transform` is not replicated, so a local procedural correction is not automatically a shared pose. Sources: [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator) and [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D), with their official creator-docs YAML descriptions reviewed on 2026-10-25. These facts do not establish what the current SMASH scripts do.

## Original SMASH adaptation

Document three views of the same action: the controlling player's presentation, the server's accepted action state, and another client's presentation. A local fix can improve only the first. If the authoring workflow evaluates only the attacker's camera, it can approve a move whose shared silhouette never improved. The production target is coherent action identity across views, with viewpoint-specific embellishment where intended.

Separate the base animation, procedural body correction, camera movement and nonmesh effects. For each layer, specify who creates it, how it becomes available, who starts it, and what evidence confirms it on another client. Do not stream raw joint transforms simply because a local procedural layer is missing remotely. That would introduce a new networking system with bandwidth, interpolation, authority and cancellation obligations. Prefer a deliberate authored representation and compact accepted-action state where the existing architecture supports it.

Repeated `LoadAnimation` calls deserve particular attention in a replayable combat action. A move may appear normal for the first activation, then become expensive or blend unpredictably after many activations if it repeatedly creates tracks or leaves fading tracks alive. Distinguish loading a reusable track from playing it, and define cache ownership by character generation. Reusing a track from an old Animator after respawn is a different failure from creating too many tracks on the current one.

## Concrete investigation

For one attack, build a lifecycle table: Animator creation, asset availability, track loading, playback start, marker handling, interruption and disposal. Record character generation and the track owner. On two clients in a later authorized test, capture the same activation from attacker and bystander with an event identifier visible in the diagnostic record. Compare anticipation, contact, recoil and return-to-idle. Wall-clock timestamps from separate machines must not be subtracted as if synchronized.

Suppose the attacking client applies a final wrist rotation that makes the fist contact visually convincing. The bystander does not see it. The decision is whether that wrist orientation belongs in the authored animation, in a shared deterministic procedural layer driven by accepted state, or only in a camera-specific illusion. For a visible R6 strike, the core silhouette generally needs a shared representation. That is a design judgment to validate, not an API guarantee.

Another case is a stop-and-restart transition that leaves the previous track fading while the next move begins. The AnimationTrack documentation describes fade behavior and cautions about immediate stop configurations. The original lesson is to inspect actual track weights and ownership before setting every fade to zero. A sharper transition is not automatically a better one; it can produce frozen or snapping joints and destroy follow-through. Source: [AnimationTrack.Stop](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stop), accessed 2026-10-25.

## Failure signatures and acceptance

Failures include a move visible only to its owner, a second activation with doubled motion, a track cache surviving into another character, and a convincing local pose that remote players never receive. Acceptance requires documented lifecycle ownership, stable track counts over a bounded repeated-use test, coherent bystander motion, and clean interruption/respawn behavior. A passing replication check does not certify the animation's artistic quality.

Maintain approved locomotion and flying tracks. Any attack overlay must relinquish the joints it borrowed and avoid broad priority changes that suppress unrelated movement. Keep the current hero body and control exceptions intact. This study changes no runtime scripts; all multiplayer capture remains future work.

## Claude task prompt

“Explain which parts of this attack are authored tracks, local procedural correction, camera and effects. Verify Animator origin and per-generation track lifetime from current code. Compare attacker and bystander evidence. Fix the smallest replication or lifecycle defect without replacing approved movement, and do not claim remote fidelity from a single-client preview.”

Related: [EP03 R6 twitch from competing pose writers](EP03%20R6%20twitch%20from%20competing%20pose%20writers.md), [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [EP11 Diagnostic traces with honest coverage](EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [Batch index](INDEX.md)

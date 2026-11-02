---
title: "A contact-looking image is not a verified runtime hit"
date: 2026-10-16
tags: [vfx, directional, contact, offline-experiment]
status: offline-tested-runtime-untested
---

# A contact-looking image is not a verified runtime hit

The gray panel in this experiment is a diagnostic drawing at a known pixel coordinate. The tip is programmed to reach that coordinate at a chosen time. This is useful for studying the appearance of contact, but nothing in the experiment discovers a surface, queries a game world or validates an attack. Treating the resulting image as evidence of collision would confuse an authored relationship with a runtime observation. The distinction remains important even when the contact star appears exactly where a viewer expects it to appear.

The official [Roblox raycasting guide](https://create.roblox.com/docs/workspace/raycasting) describes a ray query returning an intersection position and surface normal when it finds an eligible object. It also notes that streamed-out geometry can affect client queries. These source-backed capabilities suggest what a separate implementation would need to investigate; they do not prove that a raycast alone is the correct hit method for a wide slash or an arena moveset. The present script has no raycast, collision shape, authority decision or opponent. Its contactX field is only an image-space boundary.

A later authorized prototype should define the information passed into the visual: event identity, contact point, orientation, intended phase time and a cleanup owner. It should also specify what happens when contact is absent, a target disappears or the action is canceled. Those are proposed integration requirements, not generated working code. The artwork should not invent a successful hit because its baked animation expects a wall at one location. If the gameplay result changes, the visual needs a deliberate response rather than continuing an impressive but misleading impact sequence.

Representation creates another boundary. The current [particle guide](https://create.roblox.com/docs/effects/particle-emitters) describes camera-facing and velocity-related orientation modes and distinguishes normal from additive blending through LightEmission. A fixed two-dimensional contact picture cannot establish correct attachment across arbitrary cameras or reproduce the exact preview under those choices. The experiment's panel is not exported, and its pixels have no automatic mapping to a moving world surface. A future test must explicitly connect the texture's local contact point to the intended transform and inspect alternate views for sliding or apparent separation.

The same restraint applies to timing. Matching analytic state at common twenty-four and sixty sample timestamps shows that this evaluator uses absolute time consistently. It does not test network delivery, client clocks, animation markers, skipped updates or runtime frame selection. Fresh-process pixel equality likewise establishes repeatable offline authoring on this machine, not multiplayer synchronization. The final three blank atlas samples show an image ending; they do not show that an emitter, attachment or connection was destroyed. Keep these evidence categories separate in the implementation brief.

For SMASH Universe, the entire experiment remains cosmetic research. It does not authorize a second damage event, anchoring, forced movement, stun, knockdown or input denial, and the existing G-only rule and approved locomotion/UI remain intact. The useful deliverable is an inspectable directional design, a controlled cue mismatch and a set of concrete future checks. No live game, Forge tool, asset upload or Roblox playback was exercised, and no runtime or final-quality certification follows from the offline checks.

Evidence: [Manifest and boundaries](Artifacts/evidence-manifest.json) · [Editable offline experiment](Artifacts/directional_lab.py) · [Executed checks](Artifacts/validation.json)

Related: [An authored contact plane gives the streak a destination](An%20authored%20contact%20plane%20gives%20the%20streak%20a%20destination.md) · [Aftermath uses a separate clock from the main streak](Aftermath%20uses%20a%20separate%20clock%20from%20the%20main%20streak.md) · [Existing production context](../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20motion%20studies/Fate%20-%20distinguishing%20near%20overlap%20from%20confirmed%20projectile%20contact.md)

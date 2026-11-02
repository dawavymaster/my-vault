---
title: "07 Claude reconstruction production brief"
tags: [prompting, claude, cutscenes, reconstruction]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# 07 Claude reconstruction production brief

## Reusable task brief

Use the current SmashBrain owner rules and retrieve a compact packet for this scene before authoring. Read the local reference study and inspect its actual footage. Identify the source version and exact interval. Do not claim to have watched the whole video if you only sampled frames. Do not treat a reference's gameplay behavior as authority to override the current SMASH combat, locomotion, UI or R6 rules.

Deliver a reconstruction of the chosen scene's staging, motion and effect logic. Start by writing a concise shot ledger: dramatic purpose, approximate source-time range, actor positions, camera relation, support/contact, prop ownership, dominant VFX layer, sound cue and transition. Mark observed, measured, estimated and tested information separately. For uncertain cut boundaries, retain the interval between known samples until you inspect consecutive frames.

Use rigid R6. Explain how each of the12animation principles changes this specific performance. Exaggerate the primary action and silhouette deliberately. Do not add random wobble, uniform sine motion, unsupported foot movement, invented knees or elbows, or a generic camera orbit. Preserve a coherent force direction from preparation through contact and recovery. Each receiver reaction must have a visible cause and an intentional support change.

Author in Eclipse using the actual installed tool's documented controls and a verified source/export contract. Inspect a small current export before writing integration code. Keep camera, actor, prop and effect ownership explicit. Use Forge for effect authoring, with separate actor-bound, world-space, trajectory and contact layers. Prefer the approved nonmesh approach for energy; physical props remain separate from cosmetic effects. Do not infer the original effect implementation from its appearance.

Produce the first candidate as a simple body-and-camera blockout. Compare source and candidate at matched semantic landmarks and aspect ratio. Record the three largest visible errors and fix them in order of their impact on the scene. Add effects only once the body action reads. Then add the smallest set of layers that reproduces the observed hierarchy, timing and spatial relationships. Preserve readable contact and recovery instead of hiding them with brightness.

Review the full candidate at normal speed and inspect the critical intervals more closely. Provide an effects-off take, isolated effect layers, an integrated take, and a support/prop diagnostic where needed. If the destination runtime is unavailable, stop the claim at the preview actually inspected and list what remains unverified. Never label an animation perfect solely because the source file exported successfully or a still image looks similar.

For retiming or adapting the scene, preserve shared semantic events across animation, camera, VFX and audio. State which intervals were lengthened, shortened or kept fixed and why. Recheck the gameplay contract separately; cinematic timing is not a damage-authority mechanism. Respect current owner-approved control-denial exceptions and retain a reliable camera/gameplay return on completion, skip, interruption, death or replacement.

Finish with a short evidence receipt: source and candidate paths, relevant timestamps, tool/version if known, what was actually reviewed, concrete fixes made, remaining defects and the next highest-value check. Keep the packet focused enough that another agent can reproduce the decision without loading the entire vault.

## Required output structure

The production response should contain the scene intent, source evidence ledger, shot/pose plan, implementation files, comparison evidence and remaining limitations. If no implementation was authorized, produce the plan and proposed tests only. If implementation was authorized, a plan alone is incomplete. This research brief itself does not authorize publication or modification of the live game.

Related: [Reconstruction method](01%20Evidence-based%20scene%20reconstruction.md), [RAG guide](../../14%20Studio%20Production/Studio%20Playbook/SmashBrain%20RAG.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

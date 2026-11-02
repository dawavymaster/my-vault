---
title: 40 Hybrid animation pipeline - transfer silhouette without importing anatomy
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 40 Hybrid animation pipeline - transfer silhouette without importing anatomy

## Creator claims and visible evidence

[Buapepo's פרחים COMBO](https://www.youtube.com/watch?v=l-DALqCl5LA) describes a hybrid workflow: animation in Blender 5.1, lighting and VFX in Roblox Studio, smears in Pencil2D and editing in Shotcut. These are statements from the creator's description, preserved in [metadata](../Records/metadata019.json). They have not been reproduced locally. The named versions do not establish that those applications or a compatible bridge are installed, nor do they authorize an installation. This study uses an existing local reference file; no model pack, add-on or executable was acquired.

Twelve overview samples and sixteen closer samples from 30–36 seconds show a long-limbed dark creature interacting with a block-style opponent. In the closer region the creature folds low, turns, extends, rises, aims a physical handgun-like prop and changes relation to the other body. Around 33.2–33.6 a bright muzzle region is visible. Later images place one figure near the floor and another standing above. The overview includes several stage styles and stronger graphic transitions. The source creature's flexible anatomy is visibly incompatible with a literal rigid R6 transfer. Borrowing its silhouettes does not mean copying its joints.

## Assign work to tools by deliverable

Use Eclipse as the project's primary animation and camera authoring route. Use Blender where a verified workflow contributes modeling, reference comparison or a necessary interchange task. Forge owns the intended effects authoring workflow. A hybrid source suggests that tools can have distinct jobs; it does not prove that every extra application improves this project. Write an interchange contract before using one: unit scale, frame rate, origin, facing, rig mapping, key range and which application owns the final edit. Test a short isolated exchange before moving a long cinematic between applications.

The first deliverable is a silhouette board. Trace the broad visual logic in words and simple original shapes: compressed preparation, extended attack line, receiver displacement and settled result. Rebuild those relationships with six rigid segments. The source's long flexible arm may become a torso rotation plus a whole-arm reach, a wider stance or a changed camera distance. If the action depends on anatomy unavailable to the rig, redesign the action. Hiding the missing anatomy with blur preserves neither readability nor the owner's requirement.

For smears, separate the authored body pose from the temporary visual accent. A smear should describe a path already supported by the motion. Do not let it become an extra persistent limb or a substitute for a contact pose. Physical weapon handling needs a visible ownership and grip sequence. Energy accents need their own origin and cleanup plan. The source's edited lighting cannot establish how a simultaneous multiplayer activation will behave.

## Measure the expensive part of the image

Roblox's [performance guidance](https://create.roblox.com/docs/performance-optimization/improve) identifies overlapping partial transparency as a rendering cost and recommends keeping appropriate visual effects on clients rather than replicating unnecessary cosmetic changes. It also distinguishes client rendering from server work. These are platform facts; a universal particle count or safe number of transparency layers does not follow from them.

Propose a small benchmark with the same camera, resolution, graphics setting and device. Compare the clean actor, actor plus core effect, core plus accents, and several simultaneous activations. Record frame-time distribution, memory behavior and what happens during repeated creation and cleanup. Change one expensive layer at a time. A darker background may improve apparent brightness more cheaply than adding another translucent sheet, but measure the actual result before claiming a performance win. A single attractive still cannot validate any of these costs.

## Claude handoff and acceptance

Claude should retrieve this note, [spatial effect grammar](37%20Blox%20Fruits%20cinematics%20-%20spatial%20effect%20grammar%20and%20actor%20hierarchy.md) and the current Eclipse/Blender bridge evidence before implementation. Deliver an original silhouette translation, an interchange checklist and a proposed benchmark table. Identify every source claim, every visually observed detail and every untested proposal separately. Reject flexible limbs on the rigid rig, an unverified export route, tools introduced without a concrete need, and claims of optimization based only on a render. Do not replace approved locomotion or UI to make a reference easier to imitate. The goal is a controlled production process with fewer ambiguous handoffs, not a longer list of applications or an assertion that reading this note makes an AI a complete studio.

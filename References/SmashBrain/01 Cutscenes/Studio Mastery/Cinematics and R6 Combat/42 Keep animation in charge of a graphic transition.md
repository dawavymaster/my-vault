---
title: "Keep animation in charge of a graphic transition"
date: 2026-10-25
tags: [smash-universe, cinematics, nonmesh-vfx, animation-handoff]
---

# Keep animation in charge of a graphic transition

## The production account and its limits

In Ian Failes's interview, DNEG VFX supervisor Archie Donato describes Nimona's transformations as animation-led source-to-target transitions. Effects artists used motion arcs to shape graphic lines around that performance. He also describes reducing motion blur for a sharper battle sequence after testing the directors' request. This session read the interview body; its embedded images and finished sequence were not visually reviewed.

The transfer question is narrower than reproducing the film: can a graphic transition clarify a change already authored in the performance? An effect should have a reason to occupy a particular place and time. A large flash that could be pasted onto any pose is usually weak evidence that animation and VFX were directed together.

## Define what changes before choosing a burst

For an original SMASH power-up or cinematic entrance, record the state before and after the transition. Include root position, facing, attention target, body pose, physical props and visible power state. Keep the approved rigid R6 body intact. The film's shapeshifting premise does not authorize anatomical morphing, new elbow joints or a different female rig in this project.

Choose a meaningful actor decision: a character turns toward a threat, plants a stance, closes a grip or changes from concealment to open confrontation. The effect follows that decision. If the transformation is only a costume or power-state reveal, say so explicitly. Do not ask the animation system to invent a body change that has never been approved.

Draw a before pose, the action that connects the states, and the resulting pose. The middle is the authoring problem. It must answer what the actor does while the audience's attention shifts. A cut or deliberate obscuration may omit part of the motion, but the new state still needs a believable relationship to the previous one.

## Give nonmesh layers distinct jobs

Use one layer to establish direction, another only if needed to cover the intended transition, and a brief final accent to reveal the resulting state. These are functional roles, not a command to create three emitters. Sometimes one well-timed trail and a restrained flash are sufficient; sometimes the body performance works without an added effect.

Ordinary energy stays nonmesh. Particle, beam, trail or flipbook choices should follow the required depth, attachment and timing behavior. A directional mark that must remain spatially attached should not be treated like an arbitrary screen overlay. Physical props keep their separate allowance. The source film's render or Houdini workflow is comparative production evidence, not a Roblox API or a tested Forge export recipe.

In the timing packet, list the body event that starts each layer and the condition that ends it. Avoid relying on an unexplained numeric delay when the action has an explicit authored event. Eclipse remains the primary animation and camera tool, while Forge carries the effects work. The specific installed export contract still needs inspection at implementation time.

## An original comparison exercise

Build a short rough sequence with the approved body and intended camera. Export the actor alone, then add the direction layer, then the complete transition. Preserve the same motion in every version. Ask a reviewer to identify the actor's decision, the direction of change, and the resulting state. If the complete version makes any answer less clear, locate the responsible layer and interval.

Review one additional angle in the authoring scene. This is a diagnostic view, not another required final shot. It can reveal a detached effect origin, a hidden root jump or a prop that no longer meets the hand. Correct the underlying relationship before compensating with more opacity or a longer burst.

Use a sharpness comparison only when the actual rendering/export pipeline exposes a relevant control. Do not assume Roblox offers the same shutter setting as the film renderer. The broader experiment is to compare readable action contours at the same motion and camera, not to claim that removing blur universally improves animation.

## Completion and failure evidence

The director should be able to explain why each layer begins, where it directs attention and what state it reveals. A transition fails if it conceals an unplanned teleport, reveals the final pose before the body reaches it, or leaves energy active after the cinematic has ended. Interruption and return-to-play behavior require explicit cleanup outcomes.

Accept only an actual reviewed export and, when authorized for gameplay, a verified runtime result. This note proposes a production experiment. It records neither a completed effect nor a successful animation. Its value is a concrete handoff that keeps performance, camera and graphic treatment accountable to the same visible change.

## Sources and local evidence

- [Archie Donato interviewed by Ian Failes — Nimona compositing and animation-led effects](https://beforesandafters.com/2023/07/25/why-the-animated-feature-nimona-could-not-have-been-achieved-without-compositing/) — Primary participant interview body read; figures and finished sequence not visually inspected.
- [Session source receipts](Records/session004-sources.json)

Related:

- [Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [Graphic formations along a cinematic route](33%20Direct%20nonmesh%20formations%20along%20a%20cinematic%20route.md)
- [Bounded graphic comedy](40%20Deadpool%20graphic%20comedy%20needs%20an%20explicit%20visibility%20contract.md)
- [Lane index](INDEX.md)

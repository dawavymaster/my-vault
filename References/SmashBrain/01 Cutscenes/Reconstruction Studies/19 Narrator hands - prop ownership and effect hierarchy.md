---
title: Narrator hands - prop ownership and effect hierarchy
date: 2026-10-26
tags: [cutscenes, direction, reference-study, original-production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# Narrator hands - prop ownership and effect hierarchy

## Observed source

[Buapepo's Narrator combo](https://www.youtube.com/watch?v=F4EDjcw488o) uses a red-and-gold theater, a dark-costumed magician and oversized white hands around a smaller receiver. Twelve overview images and sixteen decoded samples from 15.5–18.5 seconds were inspected. At 15.5–16.7 the hands surround and reposition the receiver in front of the magician. By 16.9 they open around an empty central space while the receiver appears lower. From 17.7 the framing shifts to a lower, wider view with stage machinery shapes and the receiver near the floor. The white hands remain high-contrast shapes against the dark theater. Exact contact keys, object constraints and effect components are unknown.

The practical lesson is that a supernatural action still needs object ownership. Someone initiates it, a visible form carries it, a receiver responds, and the form releases. The scale of the hands makes the relationship easy to read. Their bright surfaces are more decisive than a uniform cloud around every participant. This is a visual interpretation from samples, not a claim that the complete motion has been reviewed.

## Adapt identity instead of copying a prop indiscriminately

The source contains explicit hand-shaped forms. A Beam or ParticleEmitter does not automatically become a convincing solid hand. For SMASH, first decide what the character's ability actually is. A telekinetic pull, an electrical tether and a physical construct need different representations. Current tool preferences favor nonmesh energy effects, with the established Green Lantern construct exception. Do not broaden that exception to every character because one reference contains giant hands.

For a nonmesh telekinetic adaptation, replace the hand silhouette with a small number of controlled lines or bands that establish origin, target and direction. Keep the receiver's pose and path responsible for the action. A surrounding aura can confirm influence, but it should not conceal whether the receiver is being lifted, turned or released. If a particular character truly requires a physical prop, document that design choice and its approved scope separately from the energy accent.

Build an ownership table with initiator, attachment origin, target point, affected actor, release event and cleanup owner. A target point attached to the receiver must remain valid if the receiver disappears. A scene interruption should not leave the prop floating, an emitter active or the receiver anchored. Those are requirements for a future implementation; no runtime behavior was tested here.

## Original direction exercise

Create a small stage and two rigid R6 actors. Use a wide shot to establish which character controls the action. Follow with a medium shot where the receiver's silhouette remains outside the initiator's silhouette. Then show the release and a recovery beat. Keep the principal action readable in grayscale before choosing the final palette. If every surface shares the same brightness, color alone may not preserve the relationship on a small display.

Treat the receiver's changing height as a deliberate event. A lift needs a departure from support, a suspended phase and a landing or handoff. Make the receiver react to that change rather than hold a neutral pose along a path. R6 limbs remain rigid; the pose can close or open through root and whole-limb arrangement. Avoid random shaking as a substitute for struggle. A restrained opposing torso angle and a purposeful arm reach can express resistance more clearly than rapid jitter.

Use the source's contrast hierarchy as a question, not a literal recipe: what is the brightest shape, what is moving most, and what must be understood now? The answer may be the receiver rather than the effect. If the viewer sees the aura but cannot identify the actor being moved, reduce coverage, adjust camera separation or postpone a secondary flourish. Do not merely increase transparency everywhere and hope the hierarchy emerges.

## Authoring and review package

In Eclipse, author initiator and receiver on the same semantic timeline. In Forge, organize energy layers by phase and ownership. Do not assume a plugin button, exporter schema or runtime feature that has not been verified in the installed version. The research describes desired behavior; the next implementation must inspect the actual tools before using them.

Review the plain performance, prop-only version and completed composite. Record where the receiver's head and torso are obscured, whether the apparent force direction agrees with the path, and whether release is visible. Test cancellation before the lift, during suspension and after release in an isolated environment. Gameplay-authoritative damage or control changes must remain separate from visual flourish and comply with current project rules.

Claude brief: Explain the reference's ownership chain and propose a character-appropriate representation. Use rigid R6 performance and a clear receiver response. Prefer nonmesh energy where it fits; do not claim a ribbon reproduces a solid hand. Deliver a phase/ownership table, three review passes and explicit untested items. Preserve the distinction between original choreography and the creator's protected scene assets.

[Local source](../Media/Creator%20Showcases%202026-10-26/F4EDjcw488o.mp4) · [Detailed samples](../Study%20Frames/Session016/F4EDjcw488o-detail.jpg) · [Graphic and prop-driven studies](06%20Graphic%20charge%20and%20prop-driven%20fight%20studies.md) · [VFX index](../../03%20VFX/INDEX.md).

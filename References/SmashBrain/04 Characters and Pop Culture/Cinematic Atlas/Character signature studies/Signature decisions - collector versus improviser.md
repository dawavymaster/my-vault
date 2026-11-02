---
title: "Signature decisions - collector versus improviser"
tags: [research, cinematic-atlas, character-candidate, production-brief, validation]
date: 2026-10-16
status: original-production-exercise-grounded-in-bounded-evidence
implementation: false
---

# Signature decisions - collector versus improviser

Related: [Signature index](INDEX.md) · [Larfleeze visual study](Larfleeze%20-%20verified%20cover%20silhouette%20and%20possessive%20performance%20proposal.md) · [Dante motion study](Dante%20-%20weapon%20handling%20and%20personality%20between%20impacts.md)

## A comparison that changes production decisions

Larfleeze and Dante offer two different candidate directions for a fighter arena. The evidence is deliberately uneven: Larfleeze has two inspected publisher covers and previously verified lore, while Dante has sampled official gameplay and cinematic footage. The comparison cannot rank their animation quality because one side lacks motion evidence. It can, however, turn their different relationships with objects into concrete production exercises. Larfleeze's visual emphasis falls on the expressive face, large hands, ring, and surrounding orange shapes. Dante's footage repeatedly makes handling, displaying, and changing tools part of the performance.

The original design thesis is “protect and command” for the collector and “redirect and recombine” for the improviser. These are proposed verbs, not quoted franchise terminology. They are useful because each implies different work. A collector needs attention changes, a readable relationship to owned shapes, and clear command-to-response staging. An improviser needs grip continuity, equip transitions, and a recovery that visibly prepares another tool. Merely assigning orange particles to one and red particles to the other would leave both playing the same generic animation language.

This is also a practical contrast with the campaign's earlier Omni-Man study. A flying powerhouse can communicate threat through the body traversing space and the consequences of direct contact. These two candidates place more meaning in relationships between the body and another shape. The production question becomes who owns the object, where attention goes before release, and what returns to a settled state afterward. This comparison does not revise the Omni-Man dossier or claim new viewing of its sources during this pass.

## First exercise: an object has a reason to exist

Create a neutral offline scene containing a performer, one target marker, and one prop or proxy construct. For Larfleeze, propose a pose that shields the proxy while the head turns toward the target. For Dante, propose a pose that inspects or redirects a tool before preparing it for use. No effects are needed initially. Ask a reviewer to identify the object receiving attention, the hand controlling it, and the likely next direction. If the answers vary, change the pose before adding a larger glow or a faster camera move.

The Larfleeze exercise should preserve asymmetry. One hand protects or claims while the other communicates the next action. His inspected covers provide a broad face-and-hand vocabulary, but the actual sequence is newly invented. The Dante exercise should preserve the tool's physical continuity. A hand that grips a barrel in one shot cannot quietly become the trigger hand in the next without an authored exchange. The reference's edits are not a license to hide those decisions in the prototype. A fixed diagnostic camera should expose every handoff even if the final cinematic chooses a more expressive angle.

This first exercise should end with a usable failure result. If the collector cannot claim the intended visual target, the hand retracts and the construct settles. If the improviser cannot complete the equip, the previous tool remains in a defined state or the actor returns to a neutral ready pose. The point is not to script every possible future system now. It is to make each animation's ownership assumptions visible before another developer interprets a polished render as a complete implementation design.

## Second exercise: ordinary attacks preserve player agency

For a proposed Larfleeze ordinary attack, use one clearly bounded construct that performs a short action and expires. A creature can be expressive without taking the defender's movement. For a proposed Dante ordinary attack, use a committed weapon arc or aimed shot with a recognizable recovery. Neither should pin, stun, knock down, launch a defender into mandatory follow-ups, drag, anchor, or suppress input. Current G-only control restrictions apply to the outcome, regardless of whether a move is named a collection, trick, stagger, air combo, or cinematic flourish.

Counterplay should come from visible commitment. The collector's command reveals where the construct will operate and when the character becomes occupied with it. The improviser's chosen tool reveals range and facing, while the transition into another tool has its own readable preparation. Exact distances and durations need a later combat prototype; this research does not invent balanced numerical values. A reviewer should nevertheless be able to describe a plausible response such as moving outside the committed arc or avoiding the marked lane. If the answer is only “wait until the animation ends,” the ordinary move may be concealing a control problem.

Avoid making every effect communicate everything. The collector's ring cue identifies origin, the construct silhouette identifies the action family, and a ground or contact cue identifies the relevant space. The improviser's weapon identifies reach, the body pose identifies commitment, and a brief contact response identifies resolution. These responsibilities are an original production allocation. They should be evaluated against the normal camera and approved UI rather than by inventing new meters or persistent labels to explain otherwise unreadable animation.

## Third exercise: a G sequence has a complete contract

A candidate G storyboard can allow the dramatic target staging that ordinary moves cannot. Begin by writing the eligibility and failure behavior in plain language. Then define the accepted target's position relative to the actor, the camera's temporary authority, and the cleanup point. The collector might command a small set of distinct authored constructs around a permitted target. The improviser might connect two tools through a continuous problem-solving sequence. These are separate original possibilities, not a request to implement both or to recreate a copyrighted scene shot for shot.

The collector's finale should return attention to the owner rather than leave an anonymous swarm on screen. The improviser's finale should resolve a tool relationship established earlier rather than introducing a new weapon only for the last frame. In both cases, the aftermath needs a legible return of control and visibility. A camera that continues orbiting after the accepted G state ends can effectively interfere with play even if the character's inputs are technically enabled. Treat camera ownership and character-state ownership as separate systems that must both finish cleanly.

Cancellation reveals whether the sequence is robust. Imagine the target disappearing, a participant respawning, the camera lease ending early, or a visual asset failing to load. The correct review question is what each participant can see and do afterward. The collector must not leave an invisible enclosure or delayed construct hit. The improviser must not retain duplicated weapons, stale trails, or an attachment to a target that no longer exists. These are proposed acceptance cases for future work, not claims that bugs have been reproduced or fixed.

## A review package that makes improvement observable

Deliver a small comparison sheet with matching camera distance, pose phase, and background for each candidate. Include neutral silhouette, maximum-effect, and reduced-effect views. For Larfleeze, evaluate crest recognition, face readability, hand separation, and construct ownership. For Dante, evaluate blade or barrel direction, grip contact, coat obstruction, and equip continuity. Give each finding an observable example rather than a score without explanation. “The left hand disappears behind the construct during release” is actionable; “needs more AAA quality” is not.

The master prompt is: “Produce two original candidate performance plans using the collector and improviser verbs. Cite the exact static image or sampled timestamp supporting each borrowed visual principle. Label invented motions and timings. Keep ordinary attacks free of control denial and confine any permitted target staging to G. Preserve approved locomotion and UI. Show ownership, miss, interruption, and cleanup behavior. Finish with the smallest next test that could disprove your preferred design.” This gives future specialists a useful decision process while leaving roster approval, live implementation, and actual performance measurement outside this research pass.

## Sources and production connections

- [DC's Larfleeze catalog and publisher art](https://www.dc.com/graphic-novels/larfleeze-2013/larfleeze-vol-1-revolt-of-the-orange-lanterns): static evidence only; detailed observations in the linked visual study.
- [Official Capcom Europe DMC5 trailer](https://www.youtube.com/watch?v=nH581G-2DQs): sampled evidence; timing and ownership exclusions in the linked motion study.
- [Omni-Man candidate](../Character%20candidates/Omni-Man.md): existing comparison context, not newly viewed material.
- [Camera ownership lease](../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md), [effect-layer responsibilities](../../../03%20VFX/Development%20Studies/VFX%20production/Assigning%20one%20visual%20responsibility%20to%20each%20effect%20layer.md), and [clearing trail history](../../../03%20VFX/Development%20Studies/VFX%20production/Clearing%20trail%20history%20at%20discontinuous%20movement.md).

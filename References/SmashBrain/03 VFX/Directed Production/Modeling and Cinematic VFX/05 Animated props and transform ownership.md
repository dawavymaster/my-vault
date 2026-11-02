---
title: "Animated props and transform ownership"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Animated props and transform ownership

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Evidence boundary

The current Motor6D API page marks Transform as not replicated. That single fact is a warning against assuming that a local authoring transform automatically becomes a multiplayer gameplay contract. It is not a recommendation to replace the existing rig or networking path. [Motor6D reference](https://create.roblox.com/docs/reference/engine/classes/Motor6D). The existing Eclipse/Forge synchronization note already requires a single owner for each transform and a verified export boundary; this study expands that requirement into a cinematic prop handoff plan.

## Every visible object has a state

A thrown shield, extending claw, falling sign, grappling line or spinning weapon has a lifecycle beyond being visible. Write its states before animating: stowed, held, transitioning, released, impacted, resting and removed, choosing only the states that the action actually needs. For each state, specify who controls translation, who controls rotation and what frame of reference is used. A prop attached to a hand before release should not continue inheriting hand motion afterward unless the story calls for it. A world-fixed impact marker should not move when the attacker recovers.

The common failure is double ownership. An editor export animates the prop while a runtime script also moves it. Each isolated path appears plausible, but together they cause wobble, doubled travel or a jump at the handoff. Another failure is a hidden parent transform applied to an already world-space trajectory. Diagnose these issues by showing the prop without particles or camera shake, with a marker at its pivot and another at its intended contact point. The marker difference reveals whether the visual surface or the transform contract is wrong.

## Preserve the release relationship

At release, the prop should begin from the held pose that the audience just saw. Define the release cue, grip frame and intended velocity direction. The change of controller should preserve position and orientation at that instant. Do not spawn the flight version at a generic actor root because the correct hand is inconvenient to locate. That produces a teleport hidden by a flash, and the flash becomes a workaround for broken continuity. If a cinematic uses separate held and flight representations, their replacement must be visually matched and explicitly owned.

Model pivots support this contract. A hammer's grip pivot is not necessarily its center of mass or the pivot used for an end-over-end spin. A door wants a hinge, a claw mechanism wants its mechanical travel axis, and a billboard fragment may need a release pivot near a broken support. Author or document these points in Blender. Verify imported dimensions and axes before building the motion around them. If the importer changes scale, an otherwise correct throw arc may appear to pass through the hand or overshoot the target.

## Physical authority and cinematic intent are separate

A shot may direct a prop on a precise path while the game separately decides damage. The visual path must still communicate the approved result honestly, but the client preview is not proof that the hit is valid. Ordinary moves preserve the project's control rules; only the approved G cinematic may use its established control-denial contract. Do not let a camera-authored prop silently change hitboxes, knockback or collision. If physics simulation is selected for a shot, define its reproducibility and recovery requirements rather than assuming an attractive single take will repeat.

For a rigid R6 hand, visual grip can be more important than mechanical finger detail. The weapon should feel held through the arm's acceleration, not float near it. Check the contact from both the dramatic camera and a diagnostic side angle. A close-up may need a specially designed grip region, but any cinematic variant should be named and recorded so a later author does not mistake it for a universal gameplay asset. Mesh props remain allowed; their energy trails and sparks use the required non-mesh carriers.

## Cancellation and reset

At every state, define what happens if the sequence is skipped, the target disappears or the character respawns. Held props should not remain duplicated in a hidden hand. Released props should not retain a live callback that starts an impact after cancellation. A scene-specific clone should not destroy the actor's original equipment during cleanup. Track task-owned objects separately from persistent character objects. A single global cleanup call is too broad when multiple effects or players can overlap.

## Future verification packet

Record normal completion, interruption just before release, interruption just after release and immediate replay. Compare contact-point continuity at the handoff. Inspect for duplicate instances, delayed reappearance, scale changes and lingering trails. Test the actual exported candidate when implementation is authorized; the existence of these notes does not establish runtime correctness. Connect the prop state table to [Forge cue lifecycle](07%20Forge%20cue%20lifecycles%20and%20retiming%20boundaries.md), [R6 fitting](02%20Rigid%20R6%20accessories%20and%20contact%20envelopes.md) and [acceptance evidence](09%20Directed%20visual%20acceptance%20and%20production%20prompts.md). This turns a prop from an isolated model into a dependable part of the directed performance.

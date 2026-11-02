---
title: "Two-actor contact as a shared spatial solve"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Two-actor contact as a shared spatial solve

Child Of can change the influence of a parent relationship over time. [Blender relationship control](https://docs.blender.org/manual/ka/5.1/animation/constraints/relationship/child_of.html).

Paired cinematic action needs one shared contact plan. Author the attacker, receiver and any prop around a common staging origin, with explicit offsets for the intended hero versions. A hand-to-shoulder contact should have a clear owner and a witness point; separately animating both actors toward visually estimated positions invites drift. The shared origin also lets a future runtime place the entire authored arrangement without independently guessing each actor's offset.

For SMASH, reserve immobilizing or knockdown choreography for approved G contexts. A research test of physical contact is not permission to add stun to X, C or V. Where ordinary actions need visible feedback, investigate allowed pose accents without changing control ownership or inventing a new forced reaction.

A failure occurs when the receiver turns independently and the attacker's hand stays attached to the original world location. Another is scaling only one actor, making a previously aligned grip miss. Validate the pair at the authored scale first, then evaluate the explicitly supported size variants. Inspect the frame before contact, the sustained contact interval and release. Compare feet and root separation as well as the hand, since solving the hand by dragging the whole receiver can cause ground sliding. The deliverable should include the supported pairing assumptions and an unresolved fallback for incompatible rigs rather than claiming universal compatibility.

Related: [Discipline index](INDEX.md) · [Prop release and handoff without a jump](Prop%20release%20and%20handoff%20without%20a%20jump.md) · [Scale variants without stretching contact logic](Scale%20variants%20without%20stretching%20contact%20logic.md) · [A minimal animation round-trip witness scene](A%20minimal%20animation%20round-trip%20witness%20scene.md)

## Sources and evidence scope

- [Blender Manual - Child Of Constraint](https://docs.blender.org/manual/ka/5.1/animation/constraints/relationship/child_of.html)

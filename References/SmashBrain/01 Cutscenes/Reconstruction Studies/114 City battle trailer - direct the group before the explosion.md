---
title: 114 City battle trailer - direct the group before the explosion
date: 2026-10-26
tags: [cutscenes, R6, staging, group-animation, VFX]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 114 City battle trailer - direct the group before the explosion

## Observed source

[Paradoxum Games — TDS Story Mode Chapter One Trailer](https://www.youtube.com/watch?v=CL1br_krc_Q) was sampled across its short runtime, with a closer pass at 8–29 seconds. The uploader and description connect this trailer to Tower Defense Simulator. This is stronger provenance than an anonymous repost, but the finished video does not establish which images were rendered in real time. Source project settings, exact rig construction and soundtrack were not examined.

The samples present a blue-clad commander against luminous colored graphics, then a city confrontation. Around 12.57 seconds, a wider bridge view exposes the group and vehicle arrangement. Around 13.48, foreground green heads partly frame the action. Around 14.4–15.3, the commander is closer while other uniformed figures remain behind. A low view around 17–19 seconds makes a large robot dominate the street. The following elevated composition reveals a group moving into an alley. These are different information jobs, not simply different camera distances.

At about 20.78 seconds, a green-armored figure holds a small object in preparation. At 21.70, an airborne green object has a thin white trail. The 22.62 sample contains a blast and participants leaning or ducking. Later samples alternate weapon, face and impact emphasis. Since the detail samples are separated by roughly nine tenths of a second, they cannot prove the release frame, complete projectile curve, or the exact reaction delay. The study uses those images to identify staging responsibilities, not to invent frame-accurate motion analysis.

## Original group-direction method

Assign one sentence of intent to every visible participant. The commander directs, the thrower commits, the front rank takes cover, and the distant threat controls the street. If everybody is performing the same generic combat idle, the scene loses its hierarchy. A useful crowd has related intentions with different timings. Background variation should clarify the event, not create simultaneous attention peaks behind the hero.

Make a ground plan before placing cameras. Mark the vehicle, cover edge, threat, thrower and protected side. Give each camera a specific question: where are we, who decided, where is the object going, what changed? Keep a visible landmark across a cut whenever screen direction would otherwise become ambiguous. The alley reveal is valuable because it can explain movement and available cover together. A portrait shot is valuable when it identifies the decision maker. Neither replaces a geography shot.

For R6, a throw can use root yaw, torso coil and a whole-arm arc with a clear prop attachment handoff. Preserve rigid limbs. Plan a held preparation, release, follow-through and supported recovery. The prop may be a physical mesh under current rules; its luminous trail is a separate effect problem. A thin trail should expose direction without filling the corridor or passing visibly through the thrower's body. This is a proposed nonmesh treatment, not a claim about the source's implementation.

## Failure checks

First, hide all effects and verify that observers can locate the projectile's origin and intended destination. Second, hide background actors and make sure the main action still has a complete beginning and consequence. Third, restore the group and inspect whether reactions agree with the event location. A figure can react early if it sees the preparation; an impact reaction needs a plausible relationship to the impact. Do not make every head snap toward the same point on the same frame.

Inspect fixed-wide and final-camera views. Reject cover poses with floating planted feet, whole-body penetration through the vehicle, or shoulder motion that produces a disguised elbow. Check a low-effects mode and a small viewport: the threat, commander and escape route should still read. A trailer can select dramatic moments, but a gameplay cutscene also needs a tested return of control. The trailer footage itself supplies no evidence about that return.

Prompt: “Use study114. Produce a ground plan and participant-intention table before animation. Give every cut a distinct information purpose. Separate prop release, trail generation, impact and cover reactions in the event sheet. Preserve rigid R6, current combat rules and approved locomotion. Deliver body-only group staging before a Forge effect pass.”

Pair with [108 Parallel pursuit - directing a split fight without losing geography](108%20Parallel%20pursuit%20-%20directing%20a%20split%20fight%20without%20losing%20geography.md) for route continuity and [112 Spectator truth - contact and powers must agree across views](112%20Spectator%20truth%20-%20contact%20and%20powers%20must%20agree%20across%20views.md) for performer, receiver and spectator agreement. No scene was implemented during this study.

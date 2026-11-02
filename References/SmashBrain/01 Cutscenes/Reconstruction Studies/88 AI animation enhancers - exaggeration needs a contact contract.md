---
title: 88 AI animation enhancers - exaggeration needs a contact contract
date: 2026-10-26
tags: [R6, animation, AI, tools, evaluation]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 88 AI animation enhancers - exaggeration needs a contact contract

## Candidate tool and evidence boundary

The community [VuxSussy Eclipse Animator MCP](https://github.com/VuxSussy/Eclipse-Animator-MCP/tree/acd64a1845aefd61daac3864cd9dbfb48a144fe0) is a candidate bridge, not a tool installed or tested in this session. Its maintainer describes JSON keyframe editing, previews, pack retargeting and video pose import. The README says Eclipse itself requires a separate licensed copy. It lists rotation-only video/cross-rig imports without root motion or axial limb twist, and no Bone rig support. Its retargeting accuracy numbers are maintainer-reported, not independently verified here. A package's ability to generate keyframes does not establish animation quality.

Static inspection of its pinned `enhance.js` shows default amplitude scaling of 1.15, replacement of Linear easing with Cubic InOut, optional overshoot/settle and loop closure. It clamps each rotation component to 175 degrees in either direction. The inspected function does not evaluate a world-space foot-contact constraint. This is a narrow finding about that transform, not a complete security or quality audit of the repository. The MIT license on repository code does not grant rights to Eclipse, imported packs or arbitrary source footage. See [pinned source receipts](../Records/primary026.json).

## Original numerical demonstration

The [contact-amplitude fixture](../Records/contact-amplitude026.json) models a rigid segment two arbitrary units long with a fixed hip. Its selected endpoint is at `(2 sin(theta), -2 cos(theta))`. Multiplying a 20-degree angle by 1.15 moves that endpoint about 0.1047 units; 45 degrees produces about 0.2355 units; 80 degrees produces about 0.4181 units. Coordinating hip translation can restore that one endpoint. Seven numerical checks passed: three detect drift, three verify the compensating translation and one verifies the identity multiplier.

This is original planar mathematics, not execution of the community enhancer, a Roblox rig test or a full contact solver. It demonstrates why amplifying a limb angle does not automatically preserve support. Restoring one point also does not prove balance, collision clearance or the correctness of the other leg. Do not convert the arbitrary units into Roblox studs without defining and testing the rig scale.

## Better exaggeration decisions

Choose what to exaggerate: silhouette, counterpose, anticipation direction, timing contrast, spacing, head lead or recovery. A global multiplier cannot decide which of these serves the action. Before modifying a take, classify each support interval as planted, pivoting, sliding or airborne. Mark constrained contacts, such as a hand on a weapon or a foot on the ground. The chosen changes must preserve those contacts or intentionally release them.

Animation Mentor's [weight discussion](https://www.animationmentor.com/blog/how-to-create-believable-weight-in-animation/) connects convincing weight to posture, timing, intention and force relationships. Its general advice needs a rigid-R6 translation rather than copying knee and elbow solutions. A strong character may move quietly and economically; exaggerated animation does not require constant violent overshoot. Preserve authored holds and sharp accents when they communicate the intended style.

## Efficient Claude evaluation

Start with a duplicate take and one change at a time. Compare original, amplitude-only and deliberately redesigned versions with the same camera. Plot or record the support endpoint at a declared sample rate and report both per-sample displacement and total drift. Current owner tolerances must be retrieved before applying a pass threshold. Inspect the first visible failure rather than polishing every channel blindly.

Treat automatic easing and overshoot as candidate edits. If a punch must arrive decisively, smoothing both ends may weaken the contact. If a planted leg overshoots, it may slide. If loop closure forces the final pose to the first without matching the approach, it may hide a velocity discontinuity. Keep these as hypotheses until tested on a copy.

Claude's deliverable is a contact table, before/after poses, a fixed-camera comparison and an explicit decision for each automatic edit. Reject any claim that an enhancer makes the result professional by default. No installation, source execution, live-game change or pack import occurred. Use [79 R6 twitch diagnosis - animation ownership before extra keyframes](79%20R6%20twitch%20diagnosis%20-%20animation%20ownership%20before%20extra%20keyframes.md) for all twelve principles and animation ownership; apply them as review questions, not as permission for random extra motion.

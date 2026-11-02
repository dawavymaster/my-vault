---
title: Compact punch - whole-body motion without windmill arms
tags: [research, r6, animation, combat, reference]
date: 2026-10-25
---
# Compact punch - whole-body motion without windmill arms

## Evidence

The [officially linked Wuyang punch clip](https://www.youtube.com/watch?v=oSC3CAONGFw) was sampled in an overview and at0.15s intervals from3.0 to4.65s. The selected interval shows a relatively quiet open-hand stance before the arm extends; the torso and opposite weapon arm change with it. The legs remain broadly separated in the frontal presentation. These are visible poses, not a measurement of ground force or joint velocity. The earlier article identifies the short punch as a character reference choice. Exact game timing cannot be inferred from a demonstration that may contain slowed repetitions.

![Punch samples](Media/oSC3CAONGFw-dense.jpg)

## Original R6 translation

Whole-body animation does not mean every limb moves equally far. A compact strike can be convincing because a small shoulder advance is supported by torso orientation, stance and a counterbalancing opposite side. Randomly swinging both arms produces activity without a readable cause. The authoring question is which segment initiates, which segment follows and which segment resists.

For rigid R6, define a pose family rather than copying the reference's joint angles. The source performer has elbows, knees and a shaped torso; the destination does not. Preserve the intent: a stable base, an attentive head, a loaded torso and an arm path that ends in a clear direction. Use shoulder rotation and torso turn to project the rigid fist, keeping the opposite arm out of the striking silhouette. The head can lag or stabilize according to the performance, but repeated left-right corrections during one short punch usually read as indecision.

The floor should provide a reference for what stays planted. A root translation with no support change is a skid, whether intended or accidental. A planted foot may pivot during a turn; the animator must distinguish that permitted rotation from unmotivated translation. A planted-contact ledger should therefore specify support point and pivot freedom, not demand that the entire limb remain numerically frozen. R6 cannot reproduce a detailed heel-to-toe roll, but it can show a change from wide planted support to a step or airborne phase.

Build a five-pose exercise: ready, compressed preparation, strike, follow-through and recovered readiness. The count is a study scaffold, not a claim that professional animation needs only five keys. Judge the poses first at thumbnail size. Add the transitions only after each pose has a distinct purpose. When the strike feels weak, test spacing and torso relationship before enlarging the hand or adding a full-screen flash. When it feels twitchy, inspect whether the return overshoots into a competing idle pose or another writer changes the joints.

## Discriminating tests

Run the same body animation with three effect levels: none, restrained contact cue, and final presentation. If force exists only in the final presentation, the motion is underdeveloped. Conversely, a body-only animation is not a complete combat experience; the final cue still has to communicate valid contact, direction and material. The point of the separate passes is diagnosis.

Compare front, three-quarter and gameplay camera views. A punch can look strong in profile but disappear head-on because the forearm aligns with the torso. A moving camera can hide foot sliding; a fixed diagnostic camera can reveal it. Keep these tests separate from final cinematography. The acceptance packet should include one ordinary-speed delivered preview, a contact-focused slow review, and a short note naming what was repaired. This campaign sampled references; it has not supplied that candidate evidence.

For multi-hit strings, do not reuse the identical preparation on each hit. Each endpoint should offer a plausible start for the next action. Vary direction, level or support while preserving current gameplay timings. Latest SMASH post-combo recovery is a dated rule, not a value to improvise from this source. A cinematic version may exaggerate posing but must not silently redefine the normal combat string.

## Prompt fragment

Author a compact rigid-R6 strike whose force comes from coordinated torso, support and arm timing. Identify the lead, follow and stabilizing parts. Give every planted contact an allowed pivot and a release point. Show a body-only preview and compare it from three-quarter and gameplay cameras. If the result twitches, isolate track priority, joint writers and transition timing before adding interpolation or extra keys. Report the actual review mode and remaining visible defect.

Related: [Index](INDEX.md), [Wuyang comparison](02%20Wuyang%20-%20same%20function%20different%20performance.md), [Engineering track](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

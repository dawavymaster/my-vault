---
title: "R6 support contacts and meaningful footwork"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# R6 support contacts and meaningful footwork

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Adapt mechanics to rigid limbs

Standard R6 lacks separate knee, elbow, ankle and finger controls. The animation must communicate compression through root height, hip pitch, torso attitude and deliberate limb overlap, within the owner's approved crouch standard. Describing a detailed knee bend does not create one. At a deep root drop, avoid spreading the legs into the splits; use the tucked-leg solution and verify it from the intended camera and a side view. [Owner crouch and kick standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).

Animation Mentor's push/pull lesson emphasizes filmed reference, thumbnails, planned breakdowns and contact-aware use of IK. It is a human-shaped rig lesson; its force and contact questions transfer to R6, while its joint controls do not transfer literally. [Joseph White's lesson](https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/).

## A contact ledger with useful measurements

Mark each interval as planted, pivoting, releasing, airborne or landing. For planted contact, track a point on the sole in world space. For a deliberate toe-like pivot on a rigid foot, track the intended pivot region and allow the rest of the foot to rotate around it. Measuring only the center of the block may incorrectly label the intended pivot as sliding. Define the measurement before reviewing the result.

Keep both maximum frame-to-frame drift and cumulative displacement from the start of the contact. A foot moving 0.01 studs every frame for sixty frames passes a loose per-frame threshold but drifts 0.6 studs over the hold. Normalize a drift speed by elapsed seconds when comparing different FPS. Use the owner's current threshold as a rejection condition, then also inspect the full interval visually. Metrics do not excuse a visibly floating heel or a support point below the floor.

Record root movement beside support movement. When the root advances while the planted leg remains in the same local pose, the foot usually travels with it. Solve the world-space contact and body relationship, not a succession of compensating local keys. If an IK tool is available, inspect the actual chain and target behavior; it cannot give a rigid R6 leg an anatomical knee. If the intended move requires a step, release the old support and place the new support visibly.

## Footwork should reveal a decision

A fighter's approach step establishes reach. A rear-foot push helps commit the body. A recovery step catches displaced mass. A retreat step protects space. Choose one of those purposes rather than shuffling both feet whenever the torso moves. The support sequence should let a viewer explain how the character remains upright or why the character becomes airborne.

Use the head and chest to communicate the intended destination. A character can look before turning, glance to a threat while holding a planted stance, or recoil after recognizing failure. Do not attach the head rigidly to every torso wobble; equally, do not make it rotate independently without a readable reason. Keep attention and balance coordinated.

## An unrun exercise

Create an eight-second practice shot: establish a stance, notice a target to one side, transfer support, rotate toward it, make one committed strike and recover. Keep a static diagnostic camera and no VFX. Deliver a contact ledger, three key pose stills and a normal-speed capture. Then add the final camera and compare whether it obscures the support transition. This exercise is designed here but has not been implemented or passed.

Reject foot sliding, unexplained airborne intervals, hips that stop while the torso continues without balance, and a recovery that teleports back to neutral. Revise the earliest support error first; adding arm polish cannot repair an impossible base. Link the accepted action to the character's specific movement study rather than reusing the same weight and rhythm for Hulk and Spider-Man.

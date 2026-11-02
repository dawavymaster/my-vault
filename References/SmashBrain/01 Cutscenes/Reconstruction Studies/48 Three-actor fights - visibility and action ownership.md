---
title: 48 Three-actor fights - visibility and action ownership
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames-and-primary-documents
implementation_tested: false
---

# 48 Three-actor fights - visibility and action ownership

## What was actually inspected

The [VexMex portfolio](https://cell4.art/VAE/) labels one preview as a Yuji and Todo versus Hanami cutscene. The downloaded preview uses diagnostic block bodies with colored front/back labels rather than finished character designs. Twelve overview images, sixteen closer samples and eighteen consecutive decoded images from 1.3–1.9 seconds were inspected. [Overview receipts](../Records/samples021.json), [closer receipts](../Records/focus021.json) and [consecutive-image receipts](../Records/dense021.json) preserve the evidence. The preview remains research-only, outside the strict cinematic-byte total. No audio, continuous playback or original animation curves were reviewed.

Around 1.3 seconds, the near figure's back establishes foreground depth. The next closely spaced samples change the framing and pose relationship abruptly. Between roughly 1.4 and 1.6, a large torso and arm occupy much of the image. At 1.63, front-facing labels reveal a changed orientation; by about 1.8, the arrangement is more open. Later samples show extreme cropping, a third actor behind the main exchange, a rotating cluster and an inverted body. Red translucent limb shapes are visible, but their purpose is unverified: they might be an authoring aid or a visual layer. Do not describe them as a confirmed runtime effect.

## Assign action ownership before adding a camera

For an original three-person exchange, label participants A, B and C until their identities and roles are established. At every beat, name the initiator, receiver and witness or interrupter. A third actor who merely waits on screen is different from one whose movement changes the receiver's options. Write that difference explicitly. Otherwise, the animation can become three independent performances that happen to overlap.

Make a beat table with five columns: action owner, target, support state, required visible landmark and reason for the cut. A contact beat may require A's shoulder, A's attacking hand and B's receiving torso. A reversal may require C entering the previously empty lane. A reaction beat may require B's head turn and a clear destination for the next action. Do not demand that all three complete bodies remain visible at every moment; demand that the information needed for the current beat remains visible.

The source's foreground body can create force and depth, but it also demonstrates an ambiguity to test. A receiver hidden behind that body might be in the camera frustum yet unreadable. An intentional occlusion should have a payoff: a reveal, a reaction or a re-establishing view. If the next image remains equally obstructed, the viewer may have to guess what happened. See the [camera visibility study](51%20Camera%20framing%20-%20in-frame%20does%20not%20mean%20visible.md).

## R6 construction and rejection tests

Block the root paths and six rigid body segments before final effects. Use whole-arm and whole-leg rotation, body lean and camera perspective to create strong diagonals. Do not invent knees or elbows to match a source whose rig is unknown. Exaggerate the moment when ownership transfers: a receiver's counterpose or a third actor's entrance can be stronger than another layer of camera shake.

Review a fixed wide camera first. Verify which foot is intended to support each actor, when the support releases and where the receiver travels. Then review the directed camera with effects disabled. Finally add the visual layers. Reject a contact whose receiver begins reacting before any readable cause, a third actor who teleports between cuts, or a camera that hides every ownership transfer. These are proposed production checks, not tests performed on the live game.

## Compact Claude assignment

Retrieve current character and combat rules. Produce the A/B/C beat table, fixed-wide blocking, final-camera pass and a list of intentional occlusions. Cite the exact reference timestamps used and identify the information that each cut preserves. Preserve current approved locomotion and gameplay timing. Submit a short failure report for any unclear contact instead of masking it with particles. Passing this exercise requires legible causal relationships, not merely matching the number of poses in the source.

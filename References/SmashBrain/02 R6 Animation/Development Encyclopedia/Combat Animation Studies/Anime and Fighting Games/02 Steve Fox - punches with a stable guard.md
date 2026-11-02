---
title: "02 Steve Fox - punches with a stable guard"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 02 Steve Fox - punches with a stable guard

[Original source](https://www.youtube.com/watch?v=Zc-yMi05vBA) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Media/Zc-yMi05vBA/reference.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

The 37–41 s sample range begins with close-ups. The ordinary side-view fighting composition first appears around 37.52 s, followed by Steve lowering his torso and extending into short punching exchanges. The 37.65–38.29 s samples show a forward body drive and return toward guard. Around 38.55–39.84 s his stance widens and his torso works at a lower level while the target bends. The rising strike around 39.97–40.48 s contrasts with that low preparation; the opponent becomes airborne. Camera proximity changes near the finish, so apparent size is not a direct measure of travel.

My judgment: the changing body level and guarded nonstriking hand give the punches more character than an isolated arm swing. Sparks and skipped frames prevent exact contact or timing measurements. This is presentation footage, not a benchmark of competitive balance.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/Zc-yMi05vBA-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/Zc-yMi05vBA-punches-sheet-00.jpg) · [Targeted sheet B](../Evidence/Zc-yMi05vBA-punches-sheet-01.jpg) · [Sampling receipt](../Evidence/Zc-yMi05vBA-punches.json)

## Original R6 exercise: three different punches

Create a short jab, a committed cross and a rising body-driven strike. Keep the same target and camera for all three. Their distinction should survive removal of gloves, particles and sound. For the jab, favor a compact silhouette and small body commitment. For the cross, rotate the torso and allow an intentional support change. For the rising strike, lower the body beforehand and establish where the upward momentum ends. These are design exercises, not a martial-arts training prescription or a claim that every character should box.

R6 has one rigid arm per side. A human elbow-led punch therefore needs reinterpretation. Keep the arm origin attached to the shoulder while using shoulder rotation, root/torso orientation and a readable arm-end path. A translation that visually detaches the arm is not a substitute for an elbow. If an approved custom deformation is used for a smear, label it as such and contain it to a short visual treatment; do not accidentally publish a rig with a different joint contract.

Assign a job to the opposite arm. It can guard the head, counterbalance the torso, shield the ribs or prepare a follow-up. It should not swing at the same amplitude merely because mirrored keyframes were convenient. This is a frequent source of puppet-like motion: every part moves strongly on every beat, and no part appears to support the main action. Let secondary motion be smaller and phase-specific.

## Diagnose twitch before adding polish

When a fist snaps backward unexpectedly, first determine whether the source pose jumps or another animation layer overwrites the joint. Preview the action alone, then with locomotion, then with the intended combat layers. Record track weights and the responsible joint owner at the faulty instant. Adding easing cannot fix two writers competing for a shoulder. Conversely, removing an engine layer cannot repair a poorly chosen strike arc.

Inspect the arm-end path in torso space and in world space. A clean local path may still zigzag in world space if the root changes direction abruptly. Evaluate the head as well: a root spin plus an opposing head rotation can briefly turn the face away from the target even though each channel looks reasonable in isolation. Reduce the problem to one punch and one target instead of debugging a whole ultimate with a moving camera.

## Contact, return and miss are separate authoring problems

Make both a contact version and a miss preview. The attacker should complete a legible action even if the target is outside range. Do not let a cinematic target snap make a bad fist path look successful. A gameplay hitbox is a separate authoritative decision; a screen-space fist overlap is not proof that the server should award a hit.

For the return, choose whether the arm retracts along a similar path or follows a different curve into the next guard. A deliberate offset can preserve momentum, but a random lateral detour reads as wobble. Look at how the torso settles after the hand has already returned. If every channel reaches neutral on the same frame, the action can feel mechanically switched off. Avoid endless settling oscillation, which creates the twitch the owner wants removed.

Deliver a silent, effect-free preview plus an optional embellished version. Grade silhouette, target orientation, support, arc continuity and recovery independently. Do not use a single 'AAA' score as evidence. A low score must point to a timestamp and an observable fault. Leave launch, stun and knockdown behavior out of these ordinary-punch studies unless the move is explicitly G; presentation lessons do not override the game's control rules.

## Continue the comparison

[Related visual study](01%20Hwoarang%20-%20kick%20support%20and%20readable%20recovery.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)

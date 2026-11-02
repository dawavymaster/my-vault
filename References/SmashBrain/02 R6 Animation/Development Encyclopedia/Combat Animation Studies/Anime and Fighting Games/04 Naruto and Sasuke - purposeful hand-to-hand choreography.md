---
title: "04 Naruto and Sasuke - purposeful hand-to-hand choreography"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 04 Naruto and Sasuke - purposeful hand-to-hand choreography

[Original source](https://www.youtube.com/watch?v=qi2rByJed-E) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Media/Tutorials/qi2rByJed-E.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

In the 48–53 s samples, the actors' hands remain causally related: an arm is redirected, a face is struck, their hands meet, and the composition widens into a lower-body exchange. The face-contact pose is visible around 48.65–48.97 s; a sustained hand-to-hand contact occupies later samples around 49.29–51.23 s. After the wider view appears, Naruto drops lower while Sasuke raises a leg and the pair change their relative body levels. The quiet water background keeps their silhouettes clear.

My judgment is that the interaction feels choreographed because each pose responds to the other actor's position. The hand contact is a particularly useful staging reference. Sparse samples do not establish exact drawing exposure or continuous smoothness; the close framing initially prevents footwork evaluation.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/qi2rByJed-E-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/qi2rByJed-E-exchange-sheet-00.jpg) · [Targeted sheet B](../Evidence/qi2rByJed-E-exchange-sheet-01.jpg) · [Sampling receipt](../Evidence/qi2rByJed-E-exchange.json)

## Original R6 exercise: choreograph a question and an answer

Create a two-actor study with one jab, one defensive redirection, one counter and one disengagement. Each beat must answer a visible previous action. The attacker should not throw four unrelated punches while the defender plays a generic repeated flinch. Write a short causal sentence for every beat: the hand line closes, the defender turns aside, the attacker changes level, both reset their distance. This creates a reason for motion before selecting keyframes.

R6 hands are rigid arm ends, so exact finger interlocks and palm articulation are unavailable on the standard body. Use a broad forearm/arm-end meeting zone and an angle that communicates the relationship. Do not promise precise finger choreography that the rig cannot perform. If the scene requires an expressive hand prop, it needs a separately approved design and rig rather than a hidden assumption in the prompt.

Use a shared spatial plan. Store the actors' intended relationship at each contact: relative distance, facing and contact region. One actor's strike cannot be authored independently and then forced to meet an unrelated defender animation by repeated root snaps. Match the contact in a neutral preview before adding camera cuts. If a cut is required to hide an impossible reach, redesign the action or disclose that it is a cinematic cheat.

## Make controlled holds, not nervous motion

Hold a deliberate silhouette long enough to read, then move decisively into the next action. In a practice scene, compare a constant-motion version against a version with a clear settle, brief accent and intentional change. These are authoring alternatives to test, not measured timings copied from the source. A held pose may retain small purposeful breathing or cloth motion, but the core contact should not drift because random secondary keys were added.

Separate the contact hold from network or render stalls. The former is authored and repeatable; the latter is an implementation fault. Capture at multiple playback rates and inspect the actual exported curve interpolation. A smooth editor preview can differ from the runtime result when an exporter changes the representation or when competing animation tracks own the same joint. Use the companion mechanics studies to diagnose that before blaming the animation style.

## Camera and gameplay adaptation

The practice cutscene can use planned camera coverage, but an arena player's camera is not guaranteed to be on the flattering side. Evaluate both. Use close framing for an emotionally important hand relation and a wider view when foot placement matters. Do not grade footwork from a face close-up. Return to a wide shot before claiming the pair have changed position coherently.

A long two-actor lock may be appropriate only within the project's approved G/cinematic rules. Ordinary arena attacks must not inherit a forced multi-second victim animation simply because a film reference contains one. For a non-G move, extract the attacker's commitment, direction and readable recovery, then let the existing gameplay rules determine target response and control.

The final review should ask whether every pose has a cause, whether the contact can be explained from both actors' views, and whether the action remains readable with effects disabled. Keep the original choreography short until these questions have clear answers. A coherent four-beat exchange is a stronger foundation than forty seconds of disconnected striking.

## Continue the comparison

[Related visual study](06%20Naoya%20-%20speed%20staging%20without%20invisible%20gameplay.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)

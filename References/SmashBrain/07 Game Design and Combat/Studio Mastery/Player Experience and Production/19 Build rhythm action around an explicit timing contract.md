---
title: "Build rhythm action around an explicit timing contract"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Build rhythm action around an explicit timing contract

## Primary anchor

Tango's Hi-Fi Rush oral history describes early prototypes, shared musical terminology and extensive coordination between music, action and animation. The developers emphasize preserving responsiveness while rewarding rhythm. Relevant prototype, score and gameplay sections were read; no soundtrack or gameplay was reviewed. The timing experiment below is original and does not claim to reproduce Tango's implementation. [Primary developer interview](https://news.xbox.com/en-us/2023/10/04/hi-fi-rush-exclusive-oral-history/).

## Original production problem

“Make everything happen on the beat” hides several decisions. The input can be accepted immediately, judged relative to a beat, presented through a motion that reaches contact later, and followed by an audible confirmation. Those events need an explicit relationship. Otherwise an assistant may delay the whole action to reach a musical boundary and accidentally create an unresponsive game.

Write a timing contract for one hypothetical attack. State what happens on input, which moment is judged, when the visual impact occurs, and when the player can choose the next action. Distinguish the clock used for musical position from a rendered frame count. Ask engineering to verify actual timing support and synchronization behavior rather than inventing an engine guarantee from this design note.

Begin with a simple click track and a deliberately small move set. At a hypothetical 120 beats per minute, a beat lasts 0.5 seconds; that arithmetic is a useful shared reference, not a proposed SMASH balance value. Mark the intended impact and recovery positions relative to that reference. The purpose is to make disagreements visible before a complex soundtrack, camera edit or effect cloud conceals them.

## Test a timing matrix

Review inputs before, near and after the intended beat. For each, record acceptance, judgment, motion start, contact and confirmation. Include an interrupted action and a missed target. A rhythmic success cue should not falsely imply a gameplay hit, and a valid gameplay hit should not be confused with a high-quality timing judgment. These are separate meanings that may need separate presentation.

Then compare a slower and faster authored tempo while preserving the intended action structure. Inspect whether anticipation remains legible, contact remains convincing and the recovery still communicates control. Uniformly speeding a clip may compress the very part that teaches the player what is happening. An adaptation should specify which portions can vary and which contact relationships must remain stable.

Include the actual output conditions in eventual testing. Audio and display paths can contribute to perceived offset, while a recording may introduce its own alignment uncertainty. Do not diagnose a player's timing from a video without understanding the capture. A calibration flow should be evaluated for whether it helps the player, not merely whether it produces a number. No device latency was measured here.

## Preserve freedom and explain failure

Decide what an off-beat input means in this particular game. It could produce a valid lower-ranked action, a changed follow-up or a failed action, but that is a genre and difficulty decision. Do not assume the strictest interpretation is the most professional. Test whether the player can explain the result and still experiment without repeatedly feeling ignored.

For SMASH, this method can inform a choreographed trailer or musical cinematic without converting live combat into a rhythm game. Existing movement and combat timings remain approved constraints. If a cinematic needs an adjusted beat, revise the cinematic plan or seek an explicit gameplay change; do not silently move a hit event to satisfy an edit.

## Failure signatures and acceptance

- **Quantized unresponsiveness:** a press appears ignored until the next beat. Inspect the input-to-presentation contract.
- **One score for two meanings:** a timing reward looks identical to hit confirmation. Separate rhythm quality from contact outcome.
- **Tempo destroys mechanics:** an accelerated take loses anticipation or contact clarity. Review phase-specific adaptation.
- **Capture certainty:** a compressed recording is treated as precise latency evidence. State the measurement limits.
- **Music-led rule drift:** live recovery changes to fit a song without approval. Restore the gameplay contract.

Accept a prototype when its timing meanings are explicit and players can interpret tested outcomes. Smoothness, musical quality and device robustness require actual playback and interaction evidence. None is claimed here.

## Claude prompt

“Define input acceptance, beat judgment, impact and recovery separately. Build a click-track matrix for early, near and late inputs, including interruption and misses. Preserve game rules, explain clock and capture uncertainty, and identify which animation phases can adapt to tempo. Do not claim musical feel or latency from an article or a still.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Make assistance boundaries understandable in racing and simulation](18%20Make%20assistance%20boundaries%20understandable%20in%20racing%20and%20simulation.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md)

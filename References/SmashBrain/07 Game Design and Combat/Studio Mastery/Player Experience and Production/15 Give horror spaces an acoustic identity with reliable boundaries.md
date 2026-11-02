---
title: "Give horror spaces an acoustic identity with reliable boundaries"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Give horror spaces an acoustic identity with reliable boundaries

## Primary anchor

SOMA audio director Samuel Justice describes deliberately contrasting underwater and air environments, recording material in real spaces, and making room context affect playback. The article also includes dialogue-production commentary. The body was read; its audio examples and recording video were not played. The following small-environment experiment is original, not a claim that SOMA's implementation exists in Roblox. [Developer account](https://frictionalgames.com/2015-09-soma-behind-the-sound/).

## Original problem: atmosphere becomes a false alarm

A horror room needs more than a low drone. Its sound can imply size, material, machinery, safety or danger. If every creak sounds like an approaching enemy, a player may stop trusting the information. If every room has the same acoustic treatment, the environment can lose identity. The design task is to define what changes when the player crosses a boundary and which meanings remain stable.

Create a hypothetical three-space exercise: a compact service room, a larger turbine hall and a narrow flooded passage. Do not build a complete horror game to test this question. Assign each space a persistent identity, a small set of player-generated sounds, and one event that demands action. Describe those jobs before selecting recordings. The turbine's mechanical rhythm might establish location; a latch opening behind the player might communicate a new route or threat. The two should not accidentally use the same distinctive cue.

Write an acoustic boundary contract. It should say where a sound originates, whether it belongs to the room or follows the player, and what should happen when the door closes or the listener moves away. This is a production specification, not an assertion about current engine behavior. Have engineering confirm the actual supported behavior before implementation. A visually sealed wall with an unchanged nearby source can break the intended relationship even if the individual recording sounds excellent.

## Proposed review procedure

Review an authored route that passes through each space and then returns. Keep the route and event sequence fixed for the first comparison. Ask listeners to identify when the environment changed and which event suggested a response. Do not ask whether the sound was “scary enough” first; that broad question can conceal a failure to understand space.

Next repeat without the action-demanding event. If listeners still consistently infer an approaching threat from routine machinery, decide whether that uncertainty is intentional and sustainable. A false alarm can be a deliberate dramatic beat, but constant accidental warnings impose a tax on every later cue. Record the interpretation and the context; do not infer prevalence from one person's reaction.

Test transitions at different movement speeds and while turning the camera. A transition that works during a slow cinematic walk may be abrupt during normal traversal. Examine the return trip too: entering a room from a different doorway can reveal that the assumed source location was wrong. This is particularly important when an effect is authored for one showcase route and then reused in an explorable environment.

For a SMASH application, use the method only when a cinematic or arena subspace actually calls for environmental audio. Preserve combat cue priorities and the current voice subtitle treatment. Atmosphere should not mask the information needed for a competitive response. This research does not authorize adding horror mechanics or altering a live map.

## Failure signatures and acceptance

- **Room identity follows the camera:** the environment sounds unchanged after crossing a meaningful boundary. Inspect source ownership and transition conditions.
- **Every ambience is a warning:** routine sound repeatedly implies a threat that never arrives. Separate dramatic uncertainty from accidental misinformation.
- **One-way polish:** the intended entrance sounds convincing but the return route exposes abrupt changes. Review the complete traversal.
- **Processing replaces direction:** heavier distortion is added without a defined spatial or dramatic purpose. Return to the boundary contract.

Pass an early design review when each space has a distinct intended job and transitions can be tested reproducibly. Accept an implementation only after actual listening in the delivered environment. A source article, waveform or asset count cannot establish the result. No such listening or game test occurred here.

## Claude prompt

“Define the acoustic identity of these spaces and distinguish atmosphere from actionable information. Write source ownership and boundary behavior before requesting more assets. Propose a repeatable out-and-back route, a no-threat comparison and concrete listening questions. Label unknown engine behavior and preserve approved combat and subtitle rules.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Budget uncertainty in horror without hiding the controls](04%20Budget%20uncertainty%20in%20horror%20without%20hiding%20the%20controls.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md)

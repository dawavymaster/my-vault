---
title: "Score puzzle thinking time without implying false progress"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-two-rendered-slide-stills-with-original-exercise
implementation_tested: false
---
# Score puzzle thinking time without implying false progress

## Primary anchor

Jakob Schmid's 24-page COCOON presentation identifies real-time generative music for thinking breaks, synthetic sound design and puzzle-feedback music. All extracted slide text was read, and pages 12 and 22 were rendered and inspected. The deck does not explain every algorithm or demonstrate audio in still form. No linked examples, soundtrack or talk were heard. Direct download succeeded after the web PDF request timed out. [Presenter's deck](https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf).

## Inspected production images

[Page 12](Records/References/Cocoon-Slide-12.png) places a connected synthesis graph above a compact instrument control panel, with an arrow between them. [Page 22](Records/References/Cocoon-Slide-22.png) pairs two gameplay stills under a puzzle-feedback heading. These show an authoring relationship and selected visual contexts; they do not reveal the sound, transition timing or computational cost.

## Original production problem

Puzzle players can spend a long time looking, comparing and revising a hypothesis without producing a new action. Music that continually announces escalation may imply urgency the rules do not contain. Repeated completion-like accents can make an unsuccessful experiment sound correct. Design the informational job of the score before deciding how elaborate its generation should be.

Create a cue map with separate meanings for exploration, manipulation, valid state change, meaningful progress, completion and failure where those states exist. Do not assume every interaction deserves a reward sound. A player may need dependable feedback that an input was accepted even when the chosen action does not advance the solution.

## A hypothetical orb puzzle

Imagine a room where a player moves an object among three sockets. One placement is legal but irrelevant, another opens a temporary connection, and a third completes the local objective. The proposed feedback should distinguish these outcomes without announcing the full solution before the player understands it. A single bright chord for all three states would make the cue pleasant but semantically weak.

Write the expected player inference for each cue. “The object was placed” differs from “the route is open” and from “the puzzle is solved.” Review cases where the visible state is partly offscreen. The sound may help connect cause and consequence, but essential understanding should not depend on a single hearing condition. This is an original exercise, not a reconstruction of COCOON.

## Thinking time and repetition

Before selecting a generative or layered approach, identify the actual listening problem. Is a short loop exposing its seam, a dense texture tiring the player, or a cue interrupting concentration? Different problems require different solutions. A smaller set of well-authored transitions may be more appropriate than a complex runtime system if it satisfies the intended experience and maintenance budget.

Prepare a proposed listening session with pauses of different lengths and repeated unsuccessful manipulations. Ask listeners what state they believe the game is in and whether any sound implies progress or urgency. Record their device, settings and familiarity. No duration target or preference outcome is asserted here; the test should reveal where the authored material stops serving its purpose.

Do not treat generative variation as automatically better. Variation can weaken a learned cue if its identity drifts, and constant novelty can compete with reasoning. Separate a stable semantic cue from the ambient material around it. A successful completion sound should remain recognizable even when the surrounding score changes.

## Production boundaries

The source's Bitwig, C++ and FMOD workflow is a specific production example. It is not evidence that the same plugin path is available in Roblox. An original Roblox proposal should first use the actual supported audio capabilities and measured project needs. Do not install software or promise real-time synthesis based on a slide heading.

For a SMASH cinematic, this study applies most directly to the distinction between anticipation, action and completion. A quiet held pose can support intent rather than indicating a stalled scene, but its meaning depends on direction and context. Preserve the owner's action structure; do not fill every pause with a crescendo or impact to make the sequence appear more expensive.

## Failure signatures and acceptance

- **False success:** an accepted but ineffective manipulation sounds like completion.
- **Unwanted countdown:** the score implies a deadline absent from the rules.
- **Variable meaning:** random variation makes one state sound like another.
- **Technical ambition without a need:** a complex music system is proposed before a concrete listening defect is identified.

Accept the cue specification when every selected sound has a clear state relationship and a defined listening question. Actual audio quality requires listening to delivered material in context; text descriptions and waveform inspection cannot substitute for it. No listening or implementation occurred in this study.

**Claude exercise:** “Classify each supplied cue as input acknowledgement, state change, progress, completion or atmosphere. Identify any unsupported implication, then propose one listening comparison that could expose it. Preserve deliberate thinking time and label every unlistened claim as a hypothesis.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Give horror spaces an acoustic identity with reliable boundaries](15%20Give%20horror%20spaces%20an%20acoustic%20identity%20with%20reliable%20boundaries.md), [Build rhythm action around an explicit timing contract](19%20Build%20rhythm%20action%20around%20an%20explicit%20timing%20contract.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md)

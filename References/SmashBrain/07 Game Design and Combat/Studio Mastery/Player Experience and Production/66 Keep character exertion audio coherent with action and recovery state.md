---
title: "Keep character exertion audio coherent with action and recovery state"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Keep character exertion audio coherent with action and recovery state

## Primary source capsule

[Motive's audio-development announcement](https://www.ea.com/ea-studios/motive/news/focus-on-deadspace-audio-design) identifies an A.L.I.V.E. system concerned with heartbeat, breathing and dialogue delivery, alongside audio occlusion and weapon sound work. The short announcement body was read. Its livestream and demonstrations were not watched or heard; the article does not supply a complete implementation. The following method is original proposed production guidance, not a reconstruction of that system.

## Original production problem

Breathing and exertion can make a character feel physically present, but they also communicate state. A calm line delivered immediately after an exhausting struggle may contradict the performance. A severe breathing loop that never recovers can imply a resource failure that does not exist. If several systems independently trigger exertion, the character can seem to gasp, speak and recover simultaneously.

Separate the dramatic state from the gameplay state. A character can sound tense without losing control, and a gameplay cooldown need not be represented by panting. State which relationship is intended. Do not invent a stamina mechanic or change approved locomotion merely to justify a dramatic audio layer.

## Worked character performance plan

For a proposed hero performance, define resting, exerted and recovering delivery contexts. These are authoring labels, not a request to install a new state machine. List which approved actions can move the performance between contexts and which events override it. A brief leap, sustained flight and a heavy collision may call for different responses, but the exact mappings require the character's approved identity and actual animation.

Prepare one line in two delivery contexts only if it serves a real need. Avoid multiplying every line into many variants without a playback decision. Record the semantic content separately from the performance choice so an exerted delivery does not accidentally change the message. Use original or appropriately authorized voice work; this research does not clone a performer or acquire voice assets.

Now inspect a proposed sequence: movement, ability windup, impact, recovery, then a spawn or victory line caused by a state change. Ask which audio remains valid after each transition. A line already queued for the previous character state may need cancellation. The system should not play a triumphant line over an unresolved defeat state simply because its animation event fired earlier.

## Hysteresis as a design question, not an unexplained cure

Rapid switching around a threshold can produce obvious alternation between calm and strained takes. A future implementation might use distinct entry and exit conditions, a minimum dwell or a controlled transition, but the appropriate choice depends on the actual state and performance. Do not prescribe a numeric threshold without evidence. First reproduce the unwanted switching and determine whether it originates in state input, asset scheduling or the recorded takes.

For horror, physiological audio can support vulnerability while leaving room for environmental clues. For a larger-than-life fighter, the same degree of strain may undermine the character fantasy. For a realistic simulation, exertion may need stronger consistency with the modeled activity. Genre and identity determine the intended meaning; louder breathing is not automatically better acting.

## Production review and listening limits

Use a future listening sheet with action context, current state, active dialogue, exertion layer, transition and listener observation. Check speech intelligibility, overlap, repetition and recovery. Record actual output device and settings. Waveform inspection can reveal clipping or silence, but it cannot establish whether the performance feels appropriate; this session did not listen to audio.

Failure signatures include rapid delivery flips, breaths overlapping impossible speech, audible recovery after a reset, and identical exertion on trivial and major actions. Each symptom has multiple possible causes. A performance rewrite may be unnecessary if an old loop is never stopped; a scheduling fix may be insufficient if the recorded take lacks the required emotional transition.

Prompt: Build a bounded exertion-and-dialogue contract for this approved character and actual action sequence. Separate gameplay state from dramatic delivery. Identify ownership, valid transitions and queued-line expiry. Preserve current mechanics and character identity. Propose the smallest real listening comparison, and do not claim emotional quality or coherence from an announcement, waveform or unplayed clip.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Give horror spaces an acoustic identity with reliable boundaries](15%20Give%20horror%20spaces%20an%20acoustic%20identity%20with%20reliable%20boundaries.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Author tactile sound families by object action and surface](45%20Author%20tactile%20sound%20families%20by%20object%20action%20and%20surface.md), [Give haptic feedback a readable event meaning and a graceful absence](63%20Give%20haptic%20feedback%20a%20readable%20event%20meaning%20and%20a%20graceful%20absence.md)

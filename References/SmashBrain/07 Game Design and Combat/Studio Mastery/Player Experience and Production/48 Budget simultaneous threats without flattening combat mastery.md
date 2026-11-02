---
title: "Budget simultaneous threats without flattening combat mastery"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Budget simultaneous threats without flattening combat mastery

## Primary anchor

Sloclap's combat account describes Sifu's intention to surround and challenge the player without overwhelming them with simultaneous aggression. It discusses defensive choices, positioning and environmental options within its single-player combat design. The full main article was read; the embedded clip and audio were not reviewed. This is developer intent, not a measured claim about our players. [Sloclap account](https://blog.playstation.com/2021/11/18/how-sifus-kung-fu-combat-works/).

## Original production problem

An encounter can contain many enemies but only a few meaningful decisions at a time. Counting enemies alone misses whether their attacks require compatible responses. Two individually fair threats can become impossible together if one demands staying still and the other demands moving during the same committed interval. Conversely, threats that always wait politely may make the crowd feel decorative.

Build a threat-overlap ledger before adding more effects or enemies. Each threat gets an observable cue, decision deadline, viable response set, commitment interval, consequence and recovery opportunity. Use actual authored timing only when available; otherwise label the values unknown. The ledger is an analytical aid, not a universal combat formula.

## Proposed crowd exercise

For a hypothetical PvE arena, place a close attacker, a distant projectile attacker and an environmental hazard around one player. First evaluate each separately. Then evaluate pairs and finally the full arrangement. Record whether the player can perceive the incoming demand and whether a legal response exists under the current state. Do not assume a death proves unfairness or survival proves clarity.

Consider a deliberately simple example without numerical claims: a close attack can be avoided by moving outward, while the hazard is about to occupy that outward route. The useful question is whether another route remains visible and available. If the only escape is already blocked by an unseen enemy, the failure may be encounter composition. If a clear route exists but the cue is masked, the failure may be presentation. If the player used the correct response but remained locked in a previous action, inspect transition ownership and the current action contract.

## Preserve mastery and genre boundaries

A threat budget need not mean a fixed rule that only one enemy can attack. Designers can sequence compatible demands, create moments of compression, or give players meaningful ways to interrupt or reposition. Every such proposal needs clear consequences. Do not make enemies secretly harmless whenever the player struggles without considering whether that undermines learning or misrepresents the challenge.

SMASH's human opponents cannot simply be scheduled like PvE actors. In PvP, overlapping threats require map, information, spawn and mode-design analysis, not invisible control over other players. Approved stun, grab, recovery and movement rules remain fixed in this research exercise. A cinematic crowd shot also has a different purpose: it may stage readable action for the viewer, but that staged timing does not establish a fair multiplayer encounter.

## Worked paper conflict, not a gameplay result

For a deliberately simplified review fixture, name three possible responses: move left, move right and remain in place. Threat A is specified to permit left or right. Threat B is specified to permit only right. Their intersection retains right, but that is only a candidate response until the actual character state and route permit it. Add a third condition that blocks the right lane: the described combination now has no response in this limited model.

This exercise distinguishes a logical contradiction from a delivery question. It does not establish that an actual encounter has only three responses. A reviewer must check whether guarding, interruption, vertical movement or another approved option belongs in the real contract. Conversely, inventing an unapproved escape to rescue a flawed encounter is not a valid pass. The model should expose missing information before anyone adjusts timing or animation.

## Production and performance implications

Separate perceptual overload from computational load. A scene may run smoothly but present incompatible demands, or be easy to understand while stuttering on a target device. Create independent review rows for decision readability and measured workload. Reducing particle counts can help cost without solving a blocked response; reducing enemy aggression can change difficulty without fixing a performance spike.

The practical handoff is one annotated encounter timeline, not a request for “more intense combat.” Mark which actors own the foreground at each beat and which cues must remain perceptible. For future audio review, include simultaneous threats rather than judging favorite sounds in isolation. No audio listening or runtime test occurred here.

## Failure checks and Claude task

Reject a review that gives every threat an independent pass without checking their combination. Reject a claim of fair counterplay that ignores action locks, camera state or an unavailable route. Reject numerical success targets invented without player or build evidence. Accept a proposed revision when it names the conflict, preserves the intended mastery demand and specifies the combination test needed next.

Prompt: “Given these threat contracts and actual encounter captures, identify conflicting response demands and masked cues. Separate PvE scheduling options from PvP rule changes. Propose the smallest encounter revision, preserve current SMASH timings, and state the scenarios that could disprove your diagnosis.” The intended output is a testable decision, not certification of fun.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Separate perspective assistance from competitive truth](47%20Separate%20perspective%20assistance%20from%20competitive%20truth.md)

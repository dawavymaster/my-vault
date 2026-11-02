---
title: "Prediction without false contact"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Prediction without false contact

## Evidence and scope

Matt deWet and David Straily's **Peeking into VALORANT's Netcode** (Riot Games, 2020-07-28) explains the tension between local responsiveness, server correction, buffering, and clear combat feedback. Its hit-registration discussion places limits on historical reconciliation. Those engine-specific techniques are not automatically available or appropriate in SMASH. [Primary article](https://www.riotgames.com/en/news/peeking-valorants-netcode).

Review mode: article text, design goals, buffering, divergence, and combat-resolution discussion reviewed. Embedded footage was not watched. No networking settings changed and no client/server implementation tested.

## Original SMASH adaptation: separate intention from confirmed consequence

Build a presentation contract with three meanings: the player attempted an action, the server admitted it, and a consequence was committed. A swing anticipation can communicate the attempt immediately. A strong victim reaction, damage number, or kill cue should correspond to the appropriate confirmed outcome. Do not let a dramatic camera or large flash hide uncertainty about whether contact was legal.

The implementation strategy depends on the current project networking mode. Inspect that mode and the existing locomotion ownership before considering prediction changes. In classic distributed physics, avoid pretending that a custom visual timeline supplies server-authoritative movement. In an engine-supported server-authority workflow, follow its actual input, prediction, and resimulation contracts. This note authorizes neither migration nor replacement of the approved movement system.

A predicted visual needs a stable correlation key. Associate the local input sequence with the eventual accepted action identity and the current character generation. Confirmation should reconcile that object, not create an unrelated copy. If rejection occurs, end the provisional action with a readable release and restore only resources it still owns. Never unwind a newer action because an older confirmation arrived late.

## Concrete example: an R6 punch that looks twitchy online

Review the clip offline first at normal speed with a fixed camera and no effects. If the authored shoulder and torso already reverse direction without intent, the defect is animation. If offline motion is stable but network playback snaps, compare the root and visual-body transforms separately. Check whether local prediction, replicated animation, and a procedural pose layer all write to the same joints. An interpolation constant cannot fix two simultaneous owners.

For a delayed hit confirmation, consider a restrained local swing trail followed by a server-confirmed impact cue. The exact cue design is artistic work, but the distinction prevents false contact feedback. Do not add a long pause to every punch just to wait for the network; that can damage responsiveness. Instead, define what may be shown provisionally and which irreversible cues require confirmation. Test rejected hits as carefully as accepted ones.

Historical validation, if already supported, needs an explicit bounded policy. Decide which state is sampled historically, how timestamp claims are constrained, and which current conditions still invalidate an action. Do not accept an arbitrary client timestamp as permission to damage a target in a long-past position. The tradeoff must be judged from attacker and defender views, not only the local player's most flattering recording.

## Failure signatures

- Two impact sounds for one hit: predicted and confirmed cues are not deduplicated.
- Camera snaps while body motion is smooth: camera correction has a different owner or timeline.
- Victim reacts although health is unchanged: provisional feedback is presented as confirmed damage.
- Only remote spectators see a duplicate swing: replication and explicit broadcasts may both start playback.
- Correction after respawn affects the new body: correlation omitted actor generation.

## Acceptance checks and prompting

Use an isolated two-observer scenario with normal latency, delayed confirmation, duplicate delivery, and rejection. Record the accepted action and the visible cue ledger for each observer. One accepted single-hit action must not become two consequences or two main impacts. A rejected action must leave no camera, movement, or effect ownership behind. Preserve the current scoped M1, parry, and X/C/V exceptions rather than importing a blanket control policy from an older note.

Ask Claude to produce an observer table before the patch: what the attacker sees immediately, what the defender sees on admission, what both see on confirmed contact, and what each sees on cancellation. Require evidence from both viewpoints. This is a concrete engineering review that supports animation quality without pretending netcode can supply good poses.

Related: [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Resource lifetimes](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Physics ownership](08%20Assembly%20physics%20and%20ownership%20transitions.md) · [Index](INDEX.md).

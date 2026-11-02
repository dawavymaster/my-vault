---
title: "Review ability footprints and environment openings as one encounter contract"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Review ability footprints and environment openings as one encounter contract

## Primary precedent and scope

The source capsule for [Riot's Icebox revision account](https://playvalorant.com/en-us/news/game-updates/deep-dive-into-icebox-4-04-changes/) is in study 57. Its discussion of geometry and utility coverage supplies a useful production precedent: map dimensions and ability behavior can interact. No Riot measurements or implementation are being copied, and this note does not assume that SMASH has the same utility system.

## Original production problem

An ability can be internally correct yet produce a poor encounter because the environment creates an unintended gap, permanent lockout or misleading boundary. Reviewing the effect alone misses that. Reviewing the room alone misses it too. The joint contract states what the ability changes in this location, what it leaves available, how the player recognizes that state, and what happens when the ability ends.

Keep separate the gameplay region, the visible presentation, collision, and navigation assumptions. A bright ring is not proof of a circular server hit region. A particle edge is not necessarily a collision boundary. A beam that passes in front of a wall may look like an available passage even when it is purely cosmetic. The root research track owns implementation details of non-mesh effects; this study governs the encounter question and evidence needed from that work.

## Worked compatibility matrix

Choose one existing ability only after reading its current contract. Pair it with a narrow opening, a broad opening, a sloped approach, a low ceiling and an edge near a drop. For every pair, record the proposed player expectation and the actual behavior evidence required. Include approach from both sides and expiration while a player is crossing. The matrix is a test plan, not a completed test.

Imagine a hypothetical temporary area effect intended to discourage a direct approach while leaving a longer route. In a broad courtyard it may create the intended choice. In a narrow passage the same footprint may close every route, while its visual softness suggests a safe edge. Do not immediately shrink the effect globally; that could weaken its intended use everywhere else. Compare a local geometry adjustment, an ability-specific placement restriction, and clearer presentation against the preserved character fantasy and current rules.

Now consider the opposite failure: a supposed denial area leaves a tiny safe seam that only one camera angle reveals. A player exploits the seam repeatedly while others report inconsistent damage. The diagnostic packet should include authoritative region information, observed positions, effect presentation and the current map revision. Do not resolve the complaint by intensifying the glow; first determine whether the seam is intended, accidental or merely apparent.

## Cancellation, cleanup and repeated use

Review transitions as well as steady state. An effect can end visually before its gameplay influence ends, or leave an environmental cue behind after cancellation. Repeated overlapping uses can make an opening look closed when it is available. A moving target or changed surface can invalidate an assumed attachment. These are distinct candidate failures requiring event traces and actual playback, not additional decorative research.

A useful ownership table assigns one authority for the gameplay state, one for presentation, and one for restoring ordinary interaction. The names may correspond to the same system, but the obligations remain distinct. Record what happens after death, interruption, map reset and a viewer joining late. Preserve existing scoped stun and grab rules; environmental pressure is not authorization to lengthen control loss.

## Acceptance and efficient prompt

Accept a pairing only for the tested location, state and character profile. A successful flat-ground demonstration cannot stand in for slopes or ceilings. A passing geometry test does not establish readable presentation; a beautiful preview does not establish fair escape. Require a compact discrepancy list and the smallest revision that addresses its cause.

Prompt: Evaluate this ability in the supplied environmental openings. Compare authoritative influence, visible boundary, collision and player expectation. Identify one unintended lockout or seam hypothesis and the evidence needed to confirm it. Review start, overlap, cancellation and cleanup. Preserve approved locomotion, current timing and scoped control-loss rules. Return a location-specific finding rather than claiming the entire ability or map is balanced.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Treat moving doors and changing routes as encounter state](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md), [Keep predicted feedback from becoming duplicate feedback](41%20Keep%20predicted%20feedback%20from%20becoming%20duplicate%20feedback.md), [Sequence angle checks instead of adding arbitrary environmental complexity](57%20Sequence%20angle%20checks%20instead%20of%20adding%20arbitrary%20environmental%20complexity.md)

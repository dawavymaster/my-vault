---
title: Test interruptions as animation state transitions
date: 2026-10-17
tags: [animation, combat, state-machines, quality]
status: researched-production-guidance
implementation: false
---

# Test interruptions as animation state transitions

## Evidence and the question

Why does a polished attack look twitchy when used rapidly in real combat? The source clip may be fine while entry, interruption, and recovery are undefined. This study proposes a transition matrix for realistic player input. It is a test design, not a claim that the current combat system was inspected or that every transition has passed.

Current [AnimationTrack documentation](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) distinguishes Stopped from Ended: complete influence includes the fade-out interval. It also warns about zero-time stops on Motor6Ds with zero MaxVelocity and states that TimePosition changes require a playing track. These are lifecycle details to account for, not instructions to change joint properties blindly. The current [AnimationPriority contract](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority) explains per-joint influence, which makes a transition more than a single Boolean “playing” flag.

## Define the transition vocabulary

Original protocol: describe the action as entry, anticipation, commitment, contact presentation, follow-through, recovery, and released ownership. These are production labels; align them with the actual gameplay state machine rather than creating a competing system. For each state, identify the body joints, equipment, camera contribution, sound, and VFX resources it owns.

Define interruption reasons separately. A player releasing input, a new action being accepted, leaving the ground, landing, losing a target, dying, respawning, or changing character are different events. They may need different visual exits. A generic Stop call can end playback without establishing a sensible next pose or cleaning every associated resource.

State which transitions are allowed by existing gameplay. This note does not authorize new cancels, combo windows, or control restrictions. If a move is currently committed after a particular point, the animation should communicate that contract. If a move can be interrupted, the source performance should have a planned exit. Visual polish must follow approved behavior, not silently redesign it.

## Build a compact but meaningful matrix

Test normal completion first, then choose cases at boundaries where ownership changes. Interrupt just before the strike, immediately after it, during the prop handoff, and during the return to movement. Start a second occurrence during a previous fade. Repeat the input after a failed load. Respawn while a delayed effect callback is pending. Each case targets a distinct lifecycle risk.

Avoid an enormous Cartesian product without priorities. Rank cases by player frequency, severity of failure, and number of systems sharing ownership. A camera-heavy G cinematic deserves different interruption coverage from a short cosmetic jab. The matrix should explain why each case exists. A hundred near-identical tests can miss the one character-replacement case that leaves stale callbacks alive.

For each row, record the expected next state, support foot, visible recovery, remaining resources, and authority outcome. “No errors” is insufficient. The character might remain stuck in a pose without producing a console error. Conversely, a diagnostic warning can be acceptable if the visual fallback and gameplay state are correct and documented.

## Design the visual exit

A transition must resolve the current pose into a valid next performance. If interruption happens during a wide stance, a generic fade to an opposite locomotion phase can create a foot slide. Consider a short authored recovery, a compatible locomotion entry, or a constrained blend policy appropriate to the existing move. Test the result rather than assuming a longer fade is smoother.

Preserve force direction during early exits. A character that has visibly committed forward should not instantly recoil backward because the next idle pose is centered differently. If gameplay permits immediate cancellation, the animation may need a concise redirection gesture. That gesture should communicate the change of intent without extending unauthorized control denial or delaying player responsiveness beyond the existing rules.

For G, the cinematic ownership plan must include restoration when the sequence ends or aborts. For non-G actions, do not borrow anchoring, ragdolling, dragging, or input freezing as convenient transition tools. The protected G-only rule applies even when the restraint is brief or disguised as a “cinematic alignment” helper. Research cannot weaken that boundary.

## Make cleanup idempotent

Proposed engineering principle: ending the same occurrence twice should not damage the next occurrence. Assign an occurrence token and character generation to callbacks. When an old marker or completion signal arrives, it can verify that it still owns the resource before acting. The precise implementation depends on the game, but the ownership check should be visible in the design.

Separate visual fading from logical release. A harmless particle tail may finish after the attack’s gameplay state has ended, while a camera override may need immediate relinquishment. A track can be fading while a new track starts. Record those overlaps deliberately. Do not delay all cleanup until one generic signal if different resources have different safe lifetimes.

## Claude production directive and acceptance

Claude should deliver a transition matrix and one reproducible input sequence for each high-risk failure. Negative prompt: do not judge an animation only from isolated playback; do not stop every active track to repair one action; do not leave old marker handlers attached; do not claim “perfect” because the normal completion path looks good.

Acceptance requires predictable entry, cancellation, recovery, and re-entry for the tested cases, with no stale character references or unauthorized control denial. Review the player’s normal camera, a diagnostic side view, and a remote observer where relevant. Record continuous viewing separately from still sampling and state exactly what was tested. Approved Loco190 locomotion and Theme089/Inked Steel remain intact. This note adds the review framework; it does not certify a runtime implementation or a future Claude-generated animation.

## Related

- [Joint blending matrix](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Stateful track resources](11%20Treat%20animation%20assets%20and%20track%20caches%20as%20stateful%20resources.md)
- [Equipment handoffs](06%20Export%20equipment%20animation%20with%20a%20stable%20joint%20topology.md)
- [Remote observer evidence](03%20Prove%20animation%20replication%20with%20three%20observers.md)
- [Settling deadlines](../../Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
- [Animation quality workflow](../../Production%20Guides/Animation%20quality%20workflow.md)

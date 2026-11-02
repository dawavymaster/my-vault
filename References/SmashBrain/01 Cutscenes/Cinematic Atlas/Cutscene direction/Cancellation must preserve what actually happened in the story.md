---
title: "Cancellation must preserve what actually happened in the story"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Cancellation must preserve what actually happened in the story

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

Technical cleanup is necessary but not sufficient when a cinematic stops early. The fallback also needs to preserve truthful presentation. If the target disappeared before contact, a victory pose or completed prison can imply an outcome that never occurred. If the decisive action already happened, abruptly returning to a neutral pose may erase its consequence. Define recovery by the last valid story and gameplay state, not only by elapsed time.

Create a cancellation table at meaningful boundaries: before commitment, during travel, before contact, after accepted result and during the ending. For each boundary, state what remains true, what must stop and what the player needs to see next. The safest answer may be immediate return to gameplay, a short view of the remaining actor or a restrained release of temporary effects. Avoid a universal black screen that waits indefinitely for missing content.

Separate local presentation ownership from authoritative outcome. A camera fallback cannot decide whether damage occurred. An effect marker cannot manufacture a successful hit. Conversely, cleanup should not undo an accepted game result merely because the decorative finale was interrupted. Record which system supplies the authoritative state and require current-code inspection before implementation.

A failure is an old canceled sequence restoring its camera after a newer sequence has taken control. Another is a delayed charge callback creating a completed dragon after the scene has already returned to gameplay. Test dependency removal at each table boundary, including target removal, character replacement and match exit. The expected result should be specific enough to judge without subjective interpretation: which camera owner remains, which objects stop and which visible outcome is permitted. Deliver the boundary table and a prioritized fallback storyboard. Preserve approved locomotion and UI during recovery, and never use non-G input suppression as a way to hide the transition. These are planned failure cases; none has been executed in this research pass.

## Production evidence and limits

Roblox documents named animation markers and GetMarkerReachedSignal for responding to authored timeline events. [Roblox — Animation events](https://create.roblox.com/docs/animation/events)

Retrieval scope: Current official page text read, including marker creation/detection and parameters. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Late observers should see the current beat rather than replay history](Late%20observers%20should%20see%20the%20current%20beat%20rather%20than%20replay%20history.md) — applies truthful state to late observers.
- [Return to gameplay with an orientation the player can use](Return%20to%20gameplay%20with%20an%20orientation%20the%20player%20can%20use.md) — turns cleanup into an oriented return.
- [Cinematic interruption with a useful fallback shot](../../Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md) — turns each interruption boundary into a specific, truthful fallback shot.

---
title: "Shot exits and interruption need explicit state outcomes"
date: 2026-10-25
type: study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
---

# Shot exits and interruption need explicit state outcomes

## A finished pose is not a finished scene

A cutscene temporarily controls properties that normally belong to gameplay: camera framing, actor presentation, props, effects, audio, and sometimes input. A good-looking final pose does not specify which changes should remain after the scene. If every value is restored blindly, a deliberately opened door might close. If everything is retained, a temporary camera or light treatment might leak into play. The director and engineer need an explicit outcome for each property before authoring the exit.

This is a proposed acceptance method for future authorized work. It does not alter current scripts or assert that Eclipse or Forge implements the same controls as another engine. Epic's documented distinction between retained and restored Sequencer state is used as a comparative design example, not as a callable Roblox API.

## Build a state outcome table

For each controlled property, record the owner before the scene, the temporary owner, the normal-completion outcome, and the interruption outcome. Use actual scene requirements rather than assuming these outcomes match. A cosmetic light can return to its prior state. A story prop can remain where the story places it. A combat target's gameplay result must come from the approved gameplay contract, not from whichever animation frame happened to be last.

Add an authority column. An animation preview may display a target moving, but it should not become the authority for damage, defeat, or a persistent world change. A skip request is particularly revealing: jumping visually to the final pose must not accidentally execute or repeat every gameplay event along the timeline. Conversely, canceling a presentation after an authorized gameplay event may not mean undoing that event. These distinctions require current implementation inspection later.

For the camera, define the receiving state, not just the outgoing shot. Identify the player subject, intended orientation, lens/FOV behavior, and whether a blend is part of the design. If the subject disappears, the fallback must remain meaningful. Do not restore an old object reference without checking that it still represents the current player state. This is an engineering requirement to test, not a verified property of the existing camera controller.

## Author a boundary packet

For every shot transition, save the last intentional outgoing frame, the first intentional incoming frame, and enough motion on each side to understand the transition. Record prop location, actor orientation, support, effect ownership, and the event time. The two stills catch obvious discontinuities; the short surrounding playback catches velocity and cadence problems that matching stills can conceal.

Keep the shot's local time and the scene's global time visible in the review receipt. Moving or trimming a shot can change where events land in the larger scene. A local marker named release is insufficient if its corresponding scene time is unknown. If two shot segments reference the same actor, decide which owns the actor during overlap instead of assuming the software will produce the desired result.

## A proposed interruption matrix

In a later isolated test, interrupt before the main action, during a coupled interaction, after the gameplay event, during the final camera move, and immediately after normal completion. Also test target removal and repeat playback where those states are supported. At each point, inspect camera ownership, input return, actor state, prop state, residual effects, audio tails, and event count.

Do not require every interruption to produce the same pose. Require a valid receiving state. A canceled action might return to an approved movement state; an already completed action might continue a short visual settle without retaining input lock. Any such behavior must respect the latest scoped combat rules, including named exceptions. A cinematic authoring preference cannot silently extend a control lock.

## Failure and acceptance

A one-frame camera flash at exit often indicates disagreement about ownership or restore order. A repeated hit event after replay suggests lifecycle or event-authority trouble. An effect that survives actor deletion suggests ownership was not recorded. A door reverting after a successful scene suggests the persistence decision was omitted or overridden. Diagnose the state outcome before polishing the transition curve.

Accept a boundary only when the actual receiving artifact behaves correctly in normal completion and the required interruption cases. Report untested rows explicitly. No interruption, skip, or state-restoration test was executed in this research batch.

## Source boundary

Epic's versioned 4.27 guide distinguishes retained from restored track state and notes a global restore override. Its current shots guide describes separately editable shots and takes. The state table, boundary packet, and interruption matrix above are original SMASH procedures. Historical engine behavior is not asserted as current Roblox behavior.

## Sources

- [S12 — Epic — Keeping or Restoring Changes Made by Sequencer, 4.27](https://dev.epicgames.com/documentation/unreal-engine/keeping-or-restoring-changes-made-by-sequencer?application_version=4.27)
- [S14 — Epic — Sequences, Shots, and Takes](https://dev.epicgames.com/documentation/en-us/unreal-engine/sequences-shots-and-takes-in-unreal-engine)

Related:

- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/06 Two actor causality before impact spectacle](06%20Two%20actor%20causality%20before%20impact%20spectacle.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/08 Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/10 One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/12 Cutscene and trailer delivery review by actual export](12%20Cutscene%20and%20trailer%20delivery%20review%20by%20actual%20export.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/INDEX](INDEX.md)
- [Rules/Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

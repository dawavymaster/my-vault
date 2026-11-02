---
title: "Forge cue lifecycles and retiming boundaries"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Forge cue lifecycles and retiming boundaries

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## What the sources establish

The official Forge usage page documents client initialization, emission and a returned Finished promise. The curve guide documents normalized curves and distinguishes a property-curve preset from a wider effect preset. Those facts do not prove that the installed editor, exported effect and current game module have identical capabilities. [Usage](https://docs.zilibobi.dev/vfx-forge/module/usage/), [curve editor](https://docs.zilibobi.dev/vfx-forge/tutorial/curve_editor/).

The existing read-only SMASH inspection recorded an EmitModule return containing Finished without Clear. This pass did not inspect the live place again. Preserve that dated boundary until a fresh authorized source comparison establishes otherwise. An upstream declaration, an open pull request or a tutorial is not evidence that Clear, Pause or Resume exists in the current loaded module. [Installed-runtime evidence](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md), [pinned upstream source](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau).

## Use a cue envelope instead of disconnected waits

A cinematic effect has preparation, trigger, active emission, residue and cleanup. Name those intervals explicitly. The preparation phase binds the correct actor and effect revision. The trigger occurs at the authored event. Active emission creates or changes visible elements. Residue may remain after emission has stopped. Cleanup ends ownership and disconnects pending work. A function reporting that emission finished does not by itself prove that every visible particle or delayed callback is gone.

Represent the plan with semantic cues such as left-fist-contact, beam-release or ground-dust-settle. For each cue, record authored frame, FPS, seconds, actor binding, coordinate space, effect revision, expected residue and interruption rule. This table is production data, not a fabricated Eclipse API. Verify one real export from the installed Eclipse version before choosing the adapter. The previous tutorial's VFX event window does not establish direct Forge compatibility.

## Retiming is an edit across departments

Suppose a director extends a charging hold by twelve frames. The release, sound accent, camera move and follow-through may need to shift together, but the internal speed of every particle does not necessarily need to slow down. Distinguish shifting the start from stretching an effect's duration. Distinguish stretching a charge from stretching the explosive release. A global time multiplier can destroy the difference between deliberate anticipation and decisive action.

Keep landmarks rather than only absolute timestamps. The release should remain attached to the visible hand or weapon event; the impact should remain attached to the visible contact; the camera recovery should wait for the intended reaction. When the animation changes, compare those landmarks again at normal speed. Update the cue sheet and effect revision together. Otherwise a stale Forge preset can appear at the old time while the new Eclipse action has already moved past it.

## Cancellation must prevent future work

Stopping visible emission is only part of cancellation. A future delayed callback can start an effect after the scene has ended. A pooled item can be returned and then touched by an old callback. An actor reference can point to a replacement character after respawn. Use a scene-scoped identity in the integration design, and require each deferred action to verify that it still belongs to the current scene before doing anything. This is a proposed engineering contract, not tested code in this pass.

Define whether residue is allowed to finish or must disappear immediately for each interruption type. A user skip may permit a short harmless fade while a scene teardown requires complete owned-object removal. Never call a whole-system deinitialization as a casual substitute for per-scene cleanup. Overlapping players may still use that system. Likewise, do not clear every particle in Workspace because one cinematic ended. Ownership must identify which instances, tasks and camera contributions belong to the interrupted sequence.

## Restart and seeking are separate requirements

Restarting from the beginning can be implemented differently from seeking to a middle frame. A scene that emits particles at time zero may not reconstruct correctly when opened at second ten. If seeking is not supported, say so and use a deterministic restart workflow for review. Do not invent Pause or Resume behavior from an unmerged upstream change. If a future implementation needs those controls, inspect the exact contract and test whether actor transforms, emission timers and residue advance consistently.

The future verification matrix includes normal finish, cancel before trigger, cancel during emission, cancel during residue, immediate replay, two overlapping sequences and a missing actor. Record errors and visible residue after the longest relevant lifetime. Keep gameplay authority separate from these visual checks. Link the results to [prop ownership](05%20Animated%20props%20and%20transform%20ownership.md) and [directed acceptance](09%20Directed%20visual%20acceptance%20and%20production%20prompts.md). The useful research outcome is a precise contract that can be checked, not a claim that reading documentation has already made the system reliable.

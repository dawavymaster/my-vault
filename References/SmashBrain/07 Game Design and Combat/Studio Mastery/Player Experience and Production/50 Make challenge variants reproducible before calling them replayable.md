---
title: "Make challenge variants reproducible before calling them replayable"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Make challenge variants reproducible before calling them replayable

## Primary anchor

Frictional's October 2023 Bunker update lists custom settings, altered resource and save constraints, randomized elements and a training area. Its patch record also documents fixes to state persistence, transitions and presentation. The main announcement and patch list were read. No mode, trailer or client was played; the record establishes historical changes, not their present correctness or effect on retention. [Official update](https://frictionalgames.com/2023-10-amnesia-the-bunker-halloween-update-launch/).

## Original production distinction

A challenge variant changes the decision problem. A random variant changes some inputs. Neither automatically creates meaningful replay value. Before comparing variants, preserve enough configuration to know what was actually experienced. Otherwise a designer may attribute difficulty to enemy behavior when the resource distribution or save policy changed too.

Define a scenario receipt with build revision, mode, relevant options, starting resources, known random seed if the implementation exposes one, party composition and device context. Mark unavailable fields unknown. A seed alone is not a full replay guarantee: changed code, timing, player actions or external state may alter outcomes. This document proposes a receipt format and does not assert determinism in Roblox or another game.

## A hypothetical horror variant exercise

Start with a baseline route containing a resource decision and a safe return opportunity. Create one variant that changes resource availability and another that changes the safety of pausing. Keep unrelated variables stable as far as the prototype permits. Ask what decision each variant is intended to create. “Harder” is insufficient: is the player planning farther ahead, choosing a riskier route or deciding when to stop and recover?

Then combine the variants. A resource constraint that was interesting alone may become tedious when the player cannot inspect inventory safely. A save constraint can make failure more costly without making the underlying choices richer. Review the combined experience for comprehension, recoverability and desired tension. No real player response is assumed.

Include an early-exit case. If the player needs to stop, distinguish an intentional in-world risk from an unnecessary real-world penalty. A proposed challenge mode should state what it changes and let the player make an informed choice. Do not use uncertainty about saving or lost progress as an engagement tactic.

## Training and comparison

A practice environment should isolate the skill the variant tests while retaining the relevant cue and consequence relationships. If training removes every source of uncertainty, success there may not transfer. If it repeats the full punishment cost, it may discourage useful experimentation. The correct compromise requires observing learning and transfer, not copying a famous game's mode labels.

For SMASH, this applies to optional private challenge scenarios or future PvE experiments, not unauthorized edits to competitive timings. Keep approved movement, R6 structure and current stun/grab exceptions. A test variant that changes a hero's recovery is a rule change and must not be smuggled into a content experiment.

## Release and regression cases

Configuration testing should include entering a mode, retrying, returning to a menu, reconnecting where supported and loading an existing save if applicable. A mode can look correct at entry yet retain a previous option after restart. A difficulty label can update while behavior does not. These are candidate failure cases, not findings about the live game.

Distinguish authored randomization from broken persistence. An item relocating because a new run intentionally regenerated it is different from an item unexpectedly changing during an intended continuation. The receipt should state which boundary permits regeneration. That gives QA a concrete expectation instead of an argument about whether unpredictability is atmospheric.

## Acceptance and Claude prompt

Pass a proposed variant when its intended decision, changed variables, continuation policy and comparison cases are explicit. Fail it when replayability is inferred from option count, when several variables move without documentation, or when a random result cannot be attributed to a versioned scenario. Retention remains a separate future question requiring appropriate evidence.

Prompt: “Design two bounded challenge variants from this baseline. Explain the new decision, record all changed variables and identify interactions when combined. Provide a scenario receipt and restart/continuation cases. Do not invent seeds, measured difficulty or player enjoyment. Preserve the approved competitive rules.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md), [Separate challenge dimensions before changing the difficulty ramp](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md), [Make a setback preserve a useful next decision](30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md), [Expose the mastery loop inside ordinary play](51%20Expose%20the%20mastery%20loop%20inside%20ordinary%20play.md)

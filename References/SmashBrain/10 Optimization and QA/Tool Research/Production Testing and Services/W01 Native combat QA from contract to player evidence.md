---
title: "Native combat QA from contract to player evidence"
date: 2026-10-24
tags: [tool-research, production, workflow]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Native combat QA from contract to player evidence

## Purpose and evidence boundary

This is an original proposed workflow, not a tested project implementation. The candidate notes establish the documented roles of TestEZ, MicroProfiler and issue tools. They do not establish that any of them are installed, configured or sufficient by themselves. The aim is to make a defect travel from a precise report to a verified repair without losing the player’s experience along the way.

Start with a report such as “the second punch jitters and the enemy cannot escape.” That sentence contains at least two possible failures. The visible twitch could come from conflicting animation ownership, discontinuous root movement, camera behavior or frame-time spikes. The escape problem could involve the approved state rules, repeated hit registration or alternating attackers. Do not convert the whole report into a generic smoothing task.

## A staged investigation

First retrieve the current character and system packet, relevant rule dates and actual source. Preserve BZ1 default locomotion and unchanged fliers. Use the newer scoped combat rules: M1 hitstun 0.3 seconds, parry stun 0.35 seconds, brief X/C/V grab freezes capped at 0.35 seconds, fourth-hit finisher and no endless alternating-attacker lock. These are project constraints, not universal recommendations for other games.

Second establish a repeatable native scenario. Record character, rig, attack sequence, number of clients, input mode, build and observer camera. Capture normal-speed motion and the exact failure interval. If the camera is moving, add a controlled comparison so camera jitter is not mistaken for limb motion. For an R6 rig, preserve rigid limb assumptions rather than proposing nonexistent knee controls.

Third isolate the decision logic that can be tested independently. A duplicate hit request should not silently become two accepted outcomes. A control state should expire according to its approved contract. Use a suitable current harness; TestEZ is archived upstream and should be retained only as an owned, verified legacy dependency rather than adopted by default. Logic tests do not reproduce real network timing or visual blending. Label simulated dependencies explicitly.

Fourth inspect the native presentation and performance evidence. Use a profiler capture only when timing is a plausible cause, and match conditions across comparisons. Examine active animation ownership and transitions through an authorized native route rather than assuming the imported clip alone controls the result. An elegant source animation can still be interrupted by runtime state changes.

## Repair and acceptance

Change one suspected cause at a time when feasible. Keep a record of the old failure, the proposed mechanism and the discriminating result. Acceptance requires the intended attack to read clearly, the defender to regain control according to the current rules and the issue to stay fixed in the multi-attacker case. A clean unit suite without native playback leaves the visual portion unverified.

Use an issue system only to preserve this evidence and ownership. A ticket should link the relevant clip interval, tested build and remaining limitations. Closing it is an administrative consequence of verification, not verification itself. For another genre, replace the combat contract with the relevant action: an FPS reload cancel, a horror interaction interruption or a racing recovery state.

**Claude review prompt:** Split the report into independently testable failures. Retrieve current rules and source, build the smallest reproduction and identify which evidence belongs to logic, native motion, networking and performance. Repair only the demonstrated cause, then review the delivered result under the same conditions.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Linear MCP for evidence-based issue triage](C07%20Linear%20MCP%20for%20evidence-based%20issue%20triage.md), [Roblox MicroProfiler for native performance evidence](C10%20Roblox%20MicroProfiler%20for%20native%20performance%20evidence.md), [TestEZ for focused Roblox logic contracts](C15%20TestEZ%20for%20focused%20Roblox%20logic%20contracts.md), [Selene for Roblox-aware static diagnostics](C16%20Selene%20for%20Roblox-aware%20static%20diagnostics.md)

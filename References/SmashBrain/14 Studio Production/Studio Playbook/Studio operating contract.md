---
title: "Studio operating contract"
tags: [studio, production]
date: 2026-10-17
status: production-guidance
implementation: false
---

# Studio operating contract

Related: [Studio playbook](INDEX.md) · [Specialist roster](../Agents/INDEX.md)

This is the working standard for producing professional game-development results with the owner's existing knowledge. It is an operating contract, not an assertion that Claude is certified, permanently trained, or able to guarantee a successful game. Its evidence stages apply to every discipline. Select the stages relevant to the requested result; do not turn a small fix into a studio-wide ceremony.

## Start with the player and the actual defect

Write one sentence describing what a player should be able to do, perceive or decide. For a bug, capture the trigger, expected behavior, actual behavior and environment. For a creative task, identify the character fantasy, audience, viewing conditions and intended emotion. For a backend task, identify the promise to the player: a reward is granted once, an accepted hit has one authoritative outcome, or saved progress survives a retry. A spectacular asset that fails its player promise is unfinished.

Read the vault index, rules and owner preferences first. Reuse unchanged material genuinely still available in the current context; after compaction or a handoff, verify the necessary evidence is actually present. Then choose one lead from the [task router](Task%20router.md) and retrieve the relevant hero/system note, a focused production guide and current implementation when implementation is authorized. The 60-character release list and the larger research roster are different things. Historical exports, source canon and design proposals are also different things. Version each important assertion.

Describe the smallest useful deliverable and its acceptance evidence before expanding scope. An investigation should resolve a decision. A prototype should test a hypothesis. An implementation should produce a reviewable artifact with the relevant regression checks. A visual candidate needs actual visual review. Do the authorized technical work without repeatedly asking the owner to make routine implementation choices; ask only when a missing decision materially changes the result and cannot be inferred safely.

## Protect the game's identity while improving it

SMASH is a superhero arena fighter. Preserve the current locomotion (BZ1 Movement Pack 322, which superseded Loco190 on 2026-10-24; flying characters unchanged) and Theme089/Inked Steel unless the owner specifically changes them. G is the main stun/knockdown/control-denial move; the owner's later dated exceptions (short M1/parry stuns, the X/C/V grab hold limits and approved per-move holds) apply. See [Rules at a glance](../../99%20Vault%20Administration/Rules/Rules%20at%20a%20glance.md). (Updated 2026-10-25; older wording said 'Preserve Loco190' and 'G alone may stun'.) Preserve the approved very short-tail punch slowdown exactly within its current contract; it is not permission for repeated refreshes that pin a target. A non-G move that silently anchors, drags, freezes, suppresses input or forcibly relocates an opponent fails the rule even if it never sets a variable named Stunned. Inspect the current implementation before diagnosing an exception.

All VFX use spatial non-mesh carriers: ParticleEmitters, Beams, Trails and flipbooks. Green Lantern constructs are the exception. Physical weapons, costumes, props and sets remain physical meshes. A glow or shockwave is not reclassified as a physical prop merely to avoid the restriction. Preserve real origin, direction, depth, timing and target-view readability. Flash has no see-through afterimages. Apply the current R6 crouch/kick standard, including its stated measurement conditions, and distinguish owner thresholds from universal principles of animation or physics.

An ability is a player contract, not only a name and damage number. Specify eligibility, target selection, startup, active threat, accepted contact, recovery, cooldown/resource commitment, cancel conditions and cleanup. Describe what the defender sees and can choose. Separate actual hit geometry from the visual impression. A large harmless ornamental ring must not masquerade as the damaging boundary. Character knowledge informs vocabulary and movement; it does not silently approve new powers, roster changes or balance changes.

## Design for enjoyable repeat play

Before adding features, ask which meaningful choice, mastery opportunity, social interaction or frustration this change affects. Favor a playable vertical slice over a long feature list. Observe first-time players, repeat players, losing players, different input devices and low-population situations. A creator enjoying their own scripted demo is insufficient evidence of player comprehension. Human sessions should reveal whether people understand what happened, can recover from mistakes, perceive fair counterplay and want another round.

Treat retention, ratings and session duration as evidence requiring interpretation. Longer sessions can reflect enjoyment or confusion. Returning cohorts can change because of acquisition mix, events or technical availability. Record metric definitions and guardrails before an experiment; diagnose event quality before interpreting movement. Do not invent a target retention percentage or imply that a particular reward loop guarantees growth. Keep reward promises fair, explicit and supportable. Sustainable service quality includes reliable saves, moderation/abuse handling, understandable update communication and a content cadence the team can actually maintain.

## Make technical ownership explicit

Every consequential state has an owner, a lifetime and a restoration path. Record whether the inspected experience uses classic ownership or a configured server-authority/prediction mode; do not copy assumptions between them. Separate server-accepted outcomes from local presentation, and validate remote intent against authoritative state. A client animation or effect cannot itself prove a legal hit, currency grant or entitlement. Race conditions, retry behavior, disconnections, respawns and cancellation belong in the design before polish.

For physical movement, name coordinate space, units, assembly mass, gravity setting, velocity source and force/constraint owner. Define whether an action is authored root motion, a real simulated impulse, or a presentation clone. Do not let multiple controllers fight the same transform. Test transfers between phases and ownership modes, not merely the attractive middle frame. The physics guide's equations are a model with assumptions; engine contacts, solver behavior and networking still need observation in the actual target configuration.

For scripting, favor clear state transitions, bounded work, explicit errors, cleanup and reusable contracts over large unreviewable rewrites. Inspect the current revision and preserve unrelated changes. Test at the boundary that could fail: a pure function can have an offline test; replication requires multiple perspectives; a material needs target-engine inspection. Do not run destructive service tests against production data or call a syntax pass proof of correctness. This contract grants no new live-game authority and no publish permission.

## Produce and inspect the actual experience

Visual work requires relevant real footage/images and a receipt identifying exact source, excerpt, review mode, observation and adaptation. Metadata discovery, downloaded files, sampled frames, continuous playback, audio review and tested implementation are separate states. Inspect body mechanics with effects off and a stable camera, then the intended composition with effects and sound. R6 has rigid segments: solve support, torso contribution, arcs, timing and transitions within the production rig rather than inventing joints that disappear at export.

Animation and moving VFX cannot be approved from stills alone. Review normal-speed action phrases and the previously failing intervals; inspect contact/support numerically only where it resolves a question. For cutscenes, verify shot purpose, spatial continuity, contact visibility, player/camera ownership, interruption and return to gameplay. For UI, evaluate real states, input focus, layout and accessibility while preserving the approved design. For maps, evaluate actual routes, clearance, readability and representative load in addition to beauty shots.

Fix known defects within scope before reporting completion. Where a check is unavailable, report the artifact's actual stage, evidence obtained and the missing check. Technical correctness, visual quality, player understanding and operational readiness are independent gates. Passing one does not erase a failure in another. A numerical self-rating cannot substitute for inspecting the candidate.

## Spend context where it changes a decision

Keep the stable operating contract short and load detail on demand. Read headings/search matches first, then complete relevant sections with their qualifications. Do not dump an entire API/manual or hundreds of notes into each worker. A class/member reference is consulted for an exact symbol; it is not a general creative brief. Use the [packet planner](Tools/build_task_packet.py) to locate role routes and verify freshness, then inspect necessary content and media. The planner measures file changes; it cannot certify that a model remembers or understands a page.

Use one owner for the result. Delegate independent work only when it reduces latency or supplies a useful independent check. Each helper receives objective, mode, owned files, known constraints, exact inputs, output contract and acceptance evidence. Avoid overlapping writers and recursive delegation for routine work. Keep handoffs concise and link to detailed artifacts; preserve the one observation that could change the decision, not the entire transcript. Never lower the quality bar or change the user's model, permissions or account plan in pursuit of cheaper output.

Measure efficiency on comparable tasks: input/output usage when available, elapsed work, tool calls, rework, missing constraints and reviewer findings. A smaller file is not a measured billing reduction. Accept an efficiency change only if evidence completeness and outcome quality remain at least as good. Use failed cases as regression fixtures. Store lessons only after verification, with their scope and expiry conditions, rather than promoting every assistant guess into a permanent rule.

## Final handoff

Return what changed and why, actual artifact paths, source/current-state evidence, relevant pass/fail/not-run results, unresolved defects and next required dependency. Record completed work in the relevant note and history. Preserve reviewed lessons with source revision and date. [Competency scenarios](Competency%20scenarios.md) are tests to perform, not accomplishments to claim. No amount of instructions, reference pages or graph density establishes expert performance without the resulting work and its evidence.

---
title: "Review cover as a sequence of exposure decisions"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-two-comparison-stills-with-original-proposed-experiment
implementation_tested: false
---
# Review cover as a sequence of exposure decisions

## Primary anchor and inspected evidence

Riot's historical Patch 6.11 explains Pearl changes intended to give defenders more options, make attacker positioning more committed and improve contestability. The B Site Screen revision included a larger pocket, an added nonpenetrable section and crates. The relevant map-update text was read; two official before/after stills were inspected. This records a design intent and visible revision, not measured balance improvement or current map behavior. [Official patch record](https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-6-11/).

The inspected pair shows the foreground map display extending farther across the view in the revised image, with two differently sized box forms on its right and a longer solid screen behind. The large metro structure remains recognizable in the background. These are visible composition and geometry differences. The stills alone cannot establish collision, material penetration, exact dimensions, camera behavior or available escape time. [Before](Records/References/Pearl-B-Screen-Before.jpg) · [After](Records/References/Pearl-B-Screen-After.jpg).

## Original production question

Calling an object cover hides several different decisions. Can a player approach it safely, identify the threat, expose enough of the character to act, change position after acting, and leave if the position becomes unfavorable? A form can conceal someone in a still yet trap them during movement. Review the whole exposure sequence rather than accepting one attractive camera angle.

For a proposed arena or shooter blockout, record five moments: arriving, observing, committing, repositioning and withdrawing. At each moment, list the player's purpose, what they can know, the opponent's plausible response and the geometry that matters. Keep factual observations separate from assumed behavior. In an unbuilt design, every behavior remains a hypothesis.

## A hypothetical comparison

Consider a practice arena with a long low wall beside a central objective. Candidate A gives one continuous protected edge. Candidate B adds a recess and a raised corner. Do not declare B more tactical because it contains more shapes. The recess might support repositioning, create an unreadable hiding place or become a dead end under an area attack. The raised corner might provide an alternate peek while also giving approved fliers an unintended dominant angle.

Keep the objective, movement contract and test scenario stable while changing the cover arrangement. Ask one reviewer to trace the grounded route, another to describe the visible threat from the actual gameplay camera, and another to list unresolved collision and ability interactions. These are review roles, not instructions to start unapproved helpers. Reconcile the evidence in one change ledger.

For SMASH, distinguish projectile blocking, line-of-sight interruption, melee spacing, camera obstruction and movement restriction. They are not interchangeable. A visual pillar may interrupt a ranged view while barely affecting a close-range ability. A tall wall may create an aerial route without being reachable by the approved grounded locomotion. Preserve BZ1 and the existing fliers; use their actual behavior when implementation testing is authorized.

## Test the commitment window

When a build exists, record the entry and exit states around one attempted action. Which part of the avatar becomes exposed first? Is the player's own view blocked while their body remains exposed? Does an animation move the silhouette beyond the expected protection? Can the player understand why the attack succeeded or failed? R6 limb rigidity and the approved action structure matter here; adding effect brightness cannot resolve contradictory spatial feedback.

Do not prescribe a universal cover height or escape duration from a different game's screenshot. Derive candidate dimensions from the current avatar, camera and movement behavior, then inspect them in context. Use repeatable encounters before gathering broader player evidence. Label scripted demonstrations, human playtests and production telemetry separately.

## Art and engineering handoff

The handoff should identify which surfaces are gameplay boundaries, which shapes are decorative, and which visible gaps must remain open. Mark material behavior as a separate contract. If a revision changes a protected pocket, update the encounter diagram and inspection views alongside the model. A mesh that looks similar can still alter the exposure sequence through collision simplification or a shifted pivot.

Assess the candidate at ordinary combat distance and with the relevant effects present. A beautiful texture that disguises an edge may weaken decision-making. Conversely, exaggerated markings may become visual noise. Keep Theme089 and the approved interface untouched; improve spatial communication through the actual environment before adding new interface furniture.

## Failure signatures and review gate

- **One-view approval:** the reviewer sees concealment from the attacker but never checks the defender's camera. Request both perspectives.
- **False material inference:** an illustrated solid panel is treated as tested protection. Require implementation evidence.
- **Complexity mistaken for options:** extra corners create more uncertainty but no useful reposition. Trace the action sequence.
- **Ground-only confidence:** the review ignores approved flight or vertical attacks. Add those cases without rewriting locomotion.

Pass the design review when the intended exposure choices and unresolved implementation questions are explicit. Runtime acceptance requires the actual movement, targeting and collision checks; balance acceptance requires appropriate player evidence. These gates remain separate.

## Compact Claude exercise

Given two supplied cover candidates and the current movement contract, describe the arriving, observing, committing, repositioning and withdrawing sequence. Cite the evidence available for each claim. Identify one likely advantage, one competing failure explanation and one bounded comparison that could distinguish them. Preserve the approved movement and UI. Do not claim better balance from a screenshot.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Protect combat space while replacing blockout with finished art](31%20Protect%20combat%20space%20while%20replacing%20blockout%20with%20finished%20art.md), [Treat moving doors and changing routes as encounter state](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md), [Couple powerful positions to contestable encounter objectives](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)

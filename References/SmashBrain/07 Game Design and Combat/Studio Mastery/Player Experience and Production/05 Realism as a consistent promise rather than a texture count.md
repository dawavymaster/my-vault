---
title: "Realism as a consistent promise rather than a texture count"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Realism as a consistent promise rather than a texture count

## Primary anchor

The world-consistency section of Thomas Grip’s [horror-design essay](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html) describes how an exposed behavioral contradiction can break belief in a world. This note extends that narrow observation into an original review method for realistic environments and simulations. It does not claim that the source prescribes these Roblox procedures or that any new map was built.

## Original production experiment

Create a promise table for a small environment. Each row contains a visible affordance, the expectation it creates and the actual supported behavior. A waist-high barrier invites a different expectation from a sealed wall. A flexible hanging object implies motion. A door with a handle and an illuminated access panel suggests an interaction, while a distant facade may function as scenery. The purpose is not to make everything interactive; it is to make the distinction coherent.

Choose one hypothetical realistic training yard. Include a ramp, a short stair, a narrow doorway, a wet-looking floor patch and a movable prop. Ask reviewers to predict movement and interaction before testing them. Then compare predictions with the delivered behavior. If the floor visually promises low traction but behaves exactly like dry concrete, decide whether that is a harmless art convention, a misleading gameplay cue or an unnecessary simulation obligation. Document the choice rather than adding physics indiscriminately.

## Selective fidelity

Rank details by their effect on decisions. Collision continuity, camera clearance, contact surfaces and readable route boundaries may matter more than tiny surface scratches during movement. Close inspection reverses some priorities: a hero prop shown in a cinematic may need accurate proportions and material transitions. A single global label such as “realistic” does not tell the artist which view or interaction is decisive.

Build a viewing contract: normal gameplay distance, close presentation view and worst-case camera angle. For each, identify the features that carry the intended material or structure. Review the same asset under representative lighting rather than only its flattering render. If a shape reads correctly only when bloom hides it, the modeling and presentation problems remain unresolved.

For a proposed SMASH skin review, preserve blocky R6 bodies while assessing added suit pieces. Bulky shells can distort the intended silhouette even when they contain many polygons. Seams, shaded fabric and material transitions should explain construction without covering the character in unrelated detail. Hair must remain a verified catalog/UGC choice; this research cannot authorize modeled hair to solve a likeness problem.

## Physics and performance checks

Do not infer physical correctness from a visual render. A convincing heavy object still needs deliberate mass, movement and contact behavior when interaction is in scope. Equally, physical complexity should not be increased solely because the model looks expensive. Decide which objects are decorative, which affect navigation and which enter simulation. That classification reduces ambiguous behavior and makes performance testing meaningful.

Measure cost in representative scenes. An isolated prop test cannot establish that a crowded map will perform well. Record visible instance density, camera route and relevant state. If a lower-detail version is proposed, compare whether it preserves the silhouette and affordance at the intended distance, not merely whether a numerical budget fell.

## Acceptance and Claude prompt

Pass when important visual promises agree with supported behavior and the object reads at its intended viewing conditions. Fail on false doorways, snagging collision, inconsistent step response or a skin whose detail destroys reference proportions. Keep aesthetic, interaction and performance findings separate so one passing dimension does not conceal another failure.

**Prompt:** “Audit this environment or asset by the expectations it creates. Build a visible-promise versus supported-behavior table, choose decisive viewing conditions and identify the highest-value fidelity gaps. Preserve project body and hair rules. Require actual runtime evidence for physics claims and comparable views for visual acceptance.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Budget uncertainty in horror without hiding the controls](04%20Budget%20uncertainty%20in%20horror%20without%20hiding%20the%20controls.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)

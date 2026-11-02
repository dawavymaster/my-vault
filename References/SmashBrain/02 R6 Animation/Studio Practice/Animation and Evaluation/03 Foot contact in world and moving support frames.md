---
title: "Foot contact in world and moving support frames"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Foot contact in world and moving support frames

Related: [Track index](INDEX.md) · [Evidence contract](../../../../Blender/SmashProductionToolkit/docs/EVIDENCE-CONTRACT.md) · [Two actor contact](../Animation%20Studio%20Methods/05%20Two-actor%20contact%20and%20target%20contracts.md)

The first question in a sliding-foot complaint is what the foot is supposed to be stationary relative to. A foot planted on the ground, on a moving platform and against a rotating opponent have different reference frames. Measuring all three in world coordinates can reject correct motion. Measuring everything in the root frame can accept a character sliding across the ground. The support ledger must name the intended relationship before any metric is used.

## Evaluated witnesses

The local Blender evaluator accepts an object or armature/bone plus a local witness point. It samples the evaluated dependency graph so that parents and constraints participate. It then measures the witness against its first sampled position in either world space or a declared support's rigid frame. `reference_length` provides a meaningful normalization in scene units. The report records every sampled point and the worst interval rather than returning an unexplained score.

The moving-platform fixture demonstrates the distinction. A witness attached to a translating support has zero relative drift and passes its declared window. A second witness slides 0.3 scene units across that support and fails. A scaled and rotated support initially exposed a review concern: using its full inverse transform would shrink measured distance by the support scale. The implementation now strips support scale for the measurement and rejects mirrored/sheared support frames. The 10-times-scaled, rotated fixture still reports approximately 0.3 scene units of drift. This is a tested diagnostic correction, not a claim that a real hero's footwork has been fixed.

## R6 adaptation

R6 has rigid legs. The support plan therefore has to be resolved through root, hip/leg placement and torso staging, rather than copying a knee solver from a cinematic human rig. A rigid foot can pivot around a toe, settle from an edge or release into a step. Those are different phases. A whole-sole lock throughout a deliberate turn can create an impossible constraint, while tracking only the ankle may miss the toe visibly skating.

Use a toe, heel or corner witness appropriate to each phase. For a fully planted interval, two or more witnesses can expose a rotating sole. For a deliberate toe pivot, one stationary toe and a moving heel can be correct. Split the ledger at the release. Do not let the script choose the easiest point after seeing the result. The choice is part of the authored intent and must be recorded before review.

## What drift cannot prove

A stationary point can be below the floor, attached to the wrong bone or located outside the visible foot. A zero result does not prove force, balance, friction or ground penetration is correct. It also says nothing about unsampled frames. A one-frame contact interval now reports insufficient samples instead of passing. Very brief excursions require denser sampling and actual motion review. A hand gripping a moving weapon needs a grip-relative test and visible finger/prop alignment; an ankle metric cannot substitute for that relationship.

Thresholds belong to the shot and scale. The regression fixture's 0.01 and 0.1 ratios were chosen to expose known defects; they are not studio or Roblox standards. A close-up may reveal errors that disappear at gameplay distance, and a deliberate anime smear may temporarily violate literal contact geometry. Explain those artistic exceptions explicitly rather than treating every exception as permission to ignore all contact problems.

## Production drill

Create an isolated short action with a stable plant, a pivot and a release. Annotate the visible sole and expected support frames, then inspect front and side views at normal speed. Run the diagnostic on each phase. If the numbers and the view disagree, inspect point placement, root ownership, support scaling and frame conventions before editing the animation. Return the ledger, the failed interval, the corrected take and the remaining visual checks. Preserve the current BZ1-based locomotion and flying behavior; a lab exercise is not permission to replace them.

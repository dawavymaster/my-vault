---
title: "Testing the review tools before trusting them"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Testing the review tools before trusting them

Related: [Track index](INDEX.md) · [Test runner](../../../../Blender/SmashProductionToolkit/tests/run_regression.py) · [Trustworthy gates](../../../10%20Optimization%20and%20QA/Studio%20Practice/Engineering%20and%20Reliability/09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md)

A review tool can produce false confidence more efficiently than a human. It may measure a convenient coordinate system, overwrite one frame with another, accept an unrelated image or declare a single observation sufficient. Because Claude can reuse a script repeatedly, these errors deserve explicit counterexamples. This note records the implemented lab and its boundaries so future work does not confuse a green report with finished art.

## The actual suite

The recorded run at `regression-20261025T040354Z` passed twenty-one checks in Blender 4.4.3 and the installed standalone Python. The suite creates its own isolated scenes; it does not load a user's production character. It exercises a moving support, known sliding point, scaled/rotated support, evaluated bone witness, smooth turn, injected twitch and evaluated mesh counts. It also checks insufficient samples, missing objects, nonfinite tolerance and malformed witness points.

For reference evaluation, it renders a known prop through three fixed cameras. The intentionally wrong proportions reduce overlap and the restored fixture matches. It checks image-bound camera receipts, duplicate view IDs, blank masks, different canvas sizes, an unrelated image trying to reuse a receipt, a changed lens and a known three-four-five landmark distance. Visual/runtime acceptance remains unresolved in the report even when numerical checks pass. That separation is itself tested.

## Defects caught during review

An independent code review identified the support-scale problem, rounded fractional frame filenames, insufficient single-frame evidence and camera receipts that were not yet tied to output images. Those were real weaknesses in the first implementation. The revised tools measure in a rigid support frame, use sequence-based unique filenames, reject duplicate view identifiers, bind receipts to image hashes and label one-sample contact evidence insufficient. Input validation rejects invalid tolerances/points and bounded invalid capture settings. The renderer excludes unselected objects, including collection instances, in its disposable scene.

Not every possible edge case is covered by the initial twenty-one checks. Arbitrary animated constraint stacks, complex nonuniform parent shear, all Blender action-slot arrangements, production image segmentation and actual game import remain future tests. The code rejects some unsupported states rather than pretending to interpret them. When a production failure reveals a missing case, add a small reproducer and retain it as a regression. Do not inflate the suite with tests that merely repeat implementation lines.

## Why provenance is part of correctness

The evaluator records source/config/script hashes. The renderer records source and image identity as well as camera settings. A comparison should refer to those artifacts, not whichever file currently has the same friendly name. If the artist changes the model after capturing it, the old images are evidence for the old version. If a reviewer changes a segmentation mask, that new mask needs its own provenance and interpretation.

Reports must state the stage: evaluated samples, rendered stills, visual inspection, continuous playback, export comparison or runtime test. A process exit code says the script ran. A saved image says a renderer produced pixels. A viewed still can establish visible structure. None of those proves a cutscene plays well in the game. The failure ledger should retain unavailable checks rather than silently treating them as successes.

## Claude acceptance drill

Ask Claude to run the included suite, read its evidence contract and explain two conditions under which a passing result would still be inadequate. Then give it a new production candidate and require a task-specific packet. If it copies the fixture's threshold and declares the hero perfect, it has failed the reasoning exercise despite executing Python correctly. A strong response chooses witnesses and tolerances from the action, opens the actual output, identifies the unmeasured quality dimensions and continues to the relevant visual or runtime checks.

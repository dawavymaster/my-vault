---
title: "Blender artifact identity and review gates"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Blender artifact identity and review gates

## Evidence and scope

Guy Kisel's **Running an Automated Test Pipeline for the League Client Update** (Riot Games, 2016-10-25) describes testing a candidate component against a known-good manifest, progressively broader checks, and keeping tests close to the feature they cover. Its tooling is historical and specific to that client. [Primary article](https://www.riotgames.com/en/news/running-automated-test-pipeline-league-client-update).

Review mode: article body read. This note adapts the candidate-identity principle to SMASH's Blender and Roblox content workflow. No Blender scene, export, importer, Eclipse animation, or live game was changed or tested in this study.

## Original SMASH adaptation: a preview must identify what it proves

A beautiful screenshot is weak production evidence if nobody can identify the scene, action, camera, frame, materials, and export that produced it. Create a compact artifact receipt for each candidate. Include a stable candidate ID, source file hash, relevant application version, scene and action names, frame range and rate, rig identity, reference IDs, output files, and review status. Include export options and any preprocessing that changes transforms or topology.

Do not treat “latest” as an identity. A preview can remain on disk after the source changes, or a render can finish after a newer request has already started. Keep versioned outputs and explicitly select the candidate under review. The receipt should point to the chosen output, and the review should point back to the receipt. This creates a short evidence chain that Claude can retrieve without reading every failed experiment.

Record what the reference comparison controls. If the reference is perspective artwork and the model is an orthographic turntable, explain that the comparison tests silhouette or proportions rather than pixel equality. Match camera angle, pose, crop, and lighting when making a stronger similarity claim. Mark obscured or unseen surfaces as design inference; they cannot honestly be described as exact reconstruction.

## Concrete gate sequence for a hero prop and animation

First, check source integrity: the file opens, the intended objects and action exist, and dependencies resolve. Second, check authored shape: compare front, side, and three-quarter silhouettes, prominent landmarks, and scale against selected references. Third, check motion: review contact, support changes, arcs, anticipation, recovery, and the effect of the real R6 joint structure. Fourth, check export/import parity: compare the delivered result with the authored candidate at the same key moments.

Finally, review runtime integration separately for authority, cancellation, performance, and the approved movement system. Do not let a Blender render imply those runtime checks passed. Conversely, a technically valid import does not establish that the design resembles the reference or that its animation feels good. These are different gates with different evidence.

For an R6 punch, require a normal-speed clip with no camera shake or VFX, a fixed-camera contact sheet, and a short explanation of planted versus moving support. If the animation is twitchy, compare consecutive evaluated poses around the first unwanted reversal. More keyframes are not automatically an improvement. Make the next revision answer one specific observed defect, such as a premature root rise or an unexplained shoulder reversal.

## Failure signatures and rollback

An accepted screenshot with a mismatched file hash indicates stale evidence. A correct source and incorrect import indicate a pipeline transformation problem. A correct import and unstable runtime indicate integration or playback ownership. A model that resembles one view but fails others indicates overfitting to a single projection. A reviewer who cannot reproduce the view lacks enough receipt information.

Retain the last accepted candidate and its receipt before promoting a replacement. Rollback should restore a compatible set of model, textures, action, and definitions, not only one file from that set. If a later candidate changes interfaces or data formats, document the compatibility boundary. This is a reversible workflow proposal, not permission to publish or overwrite approved assets.

## Claude handoff with lower context cost

Ask Claude for the current receipt, the three strongest relevant references, the current defect list, and the next review gate. Require an explicit comparison: observed defect, proposed change, evidence that would confirm it, and possible regression. Load broad research only when the defect needs it. The vault is a retrieval system supporting skilled work; it does not automatically retrain a model or guarantee expert output.

Related: [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Test gates](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Index](INDEX.md).

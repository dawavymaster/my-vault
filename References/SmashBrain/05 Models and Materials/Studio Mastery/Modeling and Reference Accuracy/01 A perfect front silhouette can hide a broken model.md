---
title: A perfect front silhouette can hide a broken model
tags: [research, blender, modeling, reference, tested-fixture]
date: 2026-10-25
---
# A perfect front silhouette can hide a broken model

## Actual controlled evidence

An original synthetic hammer-shaped fixture was created in a disposable background Blender 4.4.3 process. It contains a rectangular head, handle and collar. The reference head is 1.2 Blender units deep. The deliberately bad candidate is only 0.15 units deep, with the same front width and height. Both were rendered through the same three saved orthographic cameras. No production model, live Blender scene, Studio place or installed tool preference was changed.

At a 512-square capture size, the front alpha masks are identical: intersection-over-union is 1.0. Side-view overlap falls to approximately 0.479, and three-quarter overlap to approximately 0.695. The six renders were visually inspected. The front rows look the same; the side exposes the implausibly thin head, and the oblique view exposes the missing volume. All three deliberately bounded checks passed. [Results](Lab/results.json) and [experiment receipt](Lab/experiment.json) preserve the actual values and source files.

![Same front, different depth](Lab/comparison-sheet.jpg)

## What the experiment proves

A correct result in one projection does not establish a correct three-dimensional object. This is a concrete counterexample to accepting a model solely because a front screenshot matches. It does not prove that any particular overlap threshold establishes artistic quality. The candidate is deliberately extreme so the hidden failure is easy to see. Production errors can be subtler and may lie in a bevel profile, grip recess, back plate, attachment clearance or interior surface.

The original task should therefore specify what the model must do beyond matching the reference image. Will it turn in a selection preview? Will a character grip it? Will a low camera reveal the underside? Will it cast a recognizable shadow? Each requirement creates evidence obligations. A flat representation may be legitimate for a distant sign or a graphic effect, but it must be labeled as that deliberate representation rather than accepted accidentally as a complete prop.

## Review procedure for Claude

Start by listing the views that the source actually supplies. Mark hidden regions as unknown. Build a low-detail volume hypothesis, then capture the intended hero view plus at least one view that exposes the largest uncertainty. The witness view is chosen for the suspected defect, not simply because three screenshots look more professional than one. For the fixture, the side view is decisive because depth was changed while front dimensions remained constant.

When a reviewer rejects a candidate, identify whether the failure is measured from a real reference or proposed for functional plausibility. If only a front comic panel exists, the back of a helmet is not an observed fact. A proposed back shape may still be useful, but it needs a confidence label and consistency check against other views of the chosen adaptation. Do not average unrelated costume versions merely to fill the missing view.

Do not automatically reframe each candidate independently. If the camera zooms out after a model becomes too large, the screenshots can hide a scale error. Keep the baseline camera fixed for a geometry comparison. When a camera correction is justified, make it a separately named comparison with its own receipt, and show why the earlier camera was wrong.

## Acceptance and limits

Accept the evidence packet only when it distinguishes known reference agreement, uncertain inferred geometry and actual functional checks. For an R6 handheld prop, include grip alignment and clearance through representative rigid-arm poses. A silhouette pass cannot establish texture quality, material response, collisions, attachment behavior or export fidelity. Those need separate witnesses.

A useful execution request is: identify the most dangerous hidden dimension, construct one deliberately wrong alternative, and show the view that distinguishes it from the intended model. This teaches the authoring process to search for disconfirming evidence. The synthetic lab is reusable research equipment, not a finished Thor hammer or a claim that Claude now models professionally.

Related: [Index](INDEX.md), [Camera assumptions](02%20Match%20camera%20assumptions%20before%20changing%20proportions.md), [Material review](03%20Separate%20material%20errors%20from%20shape%20errors.md)

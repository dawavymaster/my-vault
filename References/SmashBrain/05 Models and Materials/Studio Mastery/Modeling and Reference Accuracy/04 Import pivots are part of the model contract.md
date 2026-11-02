---
title: Import pivots are part of the model contract
tags: [modeling, blender, pipeline, validation]
date: 2026-10-25
---
# Import pivots are part of the model contract

## Source boundary

The current [Roblox 3D Importer documentation](https://create.roblox.com/docs/studio/importer) describes supported interchange formats and controls for scene placement, pivot selection, orientation and scale. It also distinguishes importing local content from uploading it. These controls can affect the destination arrangement without changing the artistic quality of the source. The documentation was read; this campaign has not imported a new model into Studio or proved which options the installed importer currently exposes.

The remainder is an original production contract. It deliberately treats a good render and a reliable handoff as separate acceptance problems.

## Why a beautiful object can still be unusable

A hand-held prop can look correct in Blender and rotate through the performer's palm after import because its authoring origin lies at the scene center. A door can have correct dimensions and swing around the wrong corner. A kit of street modules can be individually attractive yet impossible to join consistently because each piece has a different placement convention. These are interface failures between the artist's file and the consumer of that file. Adding texture detail cannot fix them.

Declare the object's purpose before deciding where its pivot belongs. A static display object needs a predictable placement origin; a held prop needs a documented grip relation; a hinged object needs an axis relation. One pivot does not automatically satisfy all three. If the rig uses a separate attachment transform, preserve that distinction instead of moving geometry until a single preview happens to look right. Record the transform chain in ordinary language and a small numerical example that another person can repeat.

Use a deliberately asymmetric witness beside the prop in a disposable test scene: one long direction marker, one short marker, and an off-center marker. Symmetric cubes and spheres hide axis swaps and handedness errors. The witness should never ship as scenery. Its only purpose is to make an otherwise silent conversion mistake visible in a screenshot.

## A handoff packet that exposes mistakes

Save the source file and record its hash before export. Include source units, intended destination dimensions, the relevant local axes, chosen interchange format, hierarchy names, material slots and any intentionally unapplied transforms. Record the exporter settings actually used. Do not write a generic checklist claiming every option was verified when only the default export button was pressed.

In the destination witness, compare at least two independent things: numerical dimensions and visual orientation. Matching dimensions alone will not detect a mirrored grip. Matching a front render alone will not detect a shallow prop or a rotation around an inconvenient origin. Use the fixed-camera views from the [depth ambiguity experiment](01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md) as a reminder that one agreeable view is weak evidence.

Then test the use case without presentation effects. Rotate the held prop through the intended motion envelope with the performer visible. For a modular wall, place two copies at their specified spacing and inspect the seam from both sides. For a door, show the hinge at closed, intermediate and open positions. These are proposed acceptance exercises, not completed tests in this session.

## Claude execution prompt

Before changing a prop, identify which consumer depends on its origin, dimensions, names and material slots. Produce a source-to-destination contract and preserve the previous file. Export one representative object first. Compare its numerical size, asymmetry witness and intended attachment relation. Report each result as passed, failed or untested, with a screenshot or measurement. If import is unavailable, deliver the source and contract with that limitation; do not call the export integrated. Expand to the full kit only after the representative object has passed.

Avoid silent repairs that move the destination object while leaving the source wrong. Such repairs create a hidden offset that the next export may erase. If a destination offset is intentional, name it and explain its role. A repeatable pipeline is one in which the next import has the same meaning, not merely the same file extension.

Related: [Modeling track](INDEX.md), [Camera matching](02%20Match%20camera%20assumptions%20before%20changing%20proportions.md), [Claude accuracy packet](06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md)

---
title: "Reference-fit modeling before decorative detail"
tags: [tool-research, production-workflow, proposed-experiment]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Reference-fit modeling before decorative detail

Related: [Art animation and media index](INDEX.md) · [fSpy camera matching without unnecessary reinstallation](06%20fSpy%20camera%20matching%20without%20unnecessary%20reinstallation.md) · [Movie Clip Editor for measured camera reference](03%20Movie%20Clip%20Editor%20for%20measured%20camera%20reference.md) · [Geometry Nodes for controlled physical kit generation](01%20Geometry%20Nodes%20for%20controlled%20physical%20kit%20generation.md) · [LoopTools for local shape cleanup](07%20LoopTools%20for%20local%20shape%20cleanup.md) · [RetopoFlow for silhouette-preserving topology repair](09%20RetopoFlow%20for%20silhouette-preserving%20topology%20repair.md) · [glTF exporter with a destination contract](05%20glTF%20exporter%20with%20a%20destination%20contract.md)

## The production problem

A model can be clean, detailed and still wrong. The most common failure in reference-driven work is correcting a camera mismatch with geometry, then hiding the distortion under materials. This proposed workflow makes each uncertainty visible before investing in detail. It is an original procedure, supported by the tool evidence in the related candidate notes; it has not been executed on a current SMASH asset.

Begin with a reference brief: what is being recreated, which views are authoritative, what proportions define recognition, which details are hidden, and what the game camera will actually show. For a physical hammer, the head-to-handle ratio, head bevel profile, handle grip rhythm and attachment point matter more than arbitrary surface noise. For a building, roofline, opening spacing and ground contact may dominate. Mark inferred surfaces explicitly rather than pretending an unseen back is pixel-verified.

## Camera and scale witness

Choose one reference image with reliable perspective. Preserve its crop and aspect ratio. Use the existing fSpy route only if the image has plausible straight-edge constraints; use a manual camera for an intentionally distorted illustration. Lock the initial camera while building a neutral blockout. Measure landmark positions in image coordinates so a review can state that a head is too wide or a roof too high without relying on vague taste language.

Add a second view before approving the blockout. A single image can be matched by many different three-dimensional shapes. The second view does not need to match an unavailable photograph; it must expose implausible depth, thinness or stretching. State which dimensions come from evidence and which are a practical design choice. If a physical scale is unknown, use a clearly labeled provisional scale and test the attachment or environment relationship later.

## Topology and repetition choices

Choose the simplest modeling method that preserves the approved silhouette. Geometry Nodes is useful for repeated physical structures with a clear parameter policy. LoopTools is useful for local cleanup. RetopoFlow is useful when a source surface needs a better production mesh. None of these should be added merely because a professional workflow is expected to look complicated.

For every operation, identify protected landmarks and a measurable reason. A cleanup may improve circularity while worsening an intentional tapered opening. A retopology pass may reduce density while flattening an important contour. Save an unlit silhouette and a grazing-light view before and after the operation. Keep the reference camera unchanged during that comparison so a better framing cannot masquerade as better geometry.

## Material and export gates

Approve broad material regions only after the shape passes. Review one neutral light setup and one representative environment. A reflective material can hide dents or exaggerate a normal error, so retain the clay witness. Reserve high-frequency detail for places that communicate use, construction or character. If the asset only looks convincing under one dramatic light, record that limitation.

Export a small witness copy through the existing pipeline. Compare dimensions, pivot, front direction, object hierarchy and texture dependencies after round-trip. Destination validation remains a separate gate: a Blender reimport is not proof of Roblox import or runtime performance. Physical meshes remain allowed; this procedure does not authorize replacing non-mesh energy effects with generated geometry.

## Claude review prompt

Ask Claude to produce four compact artifacts: a reference-evidence table, a landmark comparison, a list of the three highest-impact defects, and the next smallest corrective operation. Require it to show the actual comparison images during implementation. Ban claims such as perfect accuracy when only one perspective was inspected. Stop a detail pass when a major silhouette defect remains unresolved.

The acceptance report should distinguish source accuracy, inferred design quality, export correctness and runtime suitability. A single averaged score can hide a catastrophic failure in one category. Pass each required gate independently, preserve the editable source, and retain only the tool additions that demonstrably reduce revision effort.

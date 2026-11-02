---
title: "RetopoFlow for silhouette-preserving topology repair"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# RetopoFlow for silhouette-preserving topology repair

Related: [Art animation and media index](INDEX.md) · [fSpy camera matching without unnecessary reinstallation](06%20fSpy%20camera%20matching%20without%20unnecessary%20reinstallation.md) · [LoopTools for local shape cleanup](07%20LoopTools%20for%20local%20shape%20cleanup.md) · [UVPackmaster for measurable packing constraints](10%20UVPackmaster%20for%20measurable%20packing%20constraints.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender addon |
| Version | Master manifest 3.4.11; minBlender 4.2; not a claim about all4.xbranches |
| Blender 4.4.3 | Declared minimum includes4.4.3; no runtime validation |
| License | LICENSE says codeGPL 3+; manifest saysGPL 2+; non-code assets restricted |
| Cost | Paid supported distribution and creator release route; price unverified |
| Maintenance | Repo push 2026-10-08; branch/license discrepancies need care |
| Recommendation | Conditional after measured topology bottleneck |

RetopoFlow provides sketch-oriented retopology over a source surface. The creator repository's master manifest names 3.4.11, while its broad README contains older compatibility guidance. The license file and extension manifest also disagree on the GPL version. Keep those observations visible and verify the exact packaged release before redistributing any code or bundled non-code material.

The production opportunity is rebuilding a dense sculpt or messy physical mesh while protecting its defining shape. It should not become a ritual applied to every prop. A clean mechanical model with intentional edge flow may already export well. Identify why retopology is needed: deformation, shading, UV control, density reduction or repair of irregular geometry.

Adoption plan: preserve the source mesh and a reference-camera render. Use the creator's packaged compatible release if selected later, rather than an arbitrary fork or a generic GitHub source archive. Keep the first trial small and avoid buying based only on a polished demo. Record which tool operation actually saved time and how much manual correction remained.

Acceptance experiment: rebuild a curved shoulder plate or organic physical prop with one difficult contour and one cavity. Compare silhouettes at the delivery camera and two oblique angles, inspect grazing highlights, and test the intended modifier stack. Add a checker texture and examine whether the new topology makes UVs easier. Pass only if it improves the chosen production constraint without flattening distinctive forms or producing shading ripples.

Do not impose one universal triangle cap. Set a budget based on visibility, repetition, target device and intended deformation. If the retopology merely makes the wireframe look orderly while worsening the render, reject it. Record the preserved landmarks and any deliberately simplified details so Claude can distinguish optimization from accidental damage. This research did not run RetopoFlow or inspect its demo footage.

## Primary evidence

- [RetopoFlow creator repository](https://github.com/CGCookie/retopoflow)
- [RetopoFlow license file](https://github.com/CGCookie/retopoflow/blob/master/RetopoFlow.LICENSE)

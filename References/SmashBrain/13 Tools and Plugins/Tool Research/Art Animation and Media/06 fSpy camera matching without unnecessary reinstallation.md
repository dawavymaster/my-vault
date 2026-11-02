---
title: "fSpy camera matching without unnecessary reinstallation"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# fSpy camera matching without unnecessary reinstallation

Related: [Art animation and media index](INDEX.md) · [Movie Clip Editor for measured camera reference](03%20Movie%20Clip%20Editor%20for%20measured%20camera%20reference.md) · [glTF exporter with a destination contract](05%20glTF%20exporter%20with%20a%20destination%20contract.md) · [RetopoFlow for silhouette-preserving topology repair](09%20RetopoFlow%20for%20silhouette-preserving%20topology%20repair.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Native app plus official Blender importer |
| Version | Importer latest release metadata v1.0.3 dated 2019-07-22 |
| Blender 4.4.3 | README says Blender 2.80+; actual4.4.3 witness needed |
| License | Official importer GPL 3; app described as free open source |
| Cost | Free; optional donation |
| Maintenance | Older importer release; existing installed setup should be preserved |
| Recommendation | Use existing installation |

The official fSpy website describes still-image camera matching and links an importer that sets Blender camera parameters and optionally a background image. The original repository URL now redirects to perarnia/fSpy-Blender. The project context says fSpy is already installed; this research does not propose installing a duplicate or certify the currently enabled importer.

Use it to reduce a common modeling error: changing geometry to compensate for the wrong camera. Pick a photograph or rendered reference with trustworthy straight edges, identify vanishing directions and preserve the original image dimensions. Establish whether the object actually has orthogonal structure. Stylized comics and heavily edited images may violate that assumption, so their camera fit should remain a design approximation.

Adoption plan: inspect the existing importer and a saved fSpy project before touching settings. Use a new Blender file and import the camera under a unique test name. Record image crop, aspect ratio, camera solution and one physical dimension. If the import fails, preserve the existing installation and diagnose the exact error before considering any version change.

Acceptance experiment: fit a reference of a simple building corner or mechanical object. Place a neutral blockout and compare at least six landmarks distributed across the image. Use an overlay with equal framing; report discrepancies in pixels and as a fraction of image height. Then inspect a second view for implausible stretching. A model that matches one picture only because it is severely distorted is not automatically a useful reusable asset.

Claude should present the camera-fit uncertainty separately from the model's silhouette and material scores. Freeze the camera while correcting proportions, then reopen it only when the evidence warrants a camera revision. This prevents endless compensating edits. The old release date is a maintenance consideration, not proof of failure; a small local witness is more informative than reinstalling on speculation. No camera or reference file was created here.

## Primary evidence

- [fSpy official website](https://fspy.io/)
- [Official fSpy importer](https://github.com/perarnia/fSpy-Blender)

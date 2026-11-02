---
title: FACSDataLod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FACSDataLod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FACSDataLod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FACSDataLod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FACSDataLod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the level of detail for FACS blendshape data transmitted by the face
tracking system.


`FACSDataLod` controls how many FACS (Facial Action Coding System) blendshape
weights the face tracking system transmits and processes. Higher LOD numbers
transmit fewer controls, reducing network and CPU cost at the expense of
facial animation fidelity. The active LOD is selected automatically at runtime
based on performance.


## Items

### LOD0

Full-fidelity FACS data transmitting all 50 blendshape controls.


**Value:** 0

### LOD1

Reduced FACS data transmitting 6 blendshape controls: JawDrop,
RightEyeClosed, LeftEyeClosed, RightLipCornerPuller, LeftLipCornerPuller,
and Pucker.


**Value:** 1

### LODCount

Sentinel value equal to the total number of FACSDataLod levels; not a
valid LOD to assign.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

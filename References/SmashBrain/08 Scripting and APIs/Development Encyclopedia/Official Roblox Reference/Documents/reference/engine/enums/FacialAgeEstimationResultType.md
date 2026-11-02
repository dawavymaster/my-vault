---
title: FacialAgeEstimationResultType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FacialAgeEstimationResultType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FacialAgeEstimationResultType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FacialAgeEstimationResultType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FacialAgeEstimationResultType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the outcome of a facial age estimation inquiry initiated by
`FacialAgeEstimationService`.


Describes the outcome of a facial age estimation inquiry initiated by
`FacialAgeEstimationService`. The result type is reported as the `type`
field of the dictionary returned by
`FacialAgeEstimationService:InquiryAsync()`.


## Items

### Complete

The facial age estimation inquiry finished successfully.


**Value:** 0

### Cancel

The facial age estimation inquiry was cancelled before it could complete.


**Value:** 1

### Error

The facial age estimation inquiry failed due to an error.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

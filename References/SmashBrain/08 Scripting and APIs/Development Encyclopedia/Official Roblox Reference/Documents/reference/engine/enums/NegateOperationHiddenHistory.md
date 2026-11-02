---
title: NegateOperationHiddenHistory — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/NegateOperationHiddenHistory.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NegateOperationHiddenHistory.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NegateOperationHiddenHistory

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NegateOperationHiddenHistory.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Records the CSG combination operation — Union or Intersection — that
previously merged multiple [NegateOperation](../classes/NegateOperation.md) parts, allowing the engine
to restore the correct result type when those parts are later separated.


Type of the `PreviousOperation` property. Records which CSG combination
produced this [NegateOperation](../classes/NegateOperation.md) —
[NegateOperationHiddenHistory.NegatedUnion](NegateOperationHiddenHistory.md) or
[NegateOperationHiddenHistory.NegatedIntersection](NegateOperationHiddenHistory.md) — so the engine can
restore the correct output type when the solid is later separated. Defaults to
[NegateOperationHiddenHistory.None](NegateOperationHiddenHistory.md) when no prior combination history is
recorded.


## Items

### None

Indicates no previous CSG combination operation is recorded for this
[NegateOperation](../classes/NegateOperation.md) part. This is the default value of
`PreviousOperation`.


**Value:** 0

### NegatedUnion

Indicates this [NegateOperation](../classes/NegateOperation.md) was previously produced by a Union
operation applied to multiple negated parts.


**Value:** 1

### NegatedIntersection

Indicates this [NegateOperation](../classes/NegateOperation.md) was previously produced by an
Intersection operation applied to multiple negated parts.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

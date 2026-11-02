---
title: KeyInterpolationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/KeyInterpolationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/KeyInterpolationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyInterpolationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/KeyInterpolationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the interpolation method between two keys.


Describes the interpolation method for a [FloatCurve](../classes/FloatCurve.md) or
[RotationCurve](../classes/RotationCurve.md) segment between the key for which this mode is set and
the next key in the curve.


## Items

### Constant

The segment starting at this key will constantly evaluate to the value set
at this key.


**Value:** 0

### Linear

The segment starting at this key will evaluate using a linear
interpolation at this key and the value at the next key.


**Value:** 1

### Cubic

The segment starting at this key will evaluate using cubic interpolation
of this key value using its right tangent and the next key value and its
left tangent.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

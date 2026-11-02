---
title: NoiseType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/NoiseType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NoiseType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NoiseType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NoiseType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the noise algorithm used by a `Noise` instance's `NoiseType`
property.


Selects the procedural noise algorithm applied when sampling through a `Noise`
instance. The chosen value determines which kernel `SampleDirectional()`
evaluates; different values support different sampling modes. The default
value of `NoiseType` is [NoiseType.SimplexGabor](NoiseType.md).


## Items

### SimplexGabor

Uses an OpenSimplex2 body-centered cubic (BCC) lattice with a Gabor
sinusoidal kernel for anisotropic directional noise sampling.


**Value:** 0

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

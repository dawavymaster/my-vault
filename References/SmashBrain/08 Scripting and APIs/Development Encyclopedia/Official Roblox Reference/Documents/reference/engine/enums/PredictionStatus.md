---
title: PredictionStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PredictionStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictionStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PredictionStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictionStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used with [RunService:GetPredictionStatus()](../classes/RunService.md) to check the status of
a specific instance.


Enum used with [RunService:GetPredictionStatus()](../classes/RunService.md) to check the status of
a specific instance.

This prediction status can be used to determine whether any associated scripts
should run. If the status is `Authoritative` or `Predicted`, such scripts
should run, since the local node is either the authority for the instance or
is predicting it. If the status is `None`, such scripts do not need to run.


## Items

### Authoritative

This instance is authoritative.


**Value:** 0

### Predicted

This instance is being predicted.


**Value:** 1

### None

The instance will not be resimulated; classic simulation rules apply
instead.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: PredictionMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PredictionMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictionMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PredictionMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictionMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used with [RunService:SetPredictionMode()](../classes/RunService.md) to define the prediction
mode for the instance.


Enum used with [RunService:SetPredictionMode()](../classes/RunService.md) to define the prediction
mode for the instance.


## Items

### Automatic

The engine will automatically decide if this instance should be predicted
or not. Currently, only [BaseParts](../classes/BasePart.md) near the local player
character's [Humanoid](../classes/Humanoid.md) will be predicted within a dynamic radius
that grows and shrinks based on the device's capability to handle the
simulation load.


**Value:** 0

### On

The instance will be predicted. Mismatches in the attributes of this
instance between the client and server will cause a rollback and
resimulation. If the instance is a [BasePart](../classes/BasePart.md), its physics
properties will be predicted ahead of the replicated authoritative server
state.


**Value:** 1

### Off

The instance will **not** be predicted. Regular network ownership
semantics apply.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

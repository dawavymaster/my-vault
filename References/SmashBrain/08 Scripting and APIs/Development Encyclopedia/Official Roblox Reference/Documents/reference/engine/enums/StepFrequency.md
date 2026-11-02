---
title: StepFrequency — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StepFrequency.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StepFrequency.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StepFrequency

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StepFrequency.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used with [RunService:BindToSimulation()](../classes/RunService.md) to indicate the frequency
at which the bound function is called.


Enum used with [RunService:BindToSimulation()](../classes/RunService.md) to indicate the frequency
at which the bound function is called during the simulation step.

The Roblox simulation pipeline runs at 60 Hz. Each `StepFrequency` value
divides that base rate so the bound callback fires at the requested cadence
and receives a `deltaTime` argument representing the simulation-time interval
represented by the invocation. Choosing a lower frequency reduces per-frame
overhead for logic that does not need to run every physics tick, such as
periodic state checks. Because these callbacks run on the simulation step and
can be replayed during client resimulation, avoid using them for actions that
must occur exactly once, such as network replication. The default frequency
for [RunService:BindToSimulation()](../classes/RunService.md) is [StepFrequency.Hz30](StepFrequency.md).


## Items

### Hz60

The bound function is called at 60 Hz.


**Value:** 0

### Hz30

The bound function is called at 30 Hz.


**Value:** 1

### Hz15

The bound function is called at 15 Hz.


**Value:** 2

### Hz10

The bound function is called at 10 Hz.


**Value:** 3

### Hz5

The bound function is called at 5 Hz.


**Value:** 4

### Hz1

The bound function is called at 1 Hz.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
